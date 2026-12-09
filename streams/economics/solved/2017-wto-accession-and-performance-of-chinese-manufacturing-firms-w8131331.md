---
schema_version: '2.1'
id: W8131331
kind: solved_problem
title: WTO Accession and Performance of Chinese Manufacturing Firms
year: 2017
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: d82b0a78a87d12de6dca9e8dbdfc09356bbb740e3651130814d7d0e24698a330
raw_observation:
  what_was_getting_in_the_way: When firm output is measured only by revenue, the effect of trade liberalization
    on markups and on productivity cannot be separately identified because firm-specific price deviations
    from industry-average prices are entangled with the tariff variation [s:007].
  what_changed: The authors constructed detailed industry-level price deflators from Chinese NBS survey
    data where firms reported both nominal and real output values using reference prices, which allowed
    them to deflate nominal values and isolate firm-specific price deviations that are by construction
    uncorrelated with industry-level tariff changes when the same weights are used [s:007][s:030].
  what_moved: Cuts in output tariffs were shown to reduce markups while simultaneously raising productivity;
    cuts in input tariffs raised both markups and productivity—findings that were inseparable without
    the price-deflator decomposition [s:002].
one_sentence_insight: Detailed price deflators break the identification deadlock between markups and productivity
  under trade liberalization, revealing that output tariff cuts are pro-competitive and efficiency-enhancing
  simultaneously [s:002][s:009].
the_trick: Use industry-level price deflators constructed with the same weights as the regression so that
  firm-specific price deviations are mean-zero within each industry-year and guaranteed uncorrelated with
  industry-level tariff rates. This orthogonality condition lets the researcher draw inferences about
  productivity effects of tariff declines independently from effects on markups, because the price-deviation
  terms cancel out in industry averages by construction [s:026]. The GMM estimator then inverts the material
  input demand equation to proxy unobserved productivity, with tariff policy variables explicitly introduced
  into the control function so they are not absorbed by unobserved heterogeneity [s:025].
counterfactual: Without the price-deflator trick, one would conflate efficiency gains with markup changes
  and misattribute the welfare effects of tariff reductions, potentially overestimating consumer benefit
  or underestimating competitive pressure [s:005][s:009]. The identification would require the strong
  assumption that unobservable firm heterogeneity can be represented by a single-dimensional state variable
  [s:007].
enabling_conditions:
- NBS survey data where firms report both nominal and real output values using reference prices, enabling
  construction of 4-digit industry deflators [s:030][s:031]
- Input price deflators built from the 2002 National Input-Output table with a concordance table linking
  IO sectors to finer industry classification [s:032]
- Pre-committed maximum WTO accession tariff levels (mostly fixed by 1999) serving as valid instruments
  uncorrelated with realized productivity shocks [s:019][s:020]
- Same weights used in regression and in construction of sectoral price indices, guaranteeing mean-zero
  firm-specific price deviations within each industry-year [s:026]
problem_structure:
  objects: Firm-level nominal revenue, material input costs, industry-level output and input price deflators,
    tariff rates (output and input), firm-specific persistent productivity (omega), idiosyncratic productivity
    shocks (epsilon), output elasticity of materials (beta_m), and log-markups (price minus log marginal
    cost).
  unknown: The separate contributions of tariff-driven changes in markups versus changes in production
    efficiency (TFP) for each firm, and the aggregate decomposition of growth into within-firm, between-firm,
    entry, and exit margins.
  constraints: Firm-specific price deviations from industry-average prices must be mean-zero within each
    industry-year by construction; the linear relationship between productivity, markups, and input prices
    holds only under Cobb-Douglas production; the instrument must be pre-committed and uncorrelated with
    realized productivity shocks [s:023][s:026][s:028].
  objective: Identify and separately estimate the causal effect of output and input tariff reductions
    on firm-level markups and productivity, then decompose aggregate manufacturing growth into within-firm,
    between-firm, entry, and exit components.
  regime: Chinese manufacturing panel (1998–2007) at the 4-digit industry level, with substantial tariff
    liberalization following WTO accession in 2001; identification relies on cross-industry variation
    in pre-committed tariff schedules rather than asymptotic or large-sample arguments.
  invariants: Industry-level price deflators are constructed with the same weights as the regression,
    so firm-specific price deviations are mean-zero within each industry-year by construction regardless
    of the tariff path [s:026]. The markup identity (log-markup equals log output elasticity minus log
    material revenue share plus idiosyncratic shock) holds as an accounting identity given the production
    function specification [s:023].
failed_attempts:
- approach: Amiti and Konings (2007) productivity regression using nominal revenue data without price
    deflators
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Using nominal revenue data, firm-specific price deviations from average price evolution
    are confounded with tariff-driven changes, making it impossible to separate whether a tariff cut raised
    productivity or merely changed markups [s:007][s:010].
  span: s:010
- approach: Topolova and Khandelwal (2011) output tariff coefficient estimation without price decomposition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The output tariff coefficient was only significant at the 10% level because without firm-level
    price data, the two dimensions of performance (markups and productivity) cannot be separately identified
    from the same revenue-based data [s:010][s:002].
  span: s:010
- approach: Consistent estimation assuming unobservable firm heterogeneity is a single-dimensional state
    variable
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Consistent estimation in the absence of firm-specific price information requires that
    unobservable firm heterogeneity can be represented by a single-dimensional state variable, which is
    a strong and potentially invalid assumption [s:007].
  span: s:007
operator_interface:
  requires:
  - A panel where each unit reports both nominal and real (or reference-price-based) values for the same
    quantity, enabling construction of group-level price deflators
  - Group-level policy or treatment variables that are constant within group-time cells (so that within-group
    mean-zero residuals are guaranteed orthogonal to them)
  - A production or cost structure where the observable share of at least one input can serve as a sufficient
    statistic for recovering the latent markup or efficiency parameter
  produces:
  - Separate identification of a latent efficiency (productivity) channel and a latent pricing (markup)
    channel from a single revenue-based panel, with the guarantee that group-level treatment effects on
    the two channels are not confounded by within-group price variation
  conflicts_with:
  - When group-level price indices do not reflect the composition of active units (e.g., rapid entry/exit
    not immediately captured in the index), the mean-zero orthogonality condition fails
  - When the production technology is sufficiently non-Cobb-Douglas that the latent parameter depends
    on unit-specific elasticities, the linear decomposition between efficiency, pricing, and input prices
    breaks down
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Construct group-level deflators using the same weights as the regression so that unit-specific
    residuals from the group mean are by construction mean-zero within each group-time cell and therefore
    guaranteed orthogonal to group-level treatment variables, enabling separate identification of two
    entangled latent channels (efficiency and pricing) from a single observed aggregate.

    '
  before_state: 'A panel of units observed only in nominal (revenue) terms, where each unit''s observed
    outcome conflates a latent efficiency channel and a latent pricing channel, and a group-level treatment
    variable varies across groups but not within them. The two latent channels are algebraically entangled
    in the single observed aggregate, making their separate effects on the treatment unidentifiable.

    '
  obstacle: 'The observed nominal outcome equals the product of (latent efficiency) × (latent price),
    and the group-level treatment shifts both components simultaneously. Without an external price signal,
    any regression of nominal outcomes on the treatment loads on a weighted sum of the two channel effects,
    and the weights are themselves unknown and unit-specific—creating a rank-deficiency (identification)
    problem, not merely a collinearity problem.

    '
  transformation: '(1) Use a secondary survey in which units report both nominal and reference-price-based
    real values to construct group-level price deflators. (2) Deflate nominal outcomes by these group-level
    deflators, converting the nominal outcome into a real quantity. (3) Because the deflators are constructed
    with the same group-level weights used in the regression, the unit-specific deviation from the group-mean
    real price is mean-zero within each group-time cell by construction. (4) This mean-zero property guarantees
    orthogonality between the unit-specific price deviation and the group-level treatment, so the treatment
    coefficient on the deflated outcome cleanly identifies the efficiency channel, while the markup channel
    is recovered separately via an observable input-share formula.

    '
  invariant_exploited: 'The algebraic identity that a weighted group mean minus the group mean of individual
    values is mean-zero within the group by construction (the "adding-up" or "aggregation consistency"
    identity). This is a structural orthogonality: the residual is orthogonal to any group-level variable
    by the same weighting, not by statistical assumption.

    '
  cost_paid: 'Requires an auxiliary data source (a secondary survey or reference-price system) that reports
    both nominal and real values for the same quantity at the group level—data that may be unavailable
    or noisy. The group-level deflator is only correct on average across units within a group; unit-specific
    input-mix heterogeneity introduces a residual bias proportional to the dispersion of input shares
    around the group average. The linear decomposition between efficiency, pricing, and input prices is
    exact only under a Cobb-Douglas (or equivalently, constant-elasticity) production structure; deviation
    from this structure introduces a unit-specific elasticity term that the deflator trick does not cancel.

    '
  preconditions:
  - An auxiliary data source exists that reports both nominal and reference-price-based real values for
    the same quantity, enabling construction of group-level price deflators
  - The group-level treatment variable is constant within group-time cells (so that within-group mean-zero
    residuals are orthogonal to it by construction)
  - The same group-level weights are used in constructing the deflator and in the regression aggregation,
    ensuring the mean-zero orthogonality holds
  - A sufficient observable input share exists to serve as a proxy for recovering the latent pricing parameter
    via a first-order condition
  failure_modes:
  - If the group-level price index does not immediately reflect compositional changes in active units
    (e.g., rapid entry/exit driven by the treatment itself), the mean-zero condition is violated and the
    orthogonality breaks
  - If the production technology is sufficiently flexible (non-constant elasticity) that the latent pricing
    parameter depends on unit-specific elasticities, the linear decomposition between efficiency, pricing,
    and input prices is misspecified and the deflator trick does not fully cancel the confound
  - If the auxiliary reference-price data is systematically biased (e.g., reference prices do not reflect
    actual average prices charged), the deflator inherits this bias and the orthogonality is only approximate
  - If the group-level treatment variable varies within group-time cells (e.g., firm-specific tariff exposure),
    the mean-zero residual is no longer guaranteed orthogonal to the treatment, and the identification
    collapses back to the original rank-deficiency problem
sources:
- id: W8131331
  title: WTO Accession and Performance of Chinese Manufacturing Firms
  url: https://doi.org/10.1257/aer.20121266
solves:
- P-wto-accession-and-performance-of-chinese-manufacturing-f
uses:
- gmm-control-function-estimation
- input-output-table-weighting
breaks_obstacle:
- markup-productivity-identification-deadlock
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: eb249143d93d
  domain_engineer:
    role: eng-03
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.65
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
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

- **What Was Getting In The Way:** When firm output is measured only by revenue, the effect of trade liberalization on markups and on productivity cannot be separately identified because firm-specific price deviations from industry-average prices are entangled with the tariff variation [s:007].
- **What Changed:** The authors constructed detailed industry-level price deflators from Chinese NBS survey data (firms reported both nominal and real output values using NBS reference prices), which allowed them to deflate nominal values and isolate firm-specific price deviations that are by construction uncorrelated with industry-level tariff changes when the same weights are used [s:007][s:030].
- **What Moved:** Cuts in output tariffs were shown to reduce markups while simultaneously raising productivity; cuts in input tariffs raised both markups and productivity—findings that were inseparable without the price-deflator decomposition [s:002].
- **One-Sentence Insight:** Detailed price deflators break the identification deadlock between markups and productivity under trade liberalization, revealing that output tariff cuts are pro-competitive (lower markups) and efficiency-enhancing (higher productivity) simultaneously [s:002][s:009].
- **The Trick:** Use industry-level price deflators constructed with the same weights as the regression so that firm-specific price deviations are mean-zero within each industry-year and guaranteed uncorrelated with industry-level tariff rates, enabling separate inference on productivity versus markup effects [s:026].
- **Counterfactual:** Without the price-deflator trick, one would conflate efficiency gains with markup changes and misattribute the welfare effects of tariff reductions, potentially overestimating the consumer benefit or underestimating the competitive pressure [s:005][s:009].

## 1. What Was the Problem?

China's manufacturing sector experienced impressive productivity growth through the 1990s and 2000s, and expanded access to international markets is often cited as a key driver [s:003][s:005]. However, a large literature examined the effects of trade liberalization on productivity, but there was little work estimating the effects of these same policies on markups [s:005]. Markups—defined as the ratio of price to marginal cost—capture not only efficiency gains but also equilibrium price effects in output and input markets, making them harder to interpret than productivity alone [s:005]. The core problem was that when firm output is measured by revenue, the two dimensions of performance (markups and productivity) cannot be separately identified from the same data [s:002][s:007]. Chinese leaders like Premier Zhu Rongji believed that WTO accession reforms would serve as an important catalyst for domestic change, but the micro-level mechanisms—whether competition lowered markups, raised efficiency, or both—remained unmeasured at the firm level [s:003][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental identification bottleneck was that using nominal revenue data, firm-specific price deviations from average price evolution are confounded with tariff-driven changes [s:007]. Prior work like Amiti and Konings (2007) found the input tariff coefficient six times the size of the output tariff coefficient in productivity regressions, with the output tariff coefficient statistically insignificant when clustering at the industry-year level [s:010]. Topolova and Khandelwal (2011) found the output tariff coefficient only significant at the 10% level [s:010]. The complication is that from the markup definition (price over marginal cost), trade-induced changes in output prices decompose into changes in markups, input prices, and production efficiency—but without firm-level price data, these components cannot be disentangled [s:005]. Consistent estimation in the absence of firm-specific price information requires that unobservable firm heterogeneity can be represented by a single-dimensional state variable, which is a strong assumption [s:007].

## 3. What Solution Worked

The authors estimated production functions and recovered markups following De Loecker and Warzynski (2012), implementing the Ackerberg, Caves and Frazer (2016) estimator [s:007]. The key innovation was constructing detailed industry-level price deflators from NBS survey data where firms reported both nominal and real output values using reference prices [s:030]. By using the same weights in the regression as in the construction of sectoral price indices, firm-specific price deviations are by construction mean-zero for each industry-year and guaranteed uncorrelated with industry-level tariff rates [s:026]. This allowed the authors to draw inferences about productivity effects of tariff declines independently from effects on markups [s:026]. They used the GMM estimator that inverts the material input demand equation to proxy unobserved productivity, with lagged material inputs satisfying the exclusion restriction, and critically introduced policy variables (tariffs) into the productivity evolution equation so tariffs also appear in the control function [s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct detailed price deflators:** Use NBS survey data (1998–2003) where firms reported output in both nominal terms and real prices using reference prices, creating 4-digit industry deflators extended with 2-digit deflators [s:030][s:031].
2. **Build input price deflators:** Construct input price deflators as weighted averages of output deflators using input shares from the 2002 National Input-Output table, with a concordance table linking IO sectors to the finer industry classification [s:032].
3. **Instrument tariff endogeneity:** Use maximum tariff levels from the WTO accession agreement (mostly fixed by 1999) as instruments for actual tariff rates, since these were pre-committed and unlikely to correlate with realized productivity shocks [s:019][s:020].
4. **Estimate production function with tariff-aware control function:** Implement the De Loecker and Warzynski (2012) GMM estimator, explicitly introducing tariff policy variables into the productivity evolution equation so they appear in the control function—vital because firms' input demand shifts with trade liberalization [s:025].
5. **Recover markups via the material share formula:** Compute log-markup as the ratio of output elasticity to material revenue share, adjusted for idiosyncratic productivity shocks recovered in the first stage [s:023].
6. **Decompose growth into within-firm, between-firm, entry, and exit margins:** Aggregate growth decomposes into four terms—within-firm productivity/markup growth, between-firm market share reallocation, entry composition, and exit selection [s:029].
7. **Identify mechanisms:** For private firms, exit probability increases in liberalized industries (bankruptcy threat); for state-owned firms, CEO replacement probability after low growth increases (governance change); entrants in liberalized industries have higher initial productivity (stricter selection at entry) [s:011].

## 5. Concrete Walkthrough / Core Equation

Consider a two-industry toy example verifying the core decomposition identity from equation (4): the growth in deflated revenue productivity equals the sum of persistent productivity change, idiosyncratic shock change, the output price deviation change, minus the material share times the input price deviation change [s:026]. We verify that when industry-level price deviations are mean-zero (the key identification condition), the deflated TFP growth equals the persistent productivity change plus the idiosyncratic shock change. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy setup: two industries, two time periods
# Persistent productivity change (omega)
d_omega = np.array([0.05, 0.08])
# Idiosyncratic shock change (epsilon)
d_epsilon = np.array([0.02, -0.01])
# Firm-specific output price deviation change (p^Q_i - p^Q)
d_pQ_dev = np.array([0.03, -0.03])  # mean-zero within industry
# Firm-specific input price deviation change (p^M_i - p^M)
d_pM_dev = np.array([-0.02, 0.02])  # mean-zero within industry
# Material share
beta_m = 0.70

# Equation (4): dTFPR = d_omega + d_epsilon + d_pQ_dev - beta_m * d_pM_dev
d_TFPR = d_omega + d_epsilon + d_pQ_dev - beta_m * d_pM_dev

# Verify: when price deviations are mean-zero within industry,
# the average d_TFPR equals average(d_omega + d_epsilon)
# because mean(d_pQ_dev) = 0 and mean(d_pM_dev) = 0
assert np.isclose(d_TFPR.mean(), (d_omega + d_epsilon).mean()), \
    "Mean-zero price deviations should not affect average deflated TFP growth"

# Verify the identity holds element-wise
expected = d_omega + d_epsilon + d_pQ_dev - beta_m * d_pM_dev
assert np.allclose(d_TFPR, expected), "Element-wise identity check"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The identification strategy relies on several conditions that could break. First, industry prices must correctly reflect the average output prices charged by all firms in the sample—compositional changes in active firms due to tariff cuts must be reflected immediately in price indices [s:028]. Second, the input price index must reflect the price faced by the average firm for its entire input bundle, but differences across firms in input mix make the IO-table-based input price index inherently only correct on average [s:028]. Third, the linear relationship between productivity, markups, and input prices is only appropriate for a Cobb-Douglas production function; with a more flexible production function, the log-markup would additionally depend on a firm-specific output elasticity [s:023][s:028]. The instrument (maximum WTO accession tariff) does not resolve endogeneity caused by policymakers' correct anticipation of future performance when negotiating the agreement, though industry fixed effects and the substantial lag between negotiations and the sample period mitigate this concern [s:020]. The authors validate their estimates by showing that the directly estimated effect of tariffs on output prices is of similar magnitude but opposite sign to the effect on productivity, consistent with competition putting downward pressure on output prices while most efficiency gains are passed on to consumers [s:009].
