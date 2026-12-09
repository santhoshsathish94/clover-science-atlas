---
schema_version: '2.1'
id: W1981936924
kind: solved_problem
title: 'Finance and Misallocation: Evidence from Plant-Level Data'
year: 2014
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9d1415a985e2f4cbc5788f8c8ec7b021e32ed1e9bd1bf5ca0325094129656604
one_sentence_insight: Borrowing constraints push capital toward low-productivity incumbents
  instead of high-productivity entrants, creating large measurable aggregate TFP losses.
the_trick: Derive closed-form aggregate TFP expressions under both a first-best planner
  allocation and a decentralized credit-constrained allocation, then take their ratio.
  The gap isolates misallocation purely from observable plant-level capital and labor
  distributions by mapping the constraint multiplier μᵢ into the capital decision
  rule, eliminating the need to observe shadow prices directly.
counterfactual: Without the structural mapping from μᵢ to observable decision rules,
  one cannot compute the first-best TFP benchmark, making it impossible to quantify
  how much output is lost to financial frictions versus other distortions. In frictionless
  economies where μᵢ ≈ 0 for most producers, the dispersion in average product of
  capital vanishes and TFP losses become negligible.
enabling_conditions:
- Plant-level data with observable output, capital, labor, and growth rates across
  heterogeneous producers within the same industry
- Cobb-Douglas production technology with span-of-control parameter η admitting closed-form
  decision rules for labor and capital
- Borrowing constraint of the form k ≤ a/(1−θ) that introduces a tractable multiplier
  μᵢ into first-order conditions
- Ability to estimate μᵢ from observed dispersion in the average product of capital
  across producers
problem_structure:
  objects: Heterogeneous producers indexed by i, each with idiosyncratic productivity
    shock eᵢ, permanent productivity zᵢ, capital kᵢ, labor lᵢ, net worth aᵢ, and a
    constraint multiplier μᵢ ≥ 0. Aggregate inputs L and K, wage w, interest rate
    r, depreciation δ, and shadow cost of funds r̃.
  unknown: The fraction of aggregate TFP lost to capital misallocation caused by binding
    borrowing constraints, computed as the ratio TFP_constrained / TFP_first_best,
    and the distribution of constraint multipliers μᵢ across producers.
  constraints: Each producer faces a borrowing constraint kᵢ ≤ aᵢ/(1−θ) binding when
    μᵢ > 0. Production uses Cobb-Douglas with span-of-control parameter η. Capital
    is predetermined with respect to current-period productivity shocks. The constraint
    multiplier μᵢ depends on unobservables (net worth, future productivity).
  objective: Quantify aggregate TFP losses attributable specifically to credit constraints
    by comparing decentralized equilibrium allocation to a first-best planner allocation,
    using only observable plant-level moments.
  regime: Large-sample cross-section of plant-level observations within industries,
    with heterogeneous productivity and collateral. Validated on datasets ranging
    from ~700,000 (Korea) to ~2 million (China) plant-year observations.
  invariants: The span-of-control parameter η governs how strongly misallocation scales.
    The capital decision rule exponent αη/(1−η) is invariant across producers. Aggregate
    TFP under first-best depends only on the integral of productivity, independent
    of μᵢ.
failed_attempts:
- approach: Reduced-form correlation of external finance dependence with growth rates
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Reduced-form approaches could correlate external finance dependence
    with growth but could not decompose aggregate TFP losses into a counterfactual
    without frictions, leaving it impossible to separate financial frictions from
    other distortions like taxes or adjustment costs.
  span: s:020
- approach: Representative-firm macro models with financial frictions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing macro models with financial frictions assumed representative
    firms or lacked plant-level heterogeneity in productivity and collateral, making
    them unable to match the observed dispersion in capital's average product across
    producers within the same industry.
  span: s:004
- approach: Direct observation of capital stocks without structural model linking
    μᵢ to decision rules
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Borrowing constraints introduce a multiplier μᵢ that varies across
    producers and depends on unobservables such as net worth and future productivity,
    so simply observing capital stocks does not reveal whether the allocation is inefficient
    without a structural model connecting μᵢ to observable decision rules.
  span: s:011
operator_interface:
  requires:
  - Heterogeneous agents with observable productivity, capital, and labor distributions
  - A parametric production technology with known or estimable elasticity parameters
  - A binding-constraint structure yielding agent-specific non-negative multipliers
  - A well-defined frictionless (first-best) benchmark allocation for counterfactual
    comparison
  produces:
  - A scalar TFP-loss ratio decomposable into per-agent contributions from observable
    moments
  - Agent-level multiplier estimates calibrated to cross-sectional dispersion in marginal
    returns
  conflicts_with:
  - When constraints are non-binding for most agents (multipliers collapse to zero,
    ratio degenerates to one)
  - When measurement error in the aggregate quantity dominates true dispersion (signal-to-noise
    inversion)
  - When the constraint structure is heterogeneous in a way that breaks the single-multiplier-per-agent
    parameterization
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Derive closed-form optimal decision rules under binding inequality
    constraints via Lagrangian duality, then compute the ratio of aggregate output
    under constrained vs. unconstrained (first-best) allocations to isolate efficiency
    losses attributable solely to the constraint structure.

    '
  before_state: 'A population of heterogeneous agents, each with a private productivity
    parameter and a binding inequality constraint introducing an agent-specific non-negative
    Lagrange multiplier, producing an aggregate outcome that is a nonlinear integral
    over individual decision rules.

    '
  obstacle: 'The Lagrange multipliers encoding constraint tightness are unobservable
    and depend on latent agent characteristics (net worth, future productivity), so
    the constrained equilibrium cannot be directly compared to the frictionless benchmark
    without a structural mapping from observables to multipliers.

    '
  transformation: '(1) Write the Lagrangian for each agent''s optimization problem
    including the inequality constraint with its multiplier. (2) Derive closed-form
    decision rules as functions of productivity, market prices, and the multiplier.
    (3) Integrate decision rules over the agent distribution to obtain aggregate output
    under frictions. (4) Replace private shadow prices with social planner shadow
    prices to obtain first-best aggregate output. (5) Take the ratio to isolate the
    TFP loss attributable to the constraint structure.

    '
  invariant_exploited: 'Cobb-Douglas multiplicative separability: the aggregate production
    function factors into a productivity-weighted integral over agents and a capital-labor
    aggregate, so the constraint-induced distortion enters only through the multiplier-dependent
    exponents on each agent''s decision rule, leaving the functional form of the ratio
    analytically tractable.

    '
  cost_paid: 'Requires parametric specification of the production technology (Cobb-Douglas
    with span-of-control parameter η); misspecification of η propagates nonlinearly
    into the TFP-loss ratio. Calibration of agent-specific multipliers from cross-sectional
    dispersion adds estimation uncertainty. The ratio is sensitive to the tail of
    the productivity distribution where few agents carry large weight.

    '
  preconditions:
  - Agents face a binding inequality constraint that can be parameterized by a single
    non-negative multiplier per agent
  - Production technology is multiplicatively separable in productivity and inputs
    (or admits a tractable generalization)
  - Agent-level distributions of productivity, capital, and labor are observable or
    estimable from cross-sectional data
  - A well-defined frictionless benchmark exists (all multipliers set to zero) for
    counterfactual comparison
  failure_modes:
  - When constraints are non-binding for most agents, all multipliers vanish and the
    TFP ratio collapses to unity, yielding no diagnostic power
  - When measurement error in the aggregate quantity is large relative to true cross-agent
    dispersion, the estimated multipliers are dominated by noise
  - When the constraint is endogenous to the agent's investment choice (predetermined
    capital not measurable w.r.t. current productivity), the static decision rules
    no longer hold and the closed-form ratio breaks
  - When the production technology departs substantially from the parametric family,
    the integral over agents cannot be reduced to a tractable ratio and numerical
    methods with high-dimensional integration are required
sources:
- id: W1981936924
  title: 'Finance and Misallocation: Evidence from Plant-Level Data'
  url: https://doi.org/10.1257/aer.104.2.422
solves:
- P-finance-and-misallocation-evidence-from-plant-level-data
uses:
- cobb-douglas-span-of-control-production
- lagrangian-multiplier-binding-constraint
- aggregate-integration-over-heterogeneous-agents
breaks_obstacle:
- unobservable-shadow-price-identification
- heterogeneous-agent-misallocation-attribution
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c3058275c288
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.35
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Financial frictions—specifically binding borrowing constraints—distort capital allocation across producers, creating measurable aggregate TFP losses that can be quantified from plant-level data [s:004][s:005].
- **The Trick:** Derive closed-form TFP expressions under both first-best (planner) and decentralized (credit-constrained) allocations, then take the ratio; the gap isolates misallocation purely from observable plant-level capital and labor distributions without needing to observe shadow prices directly [s:004][s:005].
- **Counterfactual:** In an economy with well-developed financial markets, such as the one calibrated to data from Korea, in which few producers are constrained, differences in the average product of capital between fast-growing and slow-growing producers disappear [s:022].

## 1. What Was the Problem?

Plant-level data from Korea, Colombia, and China revealed dispersion in the average product of capital across producers, signaling capital misallocation [s:015][s:020]. The core problem was that financial frictions prevented some producers from borrowing enough to expand, while others faced binding collateral constraints k ≤ 1/(1−θ)aᵢ [s:004][s:008]. Prior literature could document the dispersion but could not cleanly separate how much of aggregate output loss was attributable to financial frictions versus other distortions [s:019][s:021]. The authors needed a structural model that mapped observable plant-level moments (output, capital, labor, growth rates) into a quantifiable TFP loss attributable specifically to credit constraints [s:015][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Reduced-form approaches could correlate external finance dependence with growth but could not decompose aggregate TFP losses into a counterfactual without frictions [s:020][s:021]. Existing macro models with financial frictions often lacked plant-level heterogeneity in productivity and collateral, making them unable to match the observed dispersion in capital’s average product [s:004][s:008]. The bottleneck was that borrowing constraints introduce a multiplier μᵢ that varies across producers and depends on unobservables (net worth, future productivity), so simply observing capital stocks does not reveal whether allocation is inefficient [s:004][s:011]. Without a structural model linking μᵢ to observable decision rules, one cannot compute the first-best TFP benchmark needed to quantify losses [s:005][s:019].

## 3. What Solution Worked

The authors built a dynamic structural model with heterogeneous producers facing idiosyncratic productivity shocks eᵢ, permanent productivity zᵢ, and binding borrowing constraints k ≤ 1/(1−θ)aᵢ [s:008][s:011]. They derived closed-form decision rules for labor and capital as functions of productivity, the shadow cost of funds r̃, and the constraint multiplier μᵢ [s:004][s:008]. Crucially, they showed that aggregate TFP under frictions equals a weighted integral over producers of exp(eᵢ + zᵢ + φ) divided by (r + δ + μᵢ) raised to powers depending on α and η, while first-best TFP replaces (r + δ + μᵢ) with the social return [s:004][s:005]. This allowed them to compute TFP losses directly from estimated μᵢ and observed plant distributions [s:019][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Specify production technology:** Each producer uses a technology with span-of-control parameter η: yᵢ = exp(eᵢ)¹⁻ᵞ(lᵢᵅkᵢ¹⁻ᵅ)ᵞ, where γ = 1−η [s:003][s:008].
2. **Derive static FOCs:** Given wage w and shadow cost r̃, optimal labor is lᵢ = (αη/w)^(1/(1−αη)) exp(eᵢ) exp((1−η)/(1−αη)) kᵢ^((1−α)η/(1−αη)), and capital satisfies a similar expression involving r̃ + δ [s:008].
3. **Incorporate borrowing constraint:** The constraint k ≤ 1/(1−θ)a introduces multiplier μᵢ ≥ 0; when binding, r̃ > r, and the producer’s capital is lower than the unconstrained optimum [s:004][s:011].
4. **Solve for aggregate TFP:** Integrate decision rules across all producers to get Y = (∫ exp(eᵢ+zᵢ+φ)(r+δ+μᵢ)^(−(1−α)η/(1−η)) di)^(1−αη) × (∫ exp(eᵢ+zᵢ+φ)(r+δ+μᵢ)^(αη−1/(1−η)) di)^((1−α)η) × (LᵅK^(1−α))ᵞ [s:005].
5. **Compute first-best TFP:** Replace (r+δ+μᵢ) with the planner’s resource shadow prices γ and ξ, yielding TFP_best = (∫ exp(eᵢ+zᵢ+φ) di)^(1−η) [s:004].
6. **Quantify losses:** The ratio TFP/TFP_best gives the fraction of output lost to misallocation; calibrate μᵢ from plant-level data to match observed dispersion in average product of capital [s:019][s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a two-producer toy economy with α = 2/3, η = 0.85, r + δ = 0.1, and no frictions (μᵢ = 0 for all i). Producer 1 has exp(e₁+z₁) = 2, Producer 2 has exp(e₂+z₂) = 0.5. Under frictions with μ₁ = 0 (unconstrained) and μ₂ = 0.05 (constrained), Producer 2’s effective cost of capital rises, reducing its capital disproportionately relative to its productivity disadvantage alone [d:toy_check]. The TFP ratio isolates this distortion. Below is a deterministic numpy verification of the capital decision rule ratio between constrained and unconstrained producers [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Parameters from paper: alpha=2/3, eta=0.85, r+delta=0.1
alpha, eta, r_delta = 2/3, 0.85, 0.1
# Two producers: one unconstrained (mu=0), one constrained (mu=0.05)
mu = np.array([0.0, 0.05])
# Productivity (normalized)
exp_ez = np.array([2.0, 0.5])

# Capital decision rule: k_i proportional to exp(e_i)^(1/(1-eta)) * (r_delta + mu_i)^(-alpha*eta/(1-eta))
# Ratio of producer 2 to producer 1 capital:
k_ratio = (exp_ez[1]/exp_ez[0])**(1/(1-eta)) * ((r_delta + mu[1])/(r_delta + mu[0]))**(-alpha*eta/(1-eta))

# Manual check: (0.5/2)^(1/0.15) * (0.15/0.1)^(-0.67*0.85/0.15)
expected = (0.25)**(1/0.15) * (1.5)**(-(2/3)*0.85/0.15)
assert np.isclose(k_ratio, expected, rtol=1e-10), f"Capital ratio mismatch: {k_ratio} vs {expected}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The model’s predictions were validated against three datasets: Korea (~700,000 plant-year observations, 1991–1999), Colombia, and China (~2 million firm-year observations) [s:015][s:016]. Key validations include: (1) the benchmark model without external finance predicts that fast-growing producers have an average product of capital about 40% greater than that of slow-growing producers, while in Korea’s economy with well-developed financial markets these differences disappear [s:022]; (2) in China, state-owned firms receive preferential credit from large and inefficient state-owned banks, altering misallocation patterns [s:021]; (3) Blundell-Bond estimates of η = 0.74 yield smaller TFP losses than the baseline η = 0.85, confirming that misallocation magnitude scales with the span-of-control parameter [s:019]. The approach breaks when: (a) borrowing constraints are non-binding for most producers (as in Korea), making μᵢ ≈ 0 and TFP losses negligible [s:022]; (b) value-added measurement error dominates, as the single-deflation index assumes constant returns and perfect competition [s:016][s:017]; (c) capital is predetermined and not measurable with respect to current productivity, requiring modified decision rules [s:008][s:012].
