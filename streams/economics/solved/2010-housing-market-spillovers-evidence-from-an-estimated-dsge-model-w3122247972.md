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
one_sentence_insight: Slow technological progress in housing relative to non-housing explains the long-run
  real house price trend, while housing demand and technology shocks each drive roughly a quarter of business-cycle
  volatility.
the_trick: Build a two-sector DSGE model where impatient households borrow against housing collateral
  via a binding loan-to-value constraint, so fluctuations in house values directly shift their borrowing
  capacity and hence aggregate consumption. This collateral channel, combined with sector-specific production
  and nominal rigidities, makes housing a macroeconomically significant spillover source rather than a
  niche market.
counterfactual: Without the collateral constraint binding on impatient households, house-price fluctuations
  have no transmission mechanism to aggregate consumption, eliminating the key amplification channel.
  The model then loses its ability to generate persistent consumption responses to housing shocks and
  cannot match observed co-movements between housing and non-housing variables.
enabling_conditions:
- Two-sector production structure separating housing from non-housing goods with distinct technology paths
- Collateral-constrained impatient household group whose borrowing capacity depends on housing values
  via an LTV ratio
- Nominal rigidities in both prices and wages to amplify real responses to shocks
- Rich shock set including housing preference, housing technology, monetary, and labor-supply shocks
- Bayesian estimation over a long sample (1960s–2006) to identify sector-specific technology growth rates
problem_structure:
  objects: Two-sector general-equilibrium DSGE model with heterogeneous households (patient and impatient),
    housing and non-housing production functions, nominal price and wage rigidities, and a collateral
    constraint linking borrowing to housing values.
  unknown: Structural parameters governing sector-specific technology growth, shock persistences, and
    the collateral multiplier, plus the impulse-response functions mapping each shock to consumption,
    investment, and house prices.
  constraints: Loan-to-value constraint b' <= m * E[q' h' pi / R] binds for impatient households; nominal
    rigidities prevent instantaneous price/wage adjustment; sector-specific labor and capital are not
    perfectly mobile; depreciation rates and capital shares are calibrated.
  objective: Match second moments (volatilities and correlations) of consumption, housing investment,
    business investment, house prices, and GDP within posterior confidence intervals while decomposing
    variance contributions across structural shocks.
  regime: Post-war U.S. quarterly data (1960:I–2006:IV), business-cycle frequencies with a secular trend
    in relative housing productivity; small-open-economy monetary policy regime with a Taylor rule.
  invariants: Resource constraints in each sector; household budget constraints; the Taylor-rule feedback
    coefficient on inflation and the output gap; calibrated depreciation and capital shares that remain
    fixed across regimes.
failed_attempts:
- approach: Calibrated multi-sector models with technology shocks only (e.g., Davis and Heathcote 2005)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models captured sectoral heterogeneity but considered only technology shocks, omitting
    demand-side drivers and financial-friction channels, so they could not account for the demand-side
    dynamics of housing cycles or the collateral transmission mechanism.
  span: s:003
- approach: Single-sector RBC models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Single-sector models lacked the sectoral heterogeneity needed to generate endogenous
    dynamics in both residential versus business investment and in relative house prices, making it impossible
    to produce distinct housing-sector business-cycle behavior.
  span: s:002
- approach: Models without a binding collateral constraint on a subset of households
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without a binding collateral constraint, housing-value fluctuations had no transmission
    mechanism to aggregate consumption, leaving the model unable to explain how housing-market disturbances
    spill over to broader economic activity.
  span: s:008
- approach: Models without nominal rigidities in wages and prices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Flexible-price and flexible-wage versions failed to replicate the observed volatility
    of housing investment or the co-movement patterns between housing and non-housing variables, as real
    responses to shocks were insufficiently amplified.
  span: s:022
operator_interface:
  requires:
  - A multi-sector production structure with at least two distinct capital-accumulation paths
  - A heterogeneous agent population split into at least two discount-factor groups
  - A binding collateral or borrowing constraint linking asset values to agent spending capacity
  - Observable time-series data for both sectors' prices, investment, and aggregate output
  produces:
  - Variance decomposition attributing sectoral fluctuations to structural shocks (demand, technology,
    monetary)
  - Quantified spillover coefficients from asset-price shocks to aggregate consumption and investment
  - Posterior parameter distributions over structural primitives (persistence, LTV, discount factors)
  conflicts_with:
  - Single-sector representative-agent frameworks with no binding borrowing constraint
  - Settings where the collateral parameter is endogenous or time-varying beyond the estimation window
  - Purely flexible-price/wage environments where nominal rigidities are absent
operator_card:
  operator_class: dimensional_lifting
  abstract_form: 'Lift a single-sector equilibrium model into a multi-sector general-equilibrium framework
    by introducing heterogeneous discount-factor agents linked through a binding collateral constraint
    on one agent group, so that fluctuations in one sector''s asset price propagate to aggregate spending
    via the constraint channel.

    '
  before_state: 'A single-sector representative-agent model where all agents share one discount factor,
    asset-price fluctuations have no transmission mechanism to aggregate consumption, and sectoral heterogeneity
    in production or demand is absent.

    '
  obstacle: 'Without a binding collateral constraint on a subset of agents, asset-value fluctuations are
    macroeconomically inert—there is no algebraic path from sector-specific price changes to aggregate
    spending, and technology-only shocks generate sign-reversed correlations between asset prices and
    sector investment.

    '
  transformation: 'Partition the agent population into patient (capital-accumulating, firm-owning) and
    impatient (housing-accumulating, borrowing-constrained) groups with distinct discount factors; impose
    a binding loan-to-value constraint on the impatient group that ties their borrowing capacity to the
    market value of their asset holdings; add sector-specific production functions and a rich shock set
    (demand, technology, monetary, labor-supply) to generate endogenous relative-price dynamics.

    '
  invariant_exploited: 'The collateral constraint creates a direct proportionality between asset values
    and constrained agents'' spending capacity: a Δ% change in asset price yields exactly Δ% change in
    maximum borrowing, which—given the impatient group''s high marginal propensity to consume—amplifies
    into aggregate demand. This proportionality is the invariant amplification identity.

    '
  cost_paid: 'Computational cost of solving a multi-sector DSGE with heterogeneous agents and binding
    constraints (perturbation methods on an expanded state space); Bayesian estimation over a large parameter
    space with calibrated priors; loss of analytical tractability relative to single-sector RBC; the constant-LTV
    calibration cannot capture time-varying financial-friction dynamics outside the estimation window.

    '
  preconditions:
  - At least two agent groups with distinct discount factors (β' < β) exist in the model
  - A binding collateral constraint of the form b' ≤ m · E[collateral value] is imposed on the impatient
    group
  - Sector-specific production technologies with distinct factor intensities are specified
  - Nominal rigidities (price and/or wage stickiness) are present to amplify real responses
  - Observable time-series data spanning multiple business cycles for both sectors
  failure_modes:
  - If the collateral constraint never binds (m → 0 or β' → β), the amplification channel vanishes and
    the model collapses to a standard RBC with no housing spillover
  - If only technology shocks are admitted (no demand-side shock), the model generates a negative correlation
    between asset prices and sector investment, contradicting empirical evidence
  - If the collateral parameter m is held constant but the true financial friction is time-varying (e.g.,
    crisis-period margin calls), the model underestimates tail amplification and cannot reproduce financial-crisis
    dynamics
  - Without nominal rigidities, the model fails to match the observed volatility of sector investment,
    as flexible-price versions under-predict second moments
sources:
- id: W3122247972
  title: 'Housing Market Spillovers: Evidence from an Estimated DSGE Model'
  url: https://doi.org/10.1257/mac.2.2.125
solves:
- P-housing-market-spillovers-evidence-from-an-estimated-dsg
uses:
- collateral_constraint_as_spillover_channel
- heterogeneous_agent_two_sector_dsg
- bayesian_estimation_of_structural_model
breaks_obstacle:
- single_sector_rbc_lacks_sectoral_heterogeneity
- no_financing_friction_linking_asset_prices_to_spending
- calibrated_models_omit_demand_side_shocks
depends_on: []
combines_with:
- W2694190980
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 51.72
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Slow technological progress in the housing sector relative to the non-housing sector explains the upward trend in real housing prices over 40 years, while housing demand and housing technology shocks each explain roughly one-quarter of the volatility of housing investment and prices at business-cycle frequencies [s:001].
- **The Trick:** Build a two-sector DSGE model where impatient households borrow against housing collateral (LTV ratio $m$), so that fluctuations in house values directly shift their borrowing capacity and hence aggregate consumption—making housing a macroeconomically significant spillover channel rather than a niche market [s:008][s:003].
- **Counterfactual:** Without the collateral channel ($\beta' = 1$, no borrowing constraint binding), the model loses its key amplification mechanism: collateral effects are identified as the critical feature generating persistent consumption responses to housing shocks [s:019].

## 1. What Was the Problem?
The U.S. housing market exhibited fast growth in prices and residential investment at the turn of the 21st century, followed by a sharp decline, raising the specter of systemic financial contagion [s:001]. Economists needed a unified model that could simultaneously explain: (1) the long-run upward trend in real house prices, (2) business-cycle volatility in housing investment and prices, and (3) how housing-market disturbances spill over to consumption and business investment [s:001][s:003]. Prior calibrated multi-sector models (e.g., Davis and Heathcote 2005) captured sectoral heterogeneity but considered only technology shocks, omitting demand-side and financial-friction channels [s:003]. The real bottleneck was integrating housing-specific dynamics—collateral constraints, sector-specific labor, and housing demand shocks—into a general-equilibrium framework that could be quantitatively estimated against U.S. data from 1965:I to 2006:IV [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing calibrated models with multi-sector structures dealt with technology shocks only and could not account for the demand-side drivers of housing cycles [s:003]. Single-sector RBC models lacked the sectoral heterogeneity needed to generate endogenous dynamics in both residential versus business investment and in relative house prices [s:002]. The key missing ingredient was a financing friction: without a binding collateral constraint on a subset of households, housing-value fluctuations had no transmission mechanism to aggregate consumption [s:008]. Additionally, models without nominal rigidities in wages and prices could not replicate the volatility of housing investment or the observed co-movement patterns between housing and non-housing variables [s:022]. The bottleneck was thus threefold: (1) no demand-side housing shock, (2) no collateral channel linking house prices to spending, and (3) no price/wage stickiness to amplify real responses [s:019][s:022].

## 3. What Solution Worked
Iacoviello and Neri construct a two-sector DSGE model combining four elements: a multi-sector production structure (housing vs. non-housing), nominal rigidities (price stickiness in consumption, wage stickiness in both sectors), a collateral-constrained impatient household group, and a rich set of structural shocks (housing preference, housing technology, non-housing technology, capital-augmenting technology, monetary, and labor-supply shocks) [s:003]. The impatient households maximize utility over consumption and housing, accumulate only housing (not capital), and face a binding loan-to-value constraint $b'_t \leq m \, E_t[q_{t+1} h'_t \pi_{t+1} / R_t]$ [s:008]. Patient households accumulate capital, own firms, and lend to the impatient group [s:007]. The model is estimated via Bayesian methods over 1965:I–2006:IV, with calibrated depreciation rates, capital shares, and discount factors, and priors on habit parameters, persistence, and Taylor-rule coefficients [s:013][s:016]. The resulting model matches volatilities and correlations of consumption, housing investment, business investment, house prices, and GDP within data confidence intervals [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Two-sector production:** The non-housing sector combines capital and labor to produce consumption and business investment goods; the housing sector combines capital, labor, and land to produce new homes [s:009][s:010]. This generates endogenous relative-price dynamics and different growth paths for residential vs. business investment [s:002].
2. **Collateral constraint on impatient agents:** Impatient households (discount factor $\beta' < \beta$) borrow up to a fraction $m = 0.85$ of expected future housing value, making their spending sensitive to house-price fluctuations [s:008][s:014].
3. **Housing preference shock ($\eta_t$):** Captures cyclical shifts in demand for housing relative to other goods; estimated persistence is 0.96, generating long-lasting house-price increases [s:006][s:019].
4. **Nominal rigidities:** Price stickiness in the consumption sector and wage stickiness in both sectors amplify real responses to all shocks; flexible-price/wage versions fail to match housing-investment volatility [s:010][s:022].
5. **Bayesian estimation:** Posterior estimates identify faster technological progress in the non-housing sector ($A_C$) than in housing ($A_H$), explaining the secular rise in real house prices [s:017][s:012].
6. **Variance decomposition:** Housing demand and technology shocks together explain about half the variance of housing investment and prices; monetary factors explain 15–20 percent; spillovers to consumption are small in variance terms but grow over time (6% in early period, 12% in late period) [s:024][s:003].

## 5. Concrete Walkthrough / Core Equation
Consider the collateral constraint from equation (5): $b'_t \leq m \, E_t\!\left[\frac{q_{t+1} h'_t \pi_{t+1}}{R_t}\right]$ [s:008]. In steady state with binding constraint, borrowing equals $m$ times the expected collateral value. Let us verify a simple deterministic identity: if house prices $q$ rise by 10%, the depreciation rate $\delta_h = 0.01$, and the real interest rate $R = 1.03/4$ (quarterly), then the collateral value—and hence maximum borrowing—rises proportionally for the impatient household. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Calibrated parameters from Table 1 [s:014]
m = 0.85          # LTV ratio
delta_h = 0.01    # depreciation rate of housing
R_quarterly = 1.03**0.25  # quarterly real interest rate from annual 3%

# [d:toy_check] Steady-state collateral value per unit of housing stock
q_ss = 1.0        # normalized real house price
h_ss = 1.0        # normalized housing stock
pi_ss = 1.0       # normalized inflation (steady state)

# [d:toy_check] Maximum borrowing in steady state (binding constraint)
b_max_ss = m * (q_ss * h_ss * pi_ss) / R_quarterly

# [d:toy_check] After a 10% house price shock
q_shock = 1.10
b_max_shock = m * (q_shock * h_ss * pi_ss) / R_quarterly

# [d:toy_check] Verify proportional increase
assert np.isclose(b_max_shock / b_max_ss, 1.10), "Collateral value should rise proportionally with q"
assert np.isclose(b_max_ss, m / R_quarterly), "Steady-state borrowing = m / R"
```

The constraint implies that a 10% rise in house prices increases the impatient household's borrowing capacity by exactly 10%, which—given their high marginal propensity to consume—translates into higher aggregate consumption [s:008][s:019].

## 6. Verification & Where It Breaks
The model successfully matches second moments: standard deviations of consumption (data 1.57%, model median 1.20%), housing investment (data 8.19%, model median 6.65%), business investment (data 4.08%, model median 3.20%), and house prices (data 2.10%, model median 1.70%) all fall within or near the 97.5% posterior intervals [s:021]. Correlations with GDP are also well-captured [s:021]. However, the model has clear limitations: (1) it ignores financing frictions on the firm side, so collateral effects slightly *reduce* sensitivity of investment to monetary shocks rather than amplify it [s:020]; (2) a technology-shocks-only version generates a *negative* correlation between house prices and housing investment, contradicting the data [s:022]; (3) the collateral channel's contribution to consumption variance doubles from 6% (pre-1980s) to 12% (post-1980s), suggesting the mechanism may strengthen over time in ways the constant-$m$ calibration cannot fully capture [s:003][s:016]. The model also cannot account for financial-crisis dynamics beyond the estimated sample period, since the LTV ratio $m$ is held fixed rather than endogenized [s:016].
