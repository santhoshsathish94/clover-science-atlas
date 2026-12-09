---
schema_version: '2.1'
id: W3123834602
kind: solved_problem
title: Global, local, and contagious investor sentiment
year: 2011
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d2408c74d32f65e55b49581f4ee09d6f1136d8dd2aeba04a24a022e99bb78866
one_sentence_insight: Investor sentiment operates as both a global common force and country-specific local
  force that contrarian-predicts stock returns across six major markets and spreads via capital-flow contagion
  channels.
the_trick: Build four internationally comparable sentiment proxies (volatility premium, IPO count, IPO
  initial returns, turnover) per country, extract a global component as the first principal component
  of the six total indexes, and define local components as residuals orthogonal to the global index. Validate
  the decomposition against Siamese-twin price ratios to confirm that relative local sentiment drives
  relative twin prices, then deploy the validated apparatus to predict both aggregate and cross-sectional
  returns.
counterfactual: Without the global/local decomposition, one cannot distinguish whether a country's return
  predictability stems from its own speculative excess or from imported optimism transmitted via capital
  flows, leaving the contagion mechanism invisible. The Siamese-twin validation would also be impossible
  without orthogonalized local indexes.
enabling_conditions:
- Four sentiment proxies (volatility premium, IPO count, IPO initial return, turnover) are constructible
  in all six target markets, unlike the dividend premium which is unavailable abroad.
- Principal-component extraction yields a single dominant global factor with approximately equal loadings
  (0.21–0.25) across countries, justifying a one-factor decomposition.
- Siamese-twin pairs (e.g., Royal Dutch / Shell Transport) exist as an independent external benchmark
  to validate that local sentiment indexes capture economically meaningful price differentials.
- Capital-flow data from the US Treasury Bulletin normalized by foreign market capitalization is available
  to test the contagion transmission channel.
problem_structure:
  objects: Country-level sentiment indexes constructed from four standardized proxies (volatility premium,
    IPO count, IPO initial return, turnover) across six markets (US, UK, Japan, France, Germany, Canada).
    Each country's total index is a first principal component; the global index is a first principal component
    of the six totals; local indexes are OLS residuals orthogonal to the global index.
  unknown: Whether sentiment (global and local) predicts future aggregate market returns and cross-sectional
    return spreads, and whether US sentiment contagiously transmits to other markets via capital-flow
    channels.
  constraints: Proxies must be constructible in all six markets, ruling out the dividend premium. Local
    indexes must be orthogonal to the global index by construction. Inference uses month-clustered standard
    errors to handle cross-sectional dependence across the six pooled markets.
  objective: Identify and quantify the predictive power of global versus local sentiment on future stock
    returns at both the market-aggregate level and the cross-sectional stock level, and test whether sentiment
    contagion operates through capital-flow channels.
  regime: Monthly frequency, six major developed markets, sample period 1981–2006, pooled cross-country
    regressions with month-clustered standard errors.
  invariants: Local sentiment indexes are orthogonal to the global index by construction (residuals from
    univariate projection). The global index is a linear combination of the six total indexes with approximately
    equal positive loadings. Siamese-twin price ratios are invariant to common global sentiment and respond
    only to local sentiment differentials.
failed_attempts:
- approach: Single-country US-centric sentiment proxies (dividend premium, closed-end fund discounts)
    applied internationally
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Key US sentiment proxies like the dividend premium could not be constructed in other
    markets because dividends were relatively uncommon and did not carry the same stability connotation
    for local investors, making cross-country comparison impossible.
  span: s:005
- approach: Mixed US-only evidence on whether sentiment predicts cross-sectional returns (Brown and Cliff
    2004 vs. Lemmon and Portniaguina 2006)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior US-only studies produced contradictory results—Brown and Cliff found little support
    while Lemmon and Portniaguina found effects only for small and low-institutional-ownership stocks—because
    without separating global from local sentiment, country-specific return predictability could not be
    attributed to homegrown versus imported forces.
  span: s:015
- approach: No decomposition of sentiment into global versus local components
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without separating global from local sentiment, it was impossible to tell whether a country's
    sentiment-driven mispricing was homegrown or imported, making the contagion question untestable and
    leaving cross-country sentiment comparisons resting on untested assumptions about proxy comparability.
  span: s:019
operator_interface:
  requires:
  - A set of N >= 2 correlated observable proxies per unit, all standardized to comparable scale
  - A common latent factor assumed to drive cross-unit co-movement (single-factor sufficiency)
  - Sufficient temporal overlap across units to compute cross-unit covariance matrix
  produces:
  - One global latent factor (first PC of unit-level aggregates) capturing shared variance
  - N mutually orthogonal local residual factors, each uncorrelated with the global factor by construction
  - A validated decomposition enabling separate attribution of predictive power to global vs. local components
  conflicts_with:
  - When multiple co-moving latent factors exist, single-factor PC extraction masks regime structure
  - When proxies are not constructible across all units, the cross-unit covariance matrix is incomplete
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Extract a dominant common factor from a set of correlated unit-level composite indices
    via principal-component extraction, then define unit-specific local factors as OLS residuals orthogonal
    to the common factor, enabling separate attribution of predictive power to shared versus idiosyncratic
    components.

    '
  before_state: 'N units each characterized by a single composite index built from multiple standardized
    proxies; the composite indices are positively correlated across units but the shared and unit-specific
    variance components are conflated, making it impossible to determine whether predictive power originates
    from the common or the local signal.

    '
  obstacle: 'Without decomposing the correlated composite indices into a shared factor and orthogonal
    residuals, any regression of an outcome on a unit''s composite index yields a coefficient that mixes
    global and local effects, leaving the contagion or transmission mechanism structurally invisible.

    '
  transformation: '(1) For each unit, extract a composite index as the first principal component of its
    standardized proxies. (2) Across units, extract a global factor as the first principal component of
    the N composite indices. (3) For each unit, regress its composite index on the global factor and retain
    the residual as the local factor, which is orthogonal to the global factor by construction.

    '
  invariant_exploited: 'Orthogonality of OLS residuals to the regressor: the local factor is uncorrelated
    with the global factor by algebraic identity, ensuring that regression coefficients on global and
    local factors are separately identified without variance inflation from collinearity between the two
    components.

    '
  cost_paid: 'Single-factor assumption: if multiple co-moving latent factors exist, the first PC captures
    only the dominant one, leaving secondary common structure absorbed into the local residuals. Proxy
    selection is constrained to the intersection of internationally constructible measures, discarding
    potentially informative unit-specific proxies.

    '
  preconditions:
  - Each unit must have at least two constructible, standardized proxies that load positively on the same
    latent construct
  - The N composite indices must exhibit sufficient cross-unit positive correlation for the first PC to
    be meaningful (e.g., average pairwise loading > 0)
  - The global factor must be a single dominant factor; multi-factor structure would require extending
    to multiple PCs and multi-dimensional residualization
  failure_modes:
  - When multiple co-moving latent factors drive the composite indices, the single-PC global factor is
    insufficient and local residuals absorb secondary common structure, producing spurious local predictability
  - When a unit's proxy set is incomplete or non-comparable, its composite index is measured with differential
    error, biasing both the global PC loadings and the local residual
  - When the common factor is weak (low average cross-unit loading), the global index is noisy and the
    orthogonalization removes too little shared variance, leaving residual confounding between global
    and local effects
sources:
- id: W3123834602
  title: Global, local, and contagious investor sentiment
  url: https://doi.org/10.1016/j.jfineco.2011.11.002
solves:
- P-global-local-and-contagious-investor-sentiment
uses:
- principal-component-extraction
- residual-orthogonalization
breaks_obstacle:
- cross-national-proxy-incomparability
- global-local-sentiment-confounding
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e823ec2f1f85
  domain_engineer:
    role: eng-03
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 61.99
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Investor sentiment is simultaneously a global and a local force that contrarian-predicts stock returns across six major markets, and it spreads across borders through capital-flow channels, making it a measurable and testable driver of mispricing rather than mere noise [s:001][s:019].
- **The Trick:** Build country-level sentiment indexes from four proxies (volatility premium, IPO count, IPO initial returns, turnover), extract a global component via the first principal component of the six total indexes, and define local components as residuals orthogonal to the global index—then validate the whole apparatus against Siamese-twin price ratios [s:007][s:008][s:009][s:011].
- **Counterfactual:** Without the global/local decomposition, one could not distinguish whether a country's return predictability stems from its own speculative excess or from imported optimism transmitted via capital flows, leaving the contagion mechanism invisible [s:019][s:020].

## 1. What Was the Problem?

The global stock market crash of 2007–2008 saw the MSCI World Index fall roughly 50 percent and emerging markets fall 66 percent, raising the question of whether these declines reflected fundamental value destruction or shifts in investor sentiment [s:002]. Prior work on investor sentiment was almost entirely US-centric, leaving a critical gap: no one had constructed comparable sentiment measures for multiple international markets, nor tested whether sentiment operates globally, locally, or both [s:004][s:013]. The core problem was twofold. First, sentiment had no validated cross-country measurement framework—without one, any claim about international sentiment dynamics would be speculative. Second, even if measured, sentiment's predictive power for future returns and cross-sectional return patterns across six major markets (US, UK, Japan, France, Germany, Canada) was untested [s:003][s:014]. The authors needed a method that could decompose sentiment into a common global component and country-specific local components, validate the measures against an independent benchmark, and then demonstrate their return-predictive power at both the market level and the cross-sectional stock level [s:001][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing sentiment research relied on single-country proxies—chiefly US-based measures like the dividend premium or closed-end fund discounts—that could not be replicated internationally because key proxies were unavailable or meaningless in other markets [s:005]. For instance, the dividend premium could not be formed in some markets because dividends were relatively uncommon and did not carry the same "stability" connotation for local investors as they did among US investors [s:005]. Even within the US, prior evidence on whether sentiment predicts the cross-section of returns was mixed: Brown and Cliff (2004) found little support, while Lemmon and Portniaguina (2006) found stronger evidence only for small and low-institutional-ownership stocks [s:015]. The deeper bottleneck was conceptual: no one had separated global from local sentiment, so it was impossible to tell whether a country's sentiment-driven mispricing was homegrown or imported [s:019]. Without this decomposition, the contagion question—whether sentiment spreads across markets via capital flows—could not even be posed, let alone tested [s:020]. The lack of a validated, multi-country sentiment index meant that any cross-country comparison of sentiment effects would rest on untested assumptions about proxy comparability [s:005][s:008].

## 3. What Solution Worked

The authors constructed four sentiment proxies available across all six markets: the volatility premium (log ratio of market-to-book of high-volatility to low-volatility stocks), the log number of IPOs, the average IPO initial return, and turnover [s:006][s:007]. For each country, they extracted a total sentiment index as the first principal component of these standardized proxies, yielding country-specific loading vectors—for example, SENT(Total, US, t) = 0.36·PVOL(t) + 0.31·NIPO(t) + 0.32·RIPO(t) + 0.35·TURN(t) [s:007]. They then computed a global sentiment index as the first principal component of the six total indexes, with loadings approximately 0.21–0.25 per country [s:008]. Local sentiment indexes were defined as the residuals from regressing each country's total index on the global index [s:009]. Validation came from Siamese-twin pairs (e.g., Royal Dutch / Shell Transport): the regression of the log price ratio on the difference in local sentiment indexes produced a positive and significant coefficient, confirming that relative sentiment drives relative twin prices [s:011][s:012]. This validated apparatus was then deployed to predict both aggregate market returns and cross-sectional return spreads, with month-clustered standard errors for inference [s:014][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Proxy selection under international constraints.** The authors chose four proxies (volatility premium, IPO count, IPO initial return, turnover) that are constructible in all six markets, sidestepping the dividend premium's unavailability abroad [s:005][s:006].
2. **First principal component per country.** Each country's total sentiment index is the first PC of its four standardized proxies, producing loadings that vary by country (e.g., RIPO and TURN are robustly important across all countries) [s:007][s:008].
3. **Global/local decomposition.** The global index is the first PC of the six total indexes; local indexes are residuals from regressing each total on the global index, ensuring orthogonality [s:008][s:009].
4. **Validation via Siamese twins.** Regressing the log price ratio of twin pairs on the difference in local sentiment (controlling for lagged price ratio) yields a positive, significant coefficient—confirming that sentiment differentials drive twin price gaps [s:011][s:012].
5. **Market-level return prediction.** Pooled regressions of monthly market returns on lagged total, global, and local sentiment show that a one-standard-deviation increase in total sentiment predicts value-weighted returns 5.0 percentage points lower and equal-weighted returns 6.4 percentage points lower over the coming year [s:014].
6. **Cross-sectional return prediction.** High-sentiment-beta portfolios (small, high-volatility, distressed, extreme-growth) underperform in high-sentiment periods: for example, high sentiment predicts 1.59 percentage points lower monthly returns on top-decile volatility stocks and 1.16 percentage points lower returns on bottom-decile capitalization stocks [s:017].
7. **Contagion via capital flows.** US sentiment interacted with US-to-target-country capital flows significantly predicts future returns in the five non-US markets, confirming that sentiment spreads across borders through investment channels [s:020][s:021].

## 5. Concrete Walkthrough / Core Equation

Consider the global sentiment index construction as a concrete algebraic identity. The global index is the first principal component of six standardized total sentiment indexes. For a toy example with three countries, suppose the standardized total sentiment indexes at time *t* are SENT_Canada = 1.2, SENT_France = −0.5, SENT_US = 0.8, and the global PC loadings are approximately equal (0.21, 0.21, 0.25 as reported for Canada, France, US in the paper's six-country case). We verify that the global index is a linear combination of the total indexes, and that the local index for any country equals the residual from regressing its total on the global index. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Three-country toy: standardized total sentiment indexes
SENT_total = np.array([1.2, -0.5, 0.8])  # Canada, France, US

# Approximate global PC loadings (normalized to sum to 1 for 3-country toy)
loadings = np.array([0.21, 0.21, 0.25])
loadings = loadings / loadings.sum()

# Global sentiment index = linear combination of total indexes
SENT_global = np.dot(loadings, SENT_total)

# Local sentiment = residual from regressing total on global (univariate OLS)
beta = np.array([
    np.dot(SENT_total[i], SENT_global) / np.dot(SENT_global, SENT_global)
    for i in range(3)
])
SENT_local = SENT_total - beta * SENT_global

# Verify: local sentiment is orthogonal to global sentiment
assert np.all(np.abs(np.dot(SENT_local, SENT_global)) < 1e-10), "Orthogonality violated"

# Verify: global index equals weighted sum of totals
assert np.all(np.abs(SENT_global - np.dot(loadings, SENT_total)) < 1e-12), "Global formula violated"
```

The orthogonality check confirms the defining property of the local index: by construction, the residuals from projecting each country's total sentiment onto the global index are uncorrelated with the global index itself [s:009]. This is what allows the authors to attribute return predictability separately to global versus local sentiment forces in their regressions [s:014][s:018].

## 6. Verification & Where It Breaks

The validation rests on three pillars. First, the Siamese-twin test provides an external check: twin price ratios move with relative local sentiment, which would not happen if the indexes were noise [s:011][s:012]. Second, the market-level return predictability is economically large—a one-standard-deviation sentiment increase predicts 5.0 percentage points lower value-weighted returns—and statistically significant with month-clustered standard errors across six pooled markets [s:014]. Third, the cross-sectional results are internally consistent: high-sentiment-beta portfolios (small, volatile, distressed, extreme-growth) underperform in high-sentiment periods, while low-sentiment-beta portfolios do not, matching the Baker-Wurgler (2006) theoretical prediction [s:016][s:017]. The contagion test adds a fourth pillar: US sentiment interacted with capital flows predicts non-US returns, confirming the transmission mechanism [s:020]. However, the approach has limitations. The principal-component extraction of global sentiment assumes a single common factor, which may mask multiple co-moving sentiment regimes. The four proxies are constrained by international data availability—the dividend premium, a key US proxy, is excluded because it is not constructible in all markets [s:005]. The sample period (1981–2006) is relatively short for pooled international regressions, and the authors acknowledge that qualitative interpretations of the local indexes involve "a considerable degree of conjecture" [s:009]. Finally, the contagion test relies on capital-flow data from the US Treasury Bulletin normalized by foreign market capitalization, which may not capture all channels of sentiment transmission beyond formal investment flows [s:020].
