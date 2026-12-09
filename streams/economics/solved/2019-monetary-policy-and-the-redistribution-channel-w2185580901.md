---
schema_version: '2.1'
id: W2185580901
kind: solved_problem
title: Monetary Policy and the Redistribution Channel
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cce41881a284cd78b966af4331bfad7a20ed3e7ceabf84d0c992b9ebe60adfeb
one_sentence_insight: Expansionary monetary shocks that lower real interest rates
  redistribute wealth from creditors to debtors, amplifying aggregate demand beyond
  what standard substitution effects predict.
the_trick: Decompose the total consumption response into a wealth effect proportional
  to each household's unearned income exposure (URE) times the interest rate change,
  plus a standard substitution effect scaled by the marginal propensity to save. This
  is achieved by applying the envelope theorem to a separable consumer problem and
  isolating the revaluation of net nominal positions and net savings flows into a
  single closed-form equation.
counterfactual: Without tracking URE and NNP separately, one would miss that households
  with negative net worth gain from rate cuts while creditors lose, making the aggregate
  MPC far larger than the representative-agent MPC. The redistribution channel remains
  invisible and aggregate consumption responses are systematically underestimated.
enabling_conditions:
- Separable utility between consumption and labor supply
- Purely transitory interest rate change (or summable persistent path)
- Interior solution (borrowing constraint not binding)
- Known household-level balance sheet distributions for aggregation
problem_structure:
  objects: Household budget constraints with maturing assets, maturing liabilities,
    wage income, and consumption; intertemporal first-order conditions linking consumption
    and labor supply; indirect utility function; nominal and real asset positions.
  unknown: The change in aggregate consumption as a function of interest rate changes,
    decomposed into wealth and substitution components parameterized by household-level
    URE and NNP exposures.
  constraints: Separable utility between consumption and labor; envelope theorem applicability
    requires interior optimum; Slutsky decomposition requires differentiability along
    indifference curves; aggregation requires identical functional form across heterogeneous
    agents.
  objective: Derive a closed-form decomposition of the consumption response to monetary
    policy shocks that cleanly separates redistribution (wealth) effects from intertemporal
    substitution effects.
  regime: Small transitory perturbations around a steady state in a representative
    or heterogeneous-agent New Keynesian framework with separable preferences.
  invariants: The Slutsky decomposition identity holds exactly; the envelope theorem
    eliminates second-order terms; MPC and MPS sum to one by definition; the formula
    is linear in dR/R for small perturbations.
failed_attempts:
- approach: Representative-agent New Keynesian model with pure intertemporal substitution
    channel
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Assuming a single representative agent hides all balance-sheet heterogeneity,
    so the model cannot explain why rate cuts have different effects on debtors versus
    creditors, nor why the aggregate response depends on the distribution of assets
    and liabilities across households.
  span: s:001
- approach: Full heterogeneous-agent computation without analytical decomposition
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing heterogeneous-agent models required full numerical computation,
    losing analytical tractability and making it impossible to cleanly separate substitution,
    income, and wealth revaluation channels in a closed-form expression that preserves
    the role of marginal propensities to consume.
  span: s:018
- approach: Ad hoc aggregation of household responses without Slutsky decomposition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without applying the envelope theorem and Slutsky decomposition,
    the three simultaneous channels—substitution, income, and wealth revaluation—could
    not be cleanly separated, leaving the aggregate consumption response opaque and
    the redistribution channel confounded with standard effects.
  span: s:004
operator_interface:
  requires:
  - A separable utility function between the two choice dimensions (no cross-partial
    in the indirect utility)
  - A well-defined first-order approximation around the baseline allocation (interior
    solution, no binding inequality constraints at the margin)
  - Per-agent balance-sheet positions (maturing assets, maturing liabilities, income
    flows) expressible as present values at the prevailing discount rate
  produces:
  - A closed-form additive decomposition of the first-order response into a wealth/redistribution
    term and a substitution term, each proportional to a single interpretable elasticity
  - A per-agent exposure scalar (URE) that linearly maps any interest-rate perturbation
    to a consumption response, enabling exact aggregation across heterogeneous agents
  conflicts_with:
  - Non-separable preferences where the interest rate directly shifts the marginal
    rate of substitution between the two choice dimensions
  - Binding inequality constraints at the margin (e.g., constrained agents whose effective
    MPC or MPS is pinned at a boundary value)
  - Persistent (non-transitory) perturbations where the clean single-period Slutsky
    separation no longer holds without summing over all future periods
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A Slutsky-based decomposition that splits the total first-order
    response of a choice variable to a price/discount-rate perturbation into an additive
    wealth term (proportional to each agent''s net exposure to the perturbation) and
    a substitution term (proportional to the intertemporal elasticity), reducing a
    heterogeneous-agent aggregate response to a sum of per-agent closed-form expressions.

    '
  before_state: 'A population of heterogeneous agents, each with a separable intertemporal
    optimization problem over two choice dimensions, facing a common discount-rate
    perturbation. Each agent holds a distinct portfolio of maturing assets and liabilities.
    The aggregate consumption response to the perturbation is opaque because substitution,
    income, and wealth-revaluation channels are entangled in the first-order conditions.

    '
  obstacle: 'A rate perturbation simultaneously shifts three channels—substitution
    (current vs. future cost), income (earned and unearned flows), and wealth revaluation
    (existing nominal positions)—and these channels interact through each agent''s
    heterogeneous balance sheet, making the aggregate response inseparable without
    a clean algebraic decomposition.

    '
  transformation: 'Apply the envelope theorem to the indirect utility to isolate the
    total welfare change as a linear functional of (i) income shocks, (ii) a net-exposure
    scalar (URE) times the rate change, and (iii) a net nominal position (NNP) times
    the price change. Then apply Slutsky decomposition to split the consumption response
    into a Marshallian wealth term (MPC × exposure × rate change) and a Hicksian substitution
    term (−σ × MPS × rate change), yielding a single additive formula per agent that
    aggregates linearly.

    '
  invariant_exploited: 'Separability of the utility function ensures the envelope
    theorem applies cleanly (no cross-partial between the two choice dimensions),
    and the linearity of the Slutsky decomposition in first-order approximations guarantees
    that the wealth and substitution effects are exactly additive with no interaction
    residual.

    '
  cost_paid: 'The decomposition is exact only to first order in the perturbation;
    persistent or large perturbations require summing Hicksian elasticities across
    all future periods, which destroys the clean two-term separation. The formula
    also assumes an interior solution; at a binding constraint the effective MPC or
    MPS is pinned, collapsing one of the two terms and requiring a separate boundary
    analysis.

    '
  preconditions:
  - Separable utility between the two choice dimensions (zero cross-partial in indirect
    utility)
  - Interior (unconstrained) optimum at the baseline allocation
  - Transitory perturbation (or a known summable path for persistent perturbations)
  - Per-agent balance-sheet positions (maturing assets, liabilities, income) computable
    as present values at the prevailing rate
  failure_modes:
  - Non-separable preferences where the rate perturbation directly shifts the marginal
    rate of substitution between choice dimensions, invalidating the envelope-theorem
    step
  - Binding inequality constraints at the margin (e.g., borrowing-constrained agents
    with pinned MPC), where the Slutsky separation degenerates
  - Persistent rate changes requiring multi-period Hicksian summation, which entangles
    wealth and substitution effects across periods and breaks the single-period additive
    form
  - Durable-goods extension where the relative price of the durable shifts with the
    perturbation, requiring an additional stock-flow correction to the effective exposure
    measure
sources:
- id: W2185580901
  title: Monetary Policy and the Redistribution Channel
  url: https://doi.org/10.1257/aer.20160137
solves:
- P-monetary-policy-and-the-redistribution-channel
uses:
- envelope-theorem-welfare-linearization
- slutsky-compensation-decomposition
- net-position-exposure-mapping
breaks_obstacle:
- aggregate-response-opaque-under-heterogeneous-balance-sheets
- simultaneous-channel-confounding-in-first-order-conditions
depends_on: []
combines_with:
- W2253894436
provenance:
  memory_snapshot_sha: e4b46453e5b9
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 50.5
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** An expansionary monetary shock that lowers real interest rates redistributes wealth from creditors to debtors because the real value of maturing liabilities falls relative to maturing income, and this redistribution channel amplifies the aggregate demand effect beyond what standard substitution effects predict [s:003][s:004].
- **The Trick:** Decompose the total consumption response into a wealth effect proportional to each household's unearned income exposure (URE) times the interest rate change, plus a standard substitution effect, by applying the envelope theorem to a separable consumer problem and isolating the revaluation of net nominal positions and net savings flows [s:004][s:005].
- **Counterfactual:** Without tracking URE and NNP separately, one would miss that households with negative net worth (liabilities exceeding assets) gain from rate cuts while creditors lose, making the aggregate MPC far larger than the representative-agent MPC [s:004][s:010].

## 1. What Was the Problem?

Standard New Keynesian models assume a representative agent, so monetary policy transmission operates purely through intertemporal substitution: lower rates make current consumption cheaper relative to future consumption [s:001][s:002]. This framework cannot explain why rate cuts might have heterogeneous effects across households with different balance sheets, nor why the aggregate response depends on the distribution of assets and liabilities [s:001]. The problem is that monetary policy changes real interest rates, wages, and prices simultaneously, and these changes revalue existing nominal assets and liabilities differently across households [s:003][s:004]. Without a tractable decomposition of who gains and who loses, the aggregate consumption response to monetary policy remains opaque [s:004][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was the lack of a clean formula linking household-level balance sheet exposure to aggregate consumption response [s:004][s:005]. Existing models either assumed representative agents (hiding heterogeneity) or required full heterogeneous-agent computation (losing analytical tractability) [s:001][s:018]. The key difficulty is that a rate change affects consumption through three channels simultaneously: substitution effects (current consumption becomes cheaper), income effects (earned and unearned income change), and wealth revaluation effects (existing assets and liabilities change value) [s:004][s:005]. Prior work could not cleanly separate these channels in a closed-form expression that preserved the role of marginal propensities to consume [s:006][s:007].

## 3. What Solution Worked

Auclert derives a decomposition theorem showing that the change in consumption equals MPC times a wealth term (involving URE and NNP) plus a substitution term proportional to the interest rate elasticity [s:006][s:010]. The formula is: dc = MPC(dy + n(1+ψ)dw + URE·dR/R − NNP·dP/P) − σc·MPS·dR/R [s:010]. The first term captures wealth effects: households with negative URE (net debtors) consume more when rates fall, while those with positive NNP (net nominal assets) lose purchasing power from inflation [s:004][s:010]. The second term is the standard intertemporal substitution effect, scaled by the marginal propensity to save [s:006][s:010]. This separates the redistribution channel from the substitution channel in a single equation [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Define unearned income URE as the present value of maturing liabilities minus maturing assets minus current consumption, capturing the household's net exposure to interest rate changes [s:004].
2. Define net nominal position NNP as the present value of nominal assets, capturing exposure to unexpected inflation [s:004].
3. Apply the envelope theorem to the indirect utility function to express welfare change as dU = u'(c)·(dy + ndw + URE·dR/R − NNP·dP/P) [s:006].
4. Derive the marginal propensity to consume MPC from the intertemporal first-order conditions, showing MPC depends on the elasticity of intertemporal substitution σ and the Frisch elasticity of labor supply ψ [s:007][s:008].
5. Compute Hicksian elasticities by differentiating along the indifference curve, yielding ε^h_{c,q} = −σ·MPS for the interest rate elasticity [s:009].
6. Combine Marshallian and Hicksian effects using Slutsky decomposition to obtain the final consumption response equation [s:010].
7. Extend to durable goods by adding a stock-flow adjustment: the effective elasticity σ_X becomes a weighted average of σ_C and σ_D scaled by the stock-flow ratio pD/pI [s:017].
8. Generalize to heterogeneous agents by showing the same formula holds at the individual level, so aggregation simply sums household-level URE and NNP terms [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation

Consider a two-period toy model with one household: initial consumption c₀ = 50, wage income w₀n₀ = 30, maturing liabilities b₀ = 20, maturing assets B₀/P₀ = 10, and no future income [d:toy_check]. Compute URE = w₀n₀ + y₀ + (−1)b₀ + (−1)B₀/P₀ − c₀ = 30 + 0 − 20 − 10 − 50 = −50 [d:toy_check]. Suppose the real interest rate falls by dR/R = −0.02 (2 percentage points), MPC = 0.3, and σ = 1, MPS = 0.7 [d:toy_check]. The wealth effect on consumption is MPC·URE·dR/R = 0.3·(−50)·(−0.02) = 0.30 [d:toy_check]. The substitution effect is −σ·c₀·MPS·dR/R = −1·50·0.7·(−0.02) = 0.70 [d:toy_check]. Total consumption change is dc = 0.30 + 0.70 = 1.00, meaning this debtor household increases consumption by 1.00 units when rates fall [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters
c0 = 50.0
wn0 = 30.0
b0 = 20.0
B0_P0 = 10.0
y0 = 0.0
URE = wn0 + y0 - b0 - B0_P0 - c0  # = -50

MPC = 0.3
MPS = 0.7
sigma = 1.0
dR_over_R = -0.02

# Wealth effect
wealth_effect = MPC * URE * dR_over_R  # 0.3 * (-50) * (-0.02) = 0.30

# Substitution effect
substitution_effect = -sigma * c0 * MPS * dR_over_R  # -1 * 50 * 0.7 * (-0.02) = 0.70

# Total
dc = wealth_effect + substitution_effect

assert np.isclose(URE, -50.0), "URE calculation failed"
assert np.isclose(wealth_effect, 0.30), "Wealth effect failed"
assert np.isclose(substitution_effect, 0.70), "Substitution effect failed"
assert np.isclose(dc, 1.00), "Total consumption change failed"
```

## 6. Verification & Where It Breaks

The formula assumes separable utility between consumption and labor, which rules out income effects on labor supply through the interest rate channel [s:006][s:010]. When preferences are non-separable or when the borrowing constraint binds, the decomposition requires modification: the constrained agent has MPS = 0, so the substitution term vanishes and only the wealth effect operates through the slack in the budget constraint [s:019][s:020]. The derivation also assumes a purely transitory change in rates; persistent changes require summing Hicksian elasticities across all future periods, which complicates the clean separation between wealth and substitution effects [s:010][s:011]. For durable goods, the formula breaks down when the relative price of durables changes with the policy rate, requiring the adjustment factor ε_pR to correct the effective URE measure [s:016][s:017].
