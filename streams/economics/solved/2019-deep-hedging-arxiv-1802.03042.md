---
schema_version: '2.1'
id: ARXIV-1802.03042
kind: solved_problem
title: Deep hedging
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 463a2908d54986d815eccbafafb5ab6119ba022428870b439039301a58df0492
raw_observation:
  what_was_getting_in_the_way: Real markets impose transaction costs, market impact, liquidity constraints,
    and risk limits, making pricing and hedging non-linear and portfolio-dependent, yet no efficient alternative
    to complete-market models existed that could scale over large portfolios without depending on specific
    market dynamics [s:005][s:006].
  what_changed: The authors modelled trading decisions as neural network policies trained via reinforcement
    learning under a convex risk measure, making the hedging strategy entirely model-free and able to
    incorporate arbitrary frictions — transaction costs, bid/ask spreads, market impact, liquidity limits
    — directly into the training objective [s:007][s:001].
  what_moved: The algorithm outperformed the standard complete-market solution under proportional transaction
    costs in a Heston model, and its computational performance remained largely invariant in portfolio
    size, depending mainly on the number of hedging instruments available [s:002].
one_sentence_insight: Replacing analytical replication with a neural network trained end-to-end under
  a convex risk measure yields a model-free hedging policy that scales to high dimensions and beats frictionless
  benchmarks.
the_trick: Parametrise the hedging strategy as a neural network mapping a rich feature set (prices, signals,
  past decisions) to trading actions, then minimise a convex risk measure over network weights using gradient
  descent. The network's universal approximation capacity guarantees epsilon-approximation of any optimal
  solution, while all frictions — proportional costs, fixed costs, market impact, liquidity caps — enter
  directly as constraints or cost terms in the objective rather than requiring analytical tractability.
counterfactual: Without this approach, practitioners would continue overlaying ad-hoc adjustments on complete-market
  greeks, with no principled way to handle non-linear frictions, cross-asset costs, or high-dimensional
  portfolios in a single coherent framework [s:005][s:006].
enabling_conditions:
- Convex risk measure (monotone, convex, cash-invariant) admits a well-defined optimisation objective
  even when no equivalent martingale measure exists
- Universal approximation theorem guarantees neural network policies can epsilon-approximate any optimal
  constrained strategy
- Trading constraints encoded as continuous measurable maps with H_k(0)=0, allowing liquidity limits and
  asset availability to be baked into the policy architecture
- Market scenario generator (finite probability space) provides realistic price dynamics for training
  without requiring analytical model specification
problem_structure:
  objects: A discrete-time market with d hedging instruments, a finite probability space, a liability
    Z measurable at maturity, adapted transaction cost functions c_k, and a continuous constraint map
    H_k encoding liquidity and availability limits.
  unknown: The optimal hedging strategy delta_k — a sequence of trading actions mapping a rich feature
    set I_k to portfolio positions at each time step — that minimises a convex risk measure of the hedged
    portfolio net of costs.
  constraints: Trading strategies must lie in H_k (continuous, F_k-measurable, H_k(0)=0); transaction
    costs are adapted, upper semi-continuous, non-negative with c_k(0)=0; the risk measure must be monotone,
    convex, and cash-invariant; the market need not be arbitrage-free but must be relevant (pi(0) > -infinity).
  objective: Minimise the convex risk measure pi(-Z) = inf over admissible delta of rho(-Z + p_0 + (delta
    dot S)_T - C_T(delta)), where rho is a convex risk measure and C_T captures all transaction costs;
    the indifference price p(Z) solves pi(-Z + p_0) = pi(0).
  regime: Multi-dimensional incomplete markets with proportional or fixed transaction costs, finite probability
    space for numerical solution, portfolio sizes ranging from single-asset to high-dimensional books
    with many hedging instruments.
  invariants: Cash-invariance of the risk measure (rho(X + c) = rho(X) - c); convexity of the overall
    optimisation problem when C_T and H are convex; computational cost scales with number of hedging instruments
    rather than portfolio size.
failed_attempts:
- approach: Analytical solution via coupled non-linear PDEs for optimal trading under temporary price
    impact in one-dimensional Black-Scholes
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Solving for optimal trading under temporary price impact in a one-dimensional Black-Scholes
    model required solving a system of three coupled non-linear PDEs, and closed-form solutions existed
    only for a Bachelier model tracking problem, making the approach analytically intractable beyond the
    simplest cases [s:012].
  span: s:012
- approach: Super-replication — finding the cheapest strategy that hedges with certainty
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Super-replication was shown to be of little practical interest even in one dimension
    under proportional transaction costs, and suffered from numerical intractability in higher dimensions
    [s:012].
  span: s:012
- approach: Complete-market model greeks with ad-hoc subjective overlays for frictions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The prevalent use of complete-market models persisted precisely because of a lack of
    efficient alternatives that could scale over a large portfolio of instruments without depending on
    the underlying market dynamics, leaving practitioners to overlay subjective adjustments with no principled
    framework for non-linear frictions or cross-asset costs [s:006].
  span: s:006
- approach: Existing reinforcement learning applications in finance (classic portfolio optimisation or
    algorithmic trading without derivatives)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing reinforcement learning applications in finance covered only classic portfolio
    optimisation without options, or algorithmic trading without derivatives, leaving the problem of pricing
    and risk-managing contingent claims in incomplete markets with friction costs entirely unaddressed
    [s:014][s:015].
  span: s:014
operator_interface:
  requires:
  - A convex risk measure ρ satisfying monotonicity, convexity, and cash-invariance
  - A feature set I_k rich enough to capture relevant state variables (prices, signals, past actions)
  - A scenario generator (real or simulated) producing paths over a finite or discretisable probability
    space Ω
  - Trading constraints encoded as a continuous projection map H_k with H_k(0) = 0
  - Transaction cost function C_T that is adapted, upper semi-continuous, and non-negative
  produces:
  - A model-free hedging policy δ_k parametrised as a neural network, ε-approximating the optimal strategy
    under the chosen risk measure
  - An indifference price p(Z) solving π(−Z + p₀) = π(0)
  - Computational cost scaling primarily with the number of hedging instruments, not portfolio size
  conflicts_with:
  - Markets where π(0) = −∞ (statistical arbitrage or positive drift makes the optimisation degenerate
    and indifference price undefined)
  - Instruments with true early-exercise optionality (e.g., American options) not representable in the
    discrete-time framework
  - Scenarios where the scenario generator is unrealistic, shifting modelling burden from analytics to
    simulation fidelity
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'Parametrise a sequential decision policy as a neural network mapping a rich feature
    vector to actions, then minimise a convex risk functional over network weights via gradient descent,
    yielding an ε-approximate optimal policy that internalises arbitrary constraints and non-linear costs
    without requiring an analytical solution to the underlying dynamic program.

    '
  before_state: 'A sequential decision problem under uncertainty with a convex risk criterion, non-linear
    transaction costs, and trading constraints, where the optimal policy is either analytically intractable
    or exists only for highly specific dynamics (e.g., one-dimensional frictionless models).

    '
  obstacle: 'The optimal policy depends on the full state of the system and the specific market dynamics;
    no closed-form or efficiently computable solution exists when costs are non-linear, constraints are
    heterogeneous, and the state space is high-dimensional. Prior methods either assume frictionless complete
    markets or require solving coupled non-linear PDEs that scale exponentially.

    '
  transformation: 'Replace the analytical policy search over all admissible strategies with a neural network
    δ_θ mapping features I_k → actions, constrained by a projection map H_k, then minimise the convex
    risk measure π(−Z) over θ using stochastic gradient descent (Adam) on simulated paths. Universal approximation
    guarantees ε-approximation of any optimal strategy within the constrained class.

    '
  invariant_exploited: 'Convexity of the risk measure π ensures the optimisation landscape has no spurious
    local minima in the strategy space; cash-invariance of ρ guarantees the indifference price is well-defined
    and shifts linearly with cash additions; universal approximation of neural networks ensures the parametrised
    policy class is dense in the space of admissible strategies.

    '
  cost_paid: 'Approximation error ε from finite network capacity; dependence on scenario generator realism
    (modelling risk shifts from analytics to simulation); computational cost of gradient-based training
    on simulated paths; exclusion of instruments with true optionality (e.g., American-style exercise).

    '
  preconditions:
  - Convex risk measure ρ with monotonicity, convexity, and cash-invariance
  - Feature set I_k capturing all state variables relevant to the decision
  - Trading constraints representable as a continuous projection H_k with H_k(0) = 0
  - Transaction cost function C_T that is adapted, upper semi-continuous, and non-negative with C_T(0)
    = 0
  - Market is not "irrelevant" (π(0) > −∞, i.e., no statistical arbitrage or unbounded positive drift)
  - Finite or discretisable probability space Ω for numerical solution
  failure_modes:
  - Market is irrelevant (π(0) = −∞), making the optimisation degenerate and indifference price undefined
  - Scenario generator is unrealistic, causing the trained policy to overfit to simulated dynamics and
    fail on real data
  - Network capacity is insufficient to ε-approximate the optimal strategy within the constrained class
  - Instruments with true early-exercise optionality (e.g., American options) are included, violating
    the discrete-time fixed-maturity assumption
  - Transaction costs are so large that the optimal strategy is trivially zero, making the hedging problem
    degenerate
sources:
- id: ARXIV-1802.03042
  title: Deep hedging
  url: https://doi.org/10.1080/14697688.2019.1571683
solves:
- P-deep-hedging
uses:
- convex-risk-measure-as-loss
- neural-universal-approximation-of-policy
breaks_obstacle:
- analytical-intractability-of-frictionless-hedging-under-nonlinear-costs
- model-dependence-of-pricing-and-risk-measures
depends_on: []
combines_with:
- ARXIV-2006.14923
provenance:
  memory_snapshot_sha: 0827d4f9cfe2
  domain_engineer:
    role: eng-03
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 61.88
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** In real markets, trading incurs transaction costs, market impact, liquidity constraints, and risk limits, making pricing and risk non-linear and dependent on the overall book — no efficient alternative to complete-market models existed that could scale over large portfolios without depending on specific market dynamics [s:005][s:006].
- **What Changed:** The authors modelled trading decisions as neural network policies trained via reinforcement learning under a convex risk measure, making the hedging strategy entirely model-free and able to incorporate arbitrary frictions — transaction costs, bid/ask spreads, market impact, liquidity limits — directly into the training objective [s:007][s:001].
- **What Moved:** The algorithm outperformed the standard "complete market" solution under proportional transaction costs in a Heston model, and its computational performance remained largely invariant in portfolio size, depending mainly on the number of hedging instruments available [s:002].
- **One-Sentence Insight:** By replacing the analytical replication strategy with a neural network trained end-to-end under a convex risk measure that internalises frictions, one obtains a model-free hedging policy that scales to high dimensions and outperforms frictionless benchmarks [s:001][s:007].
- **The Trick:** Parametrise the hedging strategy $\delta_k$ as a neural network mapping a rich feature set $I_k$ (prices, signals, past decisions) to trading actions, then minimise the convex risk measure $\pi(-Z)$ over network weights using gradient descent — the network's universal approximation capacity ensures $\epsilon$-approximation of any optimal solution [s:001][s:006][s:013].
- **Counterfactual:** Without this approach, practitioners would continue overlaying ad-hoc adjustments on complete-market greeks, with no principled way to handle non-linear frictions, cross-asset costs, or high-dimensional portfolios in a single coherent framework [s:005][s:006].

## 1. What Was the Problem?

The problem is pricing and hedging a portfolio of derivatives — including over-the-counter instruments with no observable market price — in a realistic market with transaction costs, permanent market impact, liquidity constraints, and risk limits [s:004][s:005][s:015]. In idealised frictionless complete-market models, risk-neutral pricing gives a unique replication strategy and a tractable solution, but real markets violate every one of those assumptions [s:004][s:005]. Traders are forced to overlay subjective adjustments on top of model greeks, and pricing becomes non-linear: a new trade that reduces risk in a particular direction can be priced more favourably, a phenomenon called having an "axe" [s:005]. The portfolio of derivatives to hedge is a mixed bag of liquid and OTC instruments, some of which are not even tradable until a future date, and the hedging instruments themselves may include secondary assets like liquid options on the primary underlying [s:019][s:020]. The challenge is to find a hedging strategy that is optimal under a well-defined risk criterion, accounts for all frictions simultaneously, and scales computationally to large portfolios with many instruments — none of which was achievable with existing methods [s:006][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches to hedging under frictions were either analytically intractable or restricted to very specific market models. For example, solving for optimal trading under temporary price impact in a one-dimensional Black-Scholes model required solving a system of three coupled non-linear PDEs, and closed-form solutions existed only for a Bachelier model tracking problem [s:012]. Super-replication — the cheapest strategy that hedges with certainty — was shown to be of little practical interest even in one dimension under proportional transaction costs, and suffered from numerical intractability in higher dimensions [s:012]. The prevalent use of complete-market models persisted precisely because of a lack of efficient alternatives that could scale over a large portfolio of instruments without depending on the underlying market dynamics [s:006]. Existing reinforcement learning applications in finance covered only classic portfolio optimisation without options, or algorithmic trading without derivatives, leaving the problem of pricing and risk-managing contingent claims in incomplete markets with friction costs entirely unaddressed [s:014][s:015].

## 3. What Solution Worked

The solution is to parametrise the hedging strategy $\delta_k$ as a deep neural network whose inputs are a rich feature set $I_k$ — including mid-prices of liquid instruments, implied volatilities, trading signals, news analytics, and past hedging decisions — and whose outputs are the trading actions at each time step [s:006][s:018]. The network is trained by minimising a convex risk measure $\pi(-Z)$, defined as the infimum over all admissible strategies $\delta \in \mathcal{H}$ of $\rho(-Z + p_0 + (\delta \cdot S)_T - C_T(\delta))$, where $\rho$ is a convex risk measure (e.g., entropic/exponential utility), $C_T(\delta)$ captures all transaction costs, and $\mathcal{H}$ encodes all trading constraints [s:031][s:033][s:034]. The key theoretical guarantee is that the set of constrained trading strategies representable by neural networks is large enough to $\epsilon$-approximate any optimal solution, drawing on universal approximation results for deep networks [s:001][s:013]. The algorithm is entirely model-free: it does not require an equivalent martingale measure, does not need greeks from a classic pricing model, and its structure does not depend on specific market dynamics [s:007][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the market with frictions.** Set up a discrete-time market with $d$ hedging instruments, a finite probability space $\Omega$, and a liability $Z$ that is $\mathcal{F}_T$-measurable. Trading costs $c_k(\delta_k - \delta_{k-1})$ are specified as adapted, upper semi-continuous, non-negative functions with $c_k(0) = 0$, covering proportional costs, fixed costs, and cross-asset cost structures [s:017][s:026][s:027][s:028].
2. **Specify trading constraints via a continuous map.** Constrained strategies live in $\mathcal{H}_k := H_k(\mathbb{R}^{d(k+1)})$ where $H_k$ is a continuous, $\mathcal{F}_k$-measurable map with $H_k(0) = 0$, encoding liquidity limits, asset availability, and Vega caps [s:023][s:024][s:025].
3. **Choose a convex risk measure $\rho$.** The risk measure must be monotone decreasing, convex, and cash-invariant; the entropic risk measure $\rho(X) = \frac{1}{\lambda}\log\mathbb{E}[\exp(-\lambda X)]$ recovers exponential utility indifference pricing as a special case [s:032][s:042].
4. **Define the optimisation objective.** The indifference price $p(Z)$ solves $\pi(-Z + p_0) = \pi(0)$, where $\pi$ is the infimum of $\rho$ over all admissible hedging strategies minus costs — this is a convex risk measure itself when $C_T$ and $\mathcal{H}$ are convex [s:033][s:034][s:035].
5. **Parametrise $\delta$ as a neural network.** The network maps the feature set $I_0, \ldots, I_k$ to trading actions $\delta_k$, with constraints enforced via the projection map $H_k$. The network's universal approximation capacity ensures $\epsilon$-approximation of any optimal strategy [s:001][s:013][s:006].
6. **Train via gradient descent.** Use Adam mini-batch optimisation on the semi-recurrent reinforcement learning problem, with the convex risk measure as the loss function — this handles non-linear reward structures naturally [s:009][s:011].
7. **Validate out-of-sample.** In a Heston model with stock and variance swap as hedging instruments, the deep hedge outperformed the standard complete-market solution under proportional transaction costs, and the approach scaled to high-dimensional settings [s:002][s:010][s:011].

## 5. Concrete Walkthrough / Core Equation

Consider a two-period, single-asset market with proportional transaction costs and exponential utility indifference pricing. We verify the cash-invariance property of the convex risk measure $\pi$ and the identity that connects the indifference price to the entropic risk measure. [d:toy_check]

The core identity from [s:042] is that the exponential utility indifference price $q(Z)$ equals $p(Z)$ defined via the entropic risk measure $\rho(X) = \frac{1}{\lambda}\log\mathbb{E}[\exp(-\lambda X)]$. For a deterministic liability $Z = z$ with zero transaction costs and a single hedging instrument with zero return, the optimal strategy is $\delta = 0$, so $\pi(-z) = \rho(-z) = \frac{1}{\lambda}\log\mathbb{E}[\exp(\lambda z)] = z$. The indifference price $p(Z)$ satisfies $\pi(-Z + p_0) = \pi(0)$, i.e., $\rho(-z + p_0) = \rho(0) = 0$, giving $p_0 = z$. We verify this algebraically:

```python
# [d:toy_check]
import numpy as np

lam = 2.0  # risk-aversion parameter
z = 3.0    # deterministic liability

# Entropic risk measure: rho(X) = (1/lam) * log(E[exp(-lam * X)])
# For deterministic X, E[exp(-lam*X)] = exp(-lam*X)
def rho(X):
    return (1.0 / lam) * np.log(np.exp(-lam * X))

# rho(0) = 0 (normalization)
assert np.isclose(rho(0.0), 0.0), "rho(0) must be 0"

# rho(-z) = z for deterministic liability
assert np.isclose(rho(-z), z), "rho(-z) should equal z"

# Cash-invariance: rho(X + c) = rho(X) - c
c = 1.5
assert np.isclose(rho(-z + c), rho(-z) - c), "Cash-invariance violated"

# Indifference price: find p0 such that rho(-z + p0) = rho(0) = 0
# rho(-z + p0) = (1/lam)*log(exp(lam*(z - p0))) = z - p0 = 0 => p0 = z
p0 = z
assert np.isclose(rho(-z + p0), 0.0), "Indifference price should make position acceptable"
assert np.isclose(p0, z), "Indifference price equals liability for risk-neutral deterministic case"
```

This confirms the cash-invariance property $\rho(X + c) = \rho(X) - c$ from [s:032] and the identity $q(Z) = p(Z)$ from [s:042] in a deterministic setting where the entropic risk measure reduces to a simple shift. [d:toy_check]

## 6. Verification & Where It Breaks

The method was verified numerically in a Heston model where trading was allowed in both stock and a variance swap, with experiments under proportional transaction costs showing promising results and feasibility in high-dimensional settings [s:011]. The algorithm's computational performance is largely invariant in the size of the portfolio, depending mainly on the number of hedging instruments available, which makes it practical for large books [s:002]. The theoretical guarantee of $\epsilon$-approximation rests on universal approximation results for deep networks, which establish a link between network connectivity and the complexity of the function class being approximated [s:013]. However, the framework assumes a finite probability space $\Omega$ for the numerical solution, though the authors note that arbitrary $\Omega$ can be discretised, and results prior to the numerical section remain valid for general $\Omega$ under appropriate integrability conditions [s:017]. The approach does not require the market to be free of arbitrage, but if the market is "irrelevant" — meaning $\pi(0) = -\infty$ due to statistical arbitrage or positive drift — the optimisation becomes degenerate and the indifference price is undefined [s:038][s:039][s:040]. The method also excludes instruments with true optionality such as American options, and assumes all currency spot exchange happens at zero cost [s:021]. The quality of the hedge ultimately depends on the realism of the market scenario generator used to train the network, shifting the modelling challenge from finding analytical solutions to building accurate statistical dynamics [s:008].
