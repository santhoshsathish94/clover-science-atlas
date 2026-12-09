---
schema_version: '2.1'
id: W2964383261
kind: solved_problem
title: The Rise of Market Power and the Macroeconomic Implications*
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: fee797f894d8e211a74d430f95f7c0b5f6ea0ba7e69fc1b67f03c1273e7f2409
one_sentence_insight: US average markups rose from 21% to 61% above marginal cost
  between 1980 and 2016, driven entirely by the upper tail while the median stayed
  flat.
the_trick: Instead of estimating demand curves or assuming a model of firm conduct,
  the authors derive markups directly from the first-order condition of a profit-maximizing
  firm's production problem, where the Lagrange multiplier λ equals marginal cost
  and the markup is simply µ = P/λ. This yields a formula µ_it = θ_v_it · (P_it ·
  Q_it) / (P_v_it · V_it) that requires only observable revenue, input cost shares,
  and production-function elasticities—no demand-side data or competitive-conduct
  assumptions needed.
counterfactual: Without the production-function first-order-condition trick, one must
  impose a specific demand system and model of firm conduct (Bertrand, Cournot, etc.),
  which restricts measurement to individual markets and makes economy-wide longitudinal
  tracking impossible. The accounting shortcut of equating average to marginal cost
  imposes constant returns to scale and zero fixed costs, which are empirically false
  and bias the markup measure.
enabling_conditions:
- Firm-level administrative data (Compustat) covering publicly traded firms from 1950
  to 2016 with observed inputs, output, and prices
- Ability to estimate production-function output elasticities θ_v from cost shares
  without specifying consumer demand or conduct
- Revenue-weighted aggregation that captures reallocation of revenues toward high-markup
  firms
- Separate measurement of overhead costs to distinguish genuine market power from
  cost recovery
problem_structure:
  objects: Firm-level production functions Q(K, L, M) mapping observable inputs (capital,
    labor, materials) to output; price P, quantity Q, input prices P_v, input quantities
    V; Lagrange multiplier λ from the constrained profit-maximization problem.
  unknown: The markup µ_it = P_it / MC_it for each firm i at time t, and its aggregate
    distribution and time evolution across the US economy.
  constraints: Marginal cost is fundamentally unobserved; must be recovered from production-side
    first-order conditions. Constant returns to scale and absence of fixed costs are
    not assumed in the solution but are required by the simpler accounting alternative.
    Output elasticities θ_v must be estimated from production functions, not imposed.
  objective: Identify and track the economy-wide distribution of markups over time
    using only supply-side observable data, without imposing demand structure or competitive-conduct
    assumptions.
  regime: Large-N panel of publicly traded US firms spanning 1950–2016, with sector-level
    heterogeneity and time-varying elasticities; aggregate results are revenue-weighted
    to capture reallocation effects.
  invariants: The identity µ_it = θ_v_it · (P_it · Q_it) / (P_v_it · V_it) holds exactly
    by construction from the first-order condition. Revenue shares sum to one. The
    production function's output elasticity θ_v equals the ratio of input cost share
    to the price-to-marginal-cost ratio.
failed_attempts:
- approach: Demand-based structural estimation (Bresnahan 1989; Berry, Levinsohn,
    Pakes 1995)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This approach required estimation of markups through assumptions
    on consumer behavior coupled with profit maximization and an imposed model of
    competition, needing data on consumer demand containing prices, quantities, characteristics,
    consumer attributes, and a specified model of conduct, which limited its applicability
    to particular markets and prohibited macroeconomic-scale questions.
  span: s:003
- approach: Accounting approach equating average cost to marginal cost
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Equating average to marginal costs imposes strong and unrealistic
    restrictions on firm-level cost structures, requiring constant returns to scale,
    absence of fixed costs, and that all relevant factors of production are perfect
    substitutes—conditions that are empirically false and make the measure unreliable
    at scale.
  span: s:006
- approach: Accounting approach using gross or net margins as markup proxies
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The accounting approach relies on directly observable gross or net
    margins but suffers from the inability to directly measure marginal cost of production,
    which is the fundamental quantity needed to compute true markups.
  span: s:006
operator_interface:
  requires:
  - A profit-maximizing agent with an interior optimum on at least one variable input
  - Observed revenue and input cost shares at the unit level
  - A production function estimable from observed inputs and output (yielding output
    elasticities)
  - Constant returns to scale (or overhead costs separately identified and controlled
    for)
  produces:
  - A unit-level markup ratio µ = θ_v · (P·Q)/(P_v·V) computable from observable quantities
    alone
  - Revenue-weighted aggregate markup decomposable into within-unit, between-unit,
    and entry/exit components
  conflicts_with:
  - When fixed costs or overhead are large and not separately identified, marginal
    cost ≠ average variable cost and the identity breaks
  - When the production function is not estimable (e.g., inputs are endogenous and
    no valid instrument exists)
  - When aggregating across heterogeneous units without weighting, Jensen's inequality
    causes systematic understatement of distributional skew
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Extract a dual multiplier from a constrained optimization first-order
    condition to recover an unobservable primal quantity (marginal cost) as the Lagrange
    multiplier on a production constraint, then express a target ratio as the product
    of an estimable elasticity and an observable cost share.

    '
  before_state: 'A set of units each producing output from observable inputs, where
    the marginal cost of production is unobserved and no demand-side or conduct-model
    data is available to infer it.

    '
  obstacle: 'The target quantity (price-to-marginal-cost ratio) depends on an unobservable
    (marginal cost), and prior methods require either a fully specified demand system
    with consumer-level data or an imposed model of strategic conduct, neither of
    which scales to aggregate panel data.

    '
  transformation: 'Form the Lagrangian of the unit''s profit-maximization problem
    subject to a production constraint; identify the Lagrange multiplier λ as marginal
    cost; divide price by λ to obtain the markup; express λ⁻¹ via the first-order
    condition as (output elasticity θ_v) / (input cost share), yielding µ = θ_v ·
    (revenue / input cost) — a formula involving only observables and an estimable
    elasticity.

    '
  invariant_exploited: 'The first-order condition of a smooth constrained optimization
    problem: at an interior optimum, the ratio of the marginal product of any input
    to the shadow price of the constraint equals the ratio of that input''s expenditure
    to total revenue, making the Lagrange multiplier recoverable from cost shares
    without observing it directly.

    '
  cost_paid: 'Requires estimation of a production function (introducing estimation
    error in θ_v); assumes constant returns to scale so that average variable cost
    equals marginal cost; overhead/fixed costs must be separately identified or the
    markup is biased upward; aggregation across heterogeneous units introduces Jensen-inequality
    bias unless revenue-weighted.

    '
  preconditions:
  - Each unit solves a well-defined profit-maximization problem with an interior solution
  - At least one variable input has a cost share that varies sufficiently over time
    or across units to identify the production function
  - The production function is estimable (e.g., via panel data methods controlling
    for productivity)
  - Overhead costs are either negligible or separately measurable so that marginal
    cost ≈ average variable cost
  failure_modes:
  - Large fixed/overhead costs not separated from variable costs cause marginal cost
    to be overestimated and markup to be biased upward
  - If the production function is misspecified (e.g., omitted inputs, incorrect functional
    form), the output elasticity θ_v is biased and the markup identity fails
  - Simple (unweighted) aggregation across heterogeneous units systematically understates
    the upper tail of the markup distribution due to Jensen's inequality on a non-linear
    function
  - In markets with strategic interaction where firms do not take price as given,
    the first-order condition still holds but the interpretation as a competitive
    markup loses its structural meaning
sources:
- id: W2964383261
  title: The Rise of Market Power and the Macroeconomic Implications*
  url: https://doi.org/10.1093/qje/qjz041
solves:
- P-the-rise-of-market-power-and-the-macroeconomic-implicati
uses:
- production-function-first-order-condition
- revenue-cost-share-decomposition
- revenue-weighted-aggregation
breaks_obstacle:
- unobservable-marginal-cost
- demand-system-specification-dependency
- conduct-model-assumption
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 62.57
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Average markups in the US economy rose from 21% above marginal cost in 1980 to 61% by 2016, driven almost entirely by the upper tail of the markup distribution while the median remained unchanged [s:001].
- **The Trick:** Instead of estimating demand curves and assuming a model of firm conduct, the authors derive markups directly from production-function first-order conditions, where the Lagrange multiplier λ equals marginal cost and the markup is simply µ = P/λ [s:008].
- **Counterfactual:** If overhead costs had risen at the same rate as markups, then higher markups would merely reflect cost recovery rather than genuine market power; but the data show markups increased in excess of overhead, and the average profit rate rose from close to 1% in 1980 to around 8% in 2016 [s:004].

## 1. What Was the Problem?

Despite the vital importance of market power in economics, surprisingly little was known about its systematic patterns for the aggregate economy and over time [s:002]. Market power has profound implications: it lowers consumer well-being, decreases the demand for labor, dampens investment in capital, distorts the distribution of economic rents, and discourages business dynamics and innovation [s:002]. The fundamental challenge was that marginal costs of production are fundamentally not observed, requiring more structure to uncover them from the data [s:003]. Traditional approaches relied on assumptions about consumer behavior coupled with profit maximization and an imposed model of how firms compete, such as Bertrand-Nash in prices or Cournot quantity competition [s:003]. These requirements limited the use of the demand approach to particular markets and prohibited its applicability for macroeconomic questions [s:003]. The authors' main goal was to document the evolution of market power for the US economy since the 1950s using firm-level data [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant approach, championed by Bresnahan (1989) and Berry, Levinsohn, and Pakes (1995), required estimation of markups through assumptions on consumer behavior coupled with profit maximization and an imposed model of competition [s:003]. This demand approach needed data on consumer demand containing prices, quantities, characteristics, consumer attributes, and a specified model of conduct [s:003]. The accounting approach, which relies on directly observable gross or net margins, suffers from the inability to directly measure marginal cost of production [s:006]. Equating average to marginal costs imposes strong and unrealistic restrictions on firm-level cost structures [s:006]. The accounting approach also requires constant returns to scale in production, the absence of economies of scale (no fixed costs), and that all relevant factors of production are perfect substitutes [s:007]. These combined limitations meant that measuring markups at scale across the entire economy over decades was essentially impossible with prior methods [s:003].

## 3. What Solution Worked

The authors derive a markup formula from the first-order condition of a profit-maximizing firm with respect to any variable input V, without specifying conduct or a particular demand system [s:008]. The key identity is µ_it = θ_v_it · (P_it · Q_it) / (P_v_it · V_it), where θ_v is the output elasticity of input V, computed as the ratio of the input's cost share to the price-to-marginal-cost ratio [s:008]. The Lagrange multiplier λ from the production constraint is a direct measure of marginal cost, tracing out the value of the objective function as the output constraint is relaxed [s:008]. The output elasticity θ_v is estimated from a production function using firm-level data on inputs and output, making the approach applicable to large administrative datasets like Compustat covering publicly traded firms from 1950 to 2016 [s:009]. This approach avoids the need for demand-side data or assumptions about competitive conduct entirely [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Estimate production function:** For each firm, estimate a production function Q(·) using observed inputs (labor, materials, capital) and output, yielding time-varying, sector-specific output elasticities θ_st [s:011].
2. **Compute output elasticity from cost shares:** The output elasticity of input V equals θ_v_it = (∂Q/∂V_it) · (V_it/Q_it), which from the first-order condition equals (1/λ_it) · (P_v_it · V_it / Q_it) [s:008].
3. **Derive markup:** Substitute marginal cost for the price-to-marginal-cost ratio to obtain µ_it = θ_v_it · (P_it · Q_it) / (P_v_it · V_it), a simple expression requiring only observable revenue and input cost shares [s:008].
4. **Weight by revenue:** Use revenue-weighted averages as the benchmark because a substantial portion of what is happening in the output market is reallocation of revenues towards high-markup firms [s:012].
5. **Decompose aggregate change:** Decompose the rise in average markup into within-firm change, between-firm reallocation, and net entry components, finding that most of the rise occurs within industry rather than between sectors [s:017].
6. **Validate against overhead:** Show that overhead costs rose from 15% to 21% of total cost, but markups increased even more, and firms with the highest overhead costs charge the highest excess markup and therefore have the highest profits [s:004].

## 5. Concrete Walkthrough / Core Equation

Consider a two-firm economy where we verify the core markup identity µ = θ_v · (P·Q)/(P_v·V) using fixed numbers. Firm 1 has output price P=10, quantity Q=100, labor cost share P_v·V = 400, and output elasticity θ_v = 0.6. Firm 2 has P=20, Q=50, P_v·V = 800, and θ_v = 0.7. We compute each firm's markup and verify the revenue-weighted aggregate. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Firm 1
P1, Q1, PvV1, theta_v1 = 10, 100, 400, 0.6
mu1 = theta_v1 * (P1 * Q1) / PvV1  # markup = theta_v * revenue / input_cost

# Firm 2
P2, Q2, PvV2, theta_v2 = 20, 50, 800, 0.7
mu2 = theta_v2 * (P2 * Q2) / PvV2

# Revenue-weighted aggregate markup
rev1, rev2 = P1 * Q1, P2 * Q2
agg_mu = (mu1 * rev1 + mu2 * rev2) / (rev1 + rev2)

# Verify individual markups
assert mu1 == 0.6 * 1000 / 400   # = 1.5
assert mu2 == 0.7 * 1000 / 800   # = 0.875

# Verify aggregate: (1.5*1000 + 0.875*1000) / 2000 = 1.1875
assert np.isclose(agg_mu, 1.1875)
```

The identity µ_it = θ_v_it · (P_it · Q_it) / (P_v_it · V_it) holds exactly by construction from the first-order condition, and the revenue-weighted aggregate correctly aggregates firm-level markups [s:008][d:toy_check].

## 6. Verification & Where It Breaks

The authors validate their approach against US Census data for Manufacturing, Retail, and Wholesale trade, finding that all three series — Compustat COGS-based, Census labor-based, and Census materials-based — indicate the same pattern of rising aggregate markups [s:021]. The Census of Manufactures, which covers the universe of employer establishments with legally required compliance, confirms the pattern found in publicly traded firms [s:010]. However, the approach relies on marginal cost equaling average cost, which requires constant returns to scale and the absence of fixed costs [s:007]. If cost items do not vary with output, the measure cQ is not equal to marginal cost [s:007]. The authors address this by separately analyzing overhead costs and profits, showing that while overhead rose from 15% to 21% of total cost, the markup increase more than compensates for overhead [s:004]. The capital share has been fairly constant, in line with Barkai (2017), so the rise in overhead does not fully explain the markup increase [s:022]. Aggregation bias is also a concern: aggregate data yields markups growing at roughly half the rate of firm-level data, because Jensen's inequality causes aggregation of a non-linear function to understate the skewness in the underlying distribution [s:018].
