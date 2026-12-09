---
schema_version: '2.1'
id: W2145038697
kind: solved_problem
title: 'The Productivity Advantages of Large Cities: Distinguishing Agglomeration
  From Firm Selection'
year: 2012
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 08b410c3016cb83dad07172d8656098631c502a3f96345fa84de7fc06ff54bef
one_sentence_insight: Firm selection and agglomeration economies leave distinct fingerprints
  on different parts of the productivity distribution, enabling their separate identification
  via quantile comparison.
the_trick: Selection in larger cities left-truncates the productivity distribution
  by removing the lower tail, while agglomeration right-shifts and dilates the entire
  distribution by raising productivity at every quantile. By nesting both mechanisms
  in a single model and expressing the cross-city CDF relationship in quantile form,
  the two parameters (agglomeration shift A and selection share S) become separately
  estimable from the shape of the distribution rather than its mean alone.
counterfactual: Without the quantile decomposition, one would attribute all productivity
  differences to agglomeration or to selection, unable to measure their relative importance
  simultaneously. Summary statistics like means and variances cannot separate a left-truncation
  effect from a right-shift-and-dilation effect because both can produce similar changes
  in average productivity.
enabling_conditions:
- A common underlying productivity distribution F̃ is assumed across cities, differing
  only by agglomeration shift and selection truncation
- Firm-level productivity is estimable via a production function with observable inputs
  (capital, labour by skill group, sector-year effects)
- The quantile functions are invertible (no mass points at the bottom of the distribution)
- Free-entry equilibrium determines the marginal cost cutoff, linking city size to
  competition intensity
problem_structure:
  objects: Firm-level total factor productivity distributions across cities of varying
    size, each city characterized by a CDF or equivalently a quantile function mapping
    rank to productivity level.
  unknown: 'Two city-specific scalar parameters: A (agglomeration advantage, a right-shift
    in log-productivity) and S (differential selection share, governing left-truncation
    of the lower tail).'
  constraints: The productivity distribution in each city must satisfy the structural
    form Fi(φ) = max{0, F̃(φ − Ai) − Si/(1 − Si)}, meaning cities share a common underlying
    distribution shape and differ only by shift and truncation. The free-entry condition
    ties the marginal cost cutoff to city size and sector profits.
  objective: Identify and estimate the pair (A, S) by minimizing the integrated squared
    distance between the theoretical quantile relationship and the empirical quantile
    functions across city-size pairs.
  regime: Cross-sectional firm-level data within a single country (France, 1994–2002,
    153,130 firms), with city size varying by population or employment density, and
    productivity estimated via production-function residuals.
  invariants: The underlying distribution shape F̃ is invariant across cities; only
    the location (shift A) and the left-truncation point (selection share S) vary.
    The quantile relationship λi(u) = λj(S + (1−S)u) + A must hold exactly under the
    model, providing a testable restriction.
failed_attempts:
- approach: Pure agglomeration-economy models (Henderson 1974, Sveikauskas 1975) attributing
    all productivity differences to spatial interactions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These models could explain higher average productivity in large cities
    but could not rule out firm selection as an alternative or complementary explanation,
    since both mechanisms produce the same mean-level prediction.
  span: s:008
- approach: Pure firm-selection models (Syverson 2004) examining market size effects
    in a single industry
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Single-mechanism studies could not identify robust differences in
    predictions between selection and agglomeration because both raise average productivity
    in larger cities, making mean-based comparisons uninformative about relative contributions.
  span: s:008
- approach: Summary-statistic approaches comparing means and variances across city
    sizes
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Means and variances cannot separate a left-truncation effect from
    a right-shift-and-dilation effect because both mechanisms can produce similar
    changes in average productivity, leaving the two forces confounded.
  span: s:007
operator_interface:
  requires:
  - A univariate productivity (or outcome) distribution observable across at least
    two groups that differ in size/intensity of the treatment
  - Quantile functions of the distribution are invertible (no mass points at the boundary)
  - A common underlying distribution family F̃ is assumed across groups, differing
    only by a location shift and a truncation parameter
  produces:
  - Two identified scalar parameters (A = location shift, S = truncation share) that
    decompose the observed distributional difference into a right-shift-and-dilation
    component and a left-truncation component
  - A goodness-of-fit measure (pseudo-R²) quantifying how well the two-parameter model
    explains the cross-group quantile divergence
  conflicts_with:
  - Groups differ systematically in composition (e.g., sector mix), violating the
    common-distribution assumption
  - Quantile functions are non-invertible due to mass points at the lower boundary
    of the distribution
  - The underlying technology or cost structure is non-homothetic across groups, breaking
    the shift-only agglomeration parameterisation
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Two distinct generative mechanisms that produce the same change
    in a distribution''s mean are separated by exploiting their different signatures
    on the full quantile function—one mechanism acts as a location shift plus dilation,
    the other as a left-truncation—reducing the identification problem to fitting
    a two-parameter quantile mapping.

    '
  before_state: 'Two groups (indexed by size/intensity) whose outcome distributions
    differ, but only aggregate means (or low-order moments) are compared, making it
    impossible to attribute the mean difference to either mechanism.

    '
  obstacle: 'A left-truncation (removal of the lower tail) and a right-shift-plus-dilation
    (raising and spreading the distribution) can produce identical or near-identical
    changes in the mean, so mean-based comparison cannot identify which mechanism
    dominates.

    '
  transformation: 'Express the CDF of group i as a composition of the CDF of group
    j with an affine reparameterisation of the probability argument (quantile mapping
    λ_i(u) = λ_j(S + (1−S)u) + A), then estimate (A, S) by minimum-distance fitting
    of the quantile functions across the full unit interval.

    '
  invariant_exploited: 'The two mechanisms act on disjoint parts of the distribution:
    selection only shifts the support boundary (left-truncation, compressing the spread
    by factor 1−S), while agglomeration only translates and dilates (right-shift A,
    scaling by 1−S). Their effects are additively separable in the quantile-function
    representation, which is the key algebraic identity enabling identification.

    '
  cost_paid: 'Requires the strong assumption that both groups share a common underlying
    distribution F̃ up to the two parameters; estimation cost scales with the number
    of quantile grid points; bootstrapped standard errors are needed because the minimum-distance
    objective is non-standard.

    '
  preconditions:
  - Outcome distributions across groups are absolutely continuous (quantile functions
    invertible)
  - A common kernel distribution F̃ underlies all groups, differing only by location
    shift and truncation
  - At least two groups with sufficient sample size to estimate quantile functions
    precisely
  failure_modes:
  - Systematic compositional differences across groups (e.g., sector mix) violate
    the common-distribution assumption, biasing both A and S
  - Mass points at the lower boundary make quantile functions non-invertible, breaking
    the CDF-to-quantile mapping
  - Non-homothetic technology or location-varying input costs introduce additional
    distributional distortions not captured by the two-parameter model
sources:
- id: W2145038697
  title: 'The Productivity Advantages of Large Cities: Distinguishing Agglomeration
    From Firm Selection'
  url: https://doi.org/10.3982/ecta8442
solves:
- P-the-productivity-advantages-of-large-cities-distinguishi
uses:
- quantile-function-decomposition
- minimum-distance-estimation
breaks_obstacle:
- mean-only-identification-ambiguity
depends_on:
- id: W3122471154
  span: s:005
- id: W2123627601
  span: s:005
- id: W3123807625
  span: s:005
- id: W3123190515
  span: s:005
- id: W1998800754
  span: s:005
combines_with:
- W1879687480
provenance:
  memory_snapshot_sha: a62627b657e9
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.97
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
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

- **One-Sentence Insight:** Firms are more productive on average in larger cities, but this aggregate fact conflates two distinct mechanisms—agglomeration economies that raise everyone's productivity and firm selection that culls the least productive—whose separate contributions can be identified by how each mechanism shapes different parts of the productivity distribution differently [s:002].
- **The Trick:** Stronger selection in larger cities left-truncates the productivity distribution (removing the lower tail), whereas stronger agglomeration right-shifts and dilates the distribution (raising productivity at every quantile), so comparing quantile functions across city sizes cleanly separates the two effects [s:002].
- **Counterfactual:** Without this quantile decomposition, one would attribute all productivity differences to agglomeration (the dominant narrative for decades) or to selection (as in earlier single-mechanism studies), unable to measure their relative importance simultaneously [s:008].

## 1. What Was the Problem?

Firms and workers are, on average, more productive in larger cities—a fact established empirically with estimates of a 2 to 7 percent productivity increase from a doubling of city size [s:006]. Two competing explanations exist: agglomeration economies (larger cities promote interactions that increase productivity through shared suppliers, thick labour markets, or learning spillovers) and firm selection (larger cities toughen competition, allowing only the most productive firms to survive) [s:002]. The core identification problem is that both mechanisms raise average productivity in large cities, making it impossible to distinguish their relative contributions by looking at means alone [s:006]. The authors nest a generalised version of a seminal firm selection model (based on Melitz and Ottaviano's monopolistic competition framework with a marginal cost cutoff) and a standard model of agglomeration to derive distinct distributional signatures for each mechanism [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work examined either agglomeration alone (building on Henderson 1974 and Sveikauskas 1975) or selection alone (Syverson 2004 examining market size effects in ready-made concrete) [s:008]. The bottleneck was that summary statistics—means, variances—cannot separate a left-truncation effect from a right-shift-and-dilation effect because both can produce similar changes in average productivity [s:007]. Earlier approaches focusing on just one mechanism at a time could not identify robust differences in predictions between the two types [s:008]. The key insight that unblocked progress is that selection and agglomeration leave *different fingerprints on the shape* of the productivity distribution: selection removes low-productivity firms (left-truncation), while agglomeration raises productivity for all surviving firms (right-shift and dilation) [s:002].

## 3. What Solution Worked

The authors develop a new quantile approach grounded in a nested model combining Melitz-Ottaviano firm selection with spatial agglomeration [s:007]. The model parameterises two forces: a spatial decay parameter δ governing agglomeration strength (where δ = 1 means no agglomeration differences across cities) and iceberg trade costs τ governing product-market competition intensity (where τ = 1 means no selection differences) [s:015]. The equilibrium productivity distribution in city i is characterised by a right-shift Ai (agglomeration) and a left-truncation share Si (selection), formally: Fi(φ) = max{0, F̃(φ − Ai) − Si/(1 − Si)} [s:018]. The key identification result (Lemma 1) shows that if one city has stronger selection, its distribution can be obtained from the other city's distribution by a right-shift plus additional left-truncation, yielding an estimable quantile relationship: λi(u) = λj(S + (1 − S)u) + A [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Establish the firm-level productivity distribution.** Using French establishment data (153,130 firms, 203,300 establishments, 1994–2002), estimate total factor productivity for each establishment via a production function with capital, labour by skill group, and sector-year effects [s:022].
2. **Derive the theoretical distribution.** The model yields a density f(φ) = e^(A−φ) g(e^(A−φ)) / G(¯h) for φ > A − ln(¯h), where A captures agglomeration (wage-driven productivity shift) and ¯h is the marginal cost cutoff determined by free entry [s:011].
3. **Parameterise cross-city differences.** Introduce δ for spatial decay of interactions (agglomeration) and τ for iceberg trade costs (competition/selection), giving city-specific Ai and ¯hi through the free-entry condition Ni/(4γ) ∫₀^¯hi (¯hi − h)² g(h) dh = s [s:015].
4. **Express the quantile relationship.** Rewrite the CDF relationship between two cities in quantile form: λi(u) = λj(S + (1 − S)u) + A, where A = Ai − Aj measures agglomeration advantage and S = (Si − Sj)/(1 − Sj) measures differential selection [s:019].
5. **Estimate by minimum distance.** Construct moment conditions m̃θ(u) = λj(r̃S(u)) − λi((r̃S(u) − S)/(1 − S)) + A and minimise M(θ) = ∫₀¹ [m̃θ(u)]² du, yielding estimates of (Â, Ŝ) with bootstrapped standard errors [s:021].
6. **Interpret results.** In French data, Â is always positive (agglomeration present) while Ŝ is mostly small and often insignificant, concluding that spatial productivity differences in France are mostly explained by agglomeration [s:025].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with two cities where we verify the quantile relationship from equation (34): λi(u) = λj(S + (1 − S)u) + A. Suppose city i (large) has agglomeration advantage A = 0.3 and differential selection S = 0.1 relative to city j (small). If the small-city quantile function is λj(u) = u (uniform on [0,1]), then the large-city quantile at rank u should equal λj(S + (1−S)u) + A = (0.1 + 0.9u) + 0.3 = 0.4 + 0.9u [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters from Lemma 1 / equation (34)
A = 0.3   # agglomeration shift (Ai - Aj)
S = 0.1   # differential selection (Si - Sj)/(1 - Sj)

# Small-city quantile function (uniform baseline)
def lambda_j(u):
    return u

# Large-city quantile via equation (34): lambda_i(u) = lambda_j(S + (1-S)*u) + A
def lambda_i(u):
    return lambda_j(S + (1 - S) * u) + A

# Verify at u = 0.5: lambda_i(0.5) should equal lambda_j(0.1 + 0.9*0.5) + 0.3
u_test = 0.5
expected = (0.1 + 0.9 * u_test) + A  # = 0.55 + 0.3 = 0.85
assert np.isclose(lambda_i(u_test), expected), f"Got {lambda_i(u_test)}, expected {expected}"

# Verify the shift+dilation structure: lambda_i(1) - lambda_i(0) = (1-S)*range + 0
assert np.isclose(lambda_i(1.0) - lambda_i(0.0), (1 - S) * 1.0), "Dilation check failed"
assert np.isclose(lambda_i(0.0), S + A), "Left-truncation + shift check failed"
```

The first assertion confirms the quantile mapping formula holds exactly [d:toy_check]. The second shows that the spread (dilation) of the large-city distribution is compressed by factor (1 − S) = 0.9 due to selection removing the bottom tail [d:toy_check]. The third confirms that the minimum quantile of the large-city distribution equals S + A = 0.4, reflecting both the agglomeration shift upward and the selection truncation from below [d:toy_check].

## 6. Verification & Where It Breaks

The empirical estimates from Table 1 show Â is always positive across 16 sectors (e.g., 0.06 for food/beverages/tobacco, 0.20 for publishing/printing, 0.14 for domestic appliances/furniture), confirming agglomeration effects [s:024]. The pseudo-R² values are high (0.90 for food, 0.85 for publishing, 0.97 for machinery), indicating the two-parameter model fits the quantile distributions well [s:024]. Estimates of Ŝ are mostly small and often statistically insignificant, suggesting selection plays a minor role in France [s:025]. The approach breaks down when: (1) the assumption of a common underlying distribution F̃ across cities fails (e.g., sector composition differs systematically by city size), (2) capital costs vary across locations violating the homothetic technology assumption, or (3) the quantile functions are not invertible due to mass points at the bottom of the distribution [s:018]. Robustness checks using alternative population thresholds, employment density measures, and Olley-Pakes/Levinsohn-Petrin TFP estimators confirm baseline results [s:025].
