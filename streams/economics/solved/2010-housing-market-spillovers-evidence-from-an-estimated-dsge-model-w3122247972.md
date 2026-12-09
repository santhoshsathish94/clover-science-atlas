---
schema_version: '2.1'
id: W3122247972
kind: solved_problem
title: 'Housing Market Spillovers: Evidence from an Estimated DSGE Model'
year: 2010
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f157d18c9094adf7908de6f622531c8d8a6eaf7945ef8ebdbd1eab0b1ec612c9
one_sentence_insight: Slow technological progress in housing explains the long-run
  rise in real house prices, while housing demand and supply shocks each drive about
  a quarter of business-cycle housing volatility.
the_trick: Build a two-sector DSGE model where impatient households are collateral-constrained
  at a loan-to-value ratio of 0.85, so their borrowing capacity is directly tied to
  the market value of their housing stock. This collateral channel amplifies housing-market
  shocks into consumption and business investment, because when house prices rise,
  constrained borrowers can borrow more and spend more, and their high marginal propensity
  to consume transmits the boost economy-wide.
counterfactual: Without the collateral constraint (setting the binding discount factor
  to the patient household's level), the amplification mechanism vanishes entirely
  and the model cannot reproduce the observed spillover dynamics from housing to consumption.
  A technology-shocks-only version explains only half the volatility of housing prices
  and generates a negative correlation between house prices and housing investment,
  contradicting the data.
enabling_conditions:
- Two-sector production structure separating housing from non-housing goods
- Collateral constraint binding impatient households at LTV ratio m = 0.85
- Nominal rigidities (price stickiness in consumption, wage rigidity in both sectors)
- Rich shock set including housing preference, housing technology, monetary, and labor
  supply shocks
- Bayesian estimation over 1965:I–2006:IV with literature-calibrated priors
problem_structure:
  objects: Two-sector general equilibrium with household heterogeneity (patient and
    impatient types), housing and non-housing capital stocks, land, labor, a collateral
    constraint linking borrowing to housing values, and six structural shock processes
    (housing preference, housing technology, non-housing technology, capital technology,
    monetary policy, labor supply).
  unknown: The relative contribution of each structural shock to the variance of housing
    prices, housing investment, consumption, and business investment, plus the propagation
    mechanism by which housing shocks spill over to the rest of the economy.
  constraints: Impatient households face a binding collateral constraint b' <= m *
    E_t[q_{t+1} h'_{t+1} chi_{t+1} / R_t] with m = 0.85; impatient households hold
    only housing (no business capital); their discount factor beta' = 0.97 is strictly
    below patient households' beta = 0.9925, ensuring the constraint binds in equilibrium.
  objective: Match the joint second moments (standard deviations, variances, and cross-correlations)
    of U.S. housing prices, housing investment, consumption, and business investment
    over the business cycle, and decompose their variances into structural shock contributions.
  regime: Post-war U.S. quarterly data (1965:I–2006:IV), a small-open-economy DSGE
    regime with nominal rigidities, where the collateral constraint binds for a fraction
    of households and the model operates in a log-linearized neighborhood of the stochastic
    steady state.
  invariants: The collateral constraint binds in equilibrium for impatient households;
    the loan-to-value ratio m = 0.85 is fixed; the proportional amplification factor
    of house prices on borrowing capacity equals m times the housing stock; total
    resource constraints and market-clearing conditions hold across both sectors.
failed_attempts:
- approach: Single-sector DSGE models without sector-specific production technologies
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Single-sector DSGE models could not generate endogenous dynamics
    in residential versus business investment or in the price of housing because they
    lacked sector-specific production technologies, making it impossible to separate
    housing-market forces from aggregate business-cycle forces.
  span: s:002
- approach: Multi-sector calibrated models considering technology shocks only
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous multi-sector models considered technology shocks only, failing
    to capture the full set of forces driving housing cycles; a technology-shocks-only
    version explains only half the volatility of housing prices and generates a negative
    correlation between house prices and housing investment, contrary to the data.
  span: s:003
- approach: Models without financing frictions in the household sector (no collateral
    channel)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Models without financing frictions missed the collateral channel
    entirely; when collateral effects are removed (beta' = 1), the model cannot generate
    the observed amplification of housing shocks into consumption, losing its key
    propagation mechanism.
  span: s:019
- approach: Flexible-price, flexible-wage version of the two-sector model
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A flexible-price, flexible-wage version could capture positive effects
    on consumption of housing demand shocks via collateral effects, but it could not
    account for the volatility of housing investment, leaving a critical moment unexplained.
  span: s:022
operator_interface:
  requires:
  - A system partitioned into at least two structurally distinct production sectors
    with sector-specific technologies
  - A subpopulation of agents whose discount factor is strictly lower than the representative
    agent (impatient subpopulation)
  - A binding collateral or borrowing constraint whose slack is proportional to the
    market value of a sector-specific asset held by the impatient subpopulation
  - Nominal rigidities (price and/or wage stickiness) in at least one sector to prevent
    immediate real-variable adjustment
  produces:
  - Endogenous amplification of sector-specific shocks into aggregate consumption
    and investment via the collateral channel
  - Variance decomposition attributing cyclical fluctuations to demand-side vs. supply-side
    vs. monetary shocks
  - Trend decomposition separating secular price drift (slow sectoral productivity
    growth) from cyclical volatility
  conflicts_with:
  - When the collateral constraint is non-binding (LTV ratio set to zero or discount
    factors equalized), the amplification channel shuts off and spillovers vanish
  - When only technology shocks are admitted (no preference or financial shocks),
    the model generates a negative correlation between asset prices and sectoral investment,
    contradicting observed comovement
  - When financing frictions on the firm side are omitted, the model underestimates
    investment responses to monetary shocks
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A heterogeneous-agent system with a binding collateral constraint
    is reduced to a tractable two-sector dynamic model where a proportional amplification
    factor (LTV ratio × asset holding) transmits sector-specific shocks to aggregate
    variables, unifying demand-side, supply-side, and monetary shock channels into
    a single variance-decomposition framework.

    '
  before_state: 'A multi-sector economy with heterogeneous discount factors, sector-specific
    production technologies, and nominal rigidities, where the dynamic interactions
    between asset values, borrowing capacity, and aggregate spending are analytically
    intractable due to the binding constraint and agent heterogeneity.

    '
  obstacle: 'Single-sector models cannot generate endogenous dynamics in sector-specific
    variables (asset prices, sectoral investment) because they lack sector-specific
    production structures; models without financing frictions miss the collateral
    amplification channel entirely, so sector-specific shocks fail to propagate to
    aggregate consumption.

    '
  transformation: 'Introduce a binding collateral constraint on an impatient subpopulation
    (lower discount factor) whose maximum borrowing is proportional to the market
    value of a sector-specific asset (LTV ratio m times asset value). This constraint
    creates a multiplicative amplification factor m × asset_holding that converts
    sector-specific preference and technology shocks into aggregate consumption spillovers.
    The full model is then estimated via Bayesian methods over a rich shock set (housing
    preference, sector-specific technology, capital technology, monetary, labor supply)
    to decompose variance into shock-specific contributions.

    '
  invariant_exploited: 'The binding nature of the collateral constraint for the impatient
    subpopulation: because their discount factor is strictly lower than the patient
    subpopulation''s, they always borrow to the constraint boundary, making the amplification
    factor m × asset_holding an exact identity rather than an inequality, which linearizes
    cleanly around the steady state.

    '
  cost_paid: 'Computational cost of solving a multi-sector DSGE model with heterogeneous
    agents and binding constraints via Bayesian estimation; approximation cost of
    linearizing around a deterministic steady state with a binding constraint (non-smooth
    optimization); calibration cost of setting priors from external literature; the
    model omits firm-side financing frictions, limiting its ability to capture certain
    investment responses.

    '
  preconditions:
  - At least two structurally distinct production sectors with sector-specific technologies
    exist in the economy
  - A subpopulation of agents has a strictly lower discount factor than the representative
    agent, ensuring the collateral constraint binds in equilibrium
  - The collateral constraint is proportional to the market value of a sector-specific
    asset (fixed LTV ratio), not to income or other aggregate quantities
  - Nominal rigidities are present in at least one sector to prevent immediate real-variable
    adjustment to shocks
  failure_modes:
  - If the LTV ratio is set to zero or the discount factors are equalized across agents,
    the collateral constraint becomes non-binding and the amplification channel shuts
    off, eliminating spillovers
  - If only technology shocks are admitted (no preference or financial shocks), the
    model generates a negative correlation between asset prices and sectoral investment,
    contradicting empirical comovement
  - If firm-side financing frictions are omitted, the model underestimates the response
    of business investment to monetary shocks
  - The linearization around a binding constraint may fail to capture large nonlinear
    regime shifts (e.g., constraint switching from binding to non-binding during severe
    downturns)
sources:
- id: W3122247972
  title: 'Housing Market Spillovers: Evidence from an Estimated DSGE Model'
  url: https://doi.org/10.1257/mac.2.2.125
solves:
- P-housing-market-spillovers-evidence-from-an-estimated-dsg
uses:
- collateral-constraint-amplification
- heterogeneous-discount-factor-binding
- multi-sector-shock-decomposition
breaks_obstacle:
- single-sector-aggregation-blindness
- frictionless-no-amplification
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c2bb0d707dc4
  domain_engineer:
    role: eng-03
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 53.12
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Slow technological progress in the housing sector explains the upward trend in real housing prices over the last 40 years, while housing demand and housing technology shocks each explain one-quarter of the volatility of housing investment and housing prices over the business cycle, with monetary factors explaining less than 20 percent [s:001].
- **The Trick:** Build a two-sector DSGE model where impatient households are collateral-constrained (loan-to-value ratio $m = 0.85$), so fluctuations in housing values directly feed into their borrowing and spending capacity, amplifying housing shocks into consumption spillovers [s:008][s:014].
- **Counterfactual:** Without collateral effects ($\beta' = 1$), the model loses its key amplification mechanism—collateral effects are the key feature that generates the observed spillover dynamics from housing to the rest of the economy [s:019].

## 1. What Was the Problem?
The U.S. housing market exhibited fast growth in housing prices and residential investment at the beginning of the 21st century, followed by a sharp decline, raising the specter of systemic financial risk [s:001]. Economists needed to understand the sources and consequences of housing market fluctuations—specifically, which shocks drive housing booms and busts, and how housing market disturbances spill over to consumption and business investment [s:001]. Real housing prices had increased by about 1.7 percent per year over the sample period, and business investment grew faster than consumption, which in turn grew faster than residential investment [s:013]. The challenge was to build a model that fit the U.S. data well while encompassing most views on the sources and propagation mechanisms of business cycles [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous multi-sector models (e.g., calibrated models dealing with sectoral heterogeneity) considered technology shocks only, failing to capture the full set of forces driving housing cycles [s:003]. Single-sector DSGE models could not generate endogenous dynamics in residential versus business investment or in the price of housing, because they lacked sector-specific production technologies [s:002]. Critically, models without financing frictions in the household sector missed the collateral channel entirely—when collateral effects are removed ($\beta' = 1$), the model cannot generate the observed amplification of housing shocks into consumption [s:019]. A flexible-price, flexible-wage version could capture positive effects on consumption of housing demand shocks via collateral effects, but it could not account for the volatility of housing investment [s:022].

## 3. What Solution Worked
The solution combines four elements: (1) a multi-sector structure with housing and non-housing goods, (2) nominal rigidities (price rigidities in consumption, wage rigidities in both sectors), (3) financing frictions via a collateral constraint on impatient households, and (4) a rich set of shocks including housing preference, housing technology, non-housing technology, capital technology, monetary, and labor supply shocks [s:003]. The collateral constraint binds impatient households at a loan-to-value ratio $m = 0.85$, meaning their maximum borrowing equals the expected present value of their home times $m$ [s:008][s:014]. The model is estimated via Bayesian methods over 1965:I to 2006:IV, with priors calibrated from prior literature and posteriors reflecting the data [s:013][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Two-sector production:** The non-housing sector produces consumption and business investment using capital and labor; the housing sector produces new homes using capital, labor, and land [s:002][s:009].
2. **Collateral constraint binds:** Impatient households accumulate only housing (no capital), borrow the maximum possible amount against it, and are at their collateral constraint in equilibrium because their discount factor $\beta' = 0.97$ is sufficiently lower than patient households' $\beta = 0.9925$ [s:008][s:015].
3. **Housing preference shocks drive booms:** A housing preference shock increases collateral capacity of constrained agents, allowing them to increase borrowing and consumption; since borrowers have a high marginal propensity to consume, effects on total consumption are positive [s:019].
4. **Variance decomposition:** Demand (housing preference) and supply (housing technology) shocks together explain about one-half of the variance in housing investment and housing prices; monetary factors explain between 15 and 20 percent [s:024].
5. **Spillovers grow over time:** Housing collateral effects contributed 6 percent of the variance in consumption growth in the early period (pre-1980s) and 12 percent in the late period, showing spillovers have become more important [s:003].
6. **Housing technology explains the trend:** The trend growth rate in real house prices offsets differences in productivity growth between the consumption and housing sectors, with slower technological progress in housing explaining the upward trend [s:012][s:001].

## 5. Concrete Walkthrough / Core Equation
Consider the collateral constraint: $b'_t \leq m \cdot E_t\left[\frac{q_{t+1} h'_t \chi_{t+1}}{R_t}\right]$ [s:008]. We verify a simplified steady-state identity: if a household owns housing worth $q \cdot h'$ and the LTV ratio is $m = 0.85$, then maximum borrowing is $b' = m \cdot q \cdot h'$. We also verify the collateral channel amplification: a 1% increase in house prices $q$ increases borrowing capacity by $m \cdot h' \cdot \Delta q$, which feeds into consumption for constrained households [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Steady-state collateral constraint identity
m = 0.85          # LTV ratio (calibrated)
q = 1.0           # normalized real house price
h_prime = 0.15    # housing stock of impatient household (fraction of GDP)

# Maximum borrowing at steady state
b_max = m * q * h_prime
assert np.isclose(b_max, 0.1275), f"Expected 0.1275, got {b_max}"

# Amplification: 1% house price increase raises borrowing capacity
delta_q = 0.01
delta_b = m * h_prime * delta_q
assert np.isclose(delta_b, 0.001275), f"Expected 0.001275, got {delta_b}"

# Verify proportional amplification factor equals m * h_prime
amplification = delta_b / delta_q
assert np.isclose(amplification, m * h_prime), "Amplification factor mismatch"

# Verify that without collateral (m=0), no spillover occurs
m_no_collateral = 0.0
b_no_collateral = m_no_collateral * q * h_prime
assert b_no_collateral == 0.0, "No-collateral borrowing should be zero"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model replicates well the joint behavior of components of aggregate demand, the cyclicality and volatility of housing prices, and patterns of comovement between housing and non-housing variables [s:021]. The model matches data standard deviations: consumption at 1.22% (data: 1.57%), housing investment at 9.97% (data: 8.19%), and house prices at 1.87% (data: 2.10%) [s:021]. However, a model with technology shocks only explains only half the volatility of housing prices and housing investment, and generates a negative correlation between house prices and housing investment—contrary to the data [s:022]. The model ignores financing frictions on the side of firms, which limits its ability to capture investment responses to monetary shocks [s:020]. The collateral channel's importance has grown over time, with spillovers to consumption variance doubling from 6% to 12% between the early and late subsamples, reflecting mortgage market liberalization [s:003][s:016].
