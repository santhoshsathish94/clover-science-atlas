---
schema_version: '2.1'
id: W2109718988
kind: solved_problem
title: Margin-based Asset Pricing and Deviations from the Law of One Price
year: 2011
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9182438d94319a4a2597f2f81846ab3040e7ddb0f92a237470b762758fdfc96f
raw_observation:
  what_was_getting_in_the_way: Standard asset pricing models assumed frictionless capital, so they could
    not explain why securities with identical cash flows traded at different prices during the 2007 liquidity
    crisis, nor why risk-free rates dropped while risky-asset Sharpe ratios spiked [s:002].
  what_changed: The authors introduced margin constraints into a dynamic general-equilibrium model with
    two agent types—risk-averse and risk-tolerant—deriving required returns as a function of both beta
    and margin requirements [s:009].
  what_moved: The model quantitatively predicted the CDS-bond basis, interest-rate spreads, and the effects
    of Fed lending facilities using shadow cost of capital ψ and margin differentials, matching crisis-period
    bases with calibrated parameters µC = 0.03, σC = 0.08, γa = 8, m = 0.4 [s:017].
one_sentence_insight: When margin constraints bind, securities' required returns depend on their margin
  requirements, not just their systematic risk.
the_trick: Model the shadow cost of capital ψ as the Lagrange multiplier on margin constraints, making
  it observable through the LIBOR-GC repo spread [s:009]. By introducing two agent types with different
  risk tolerances—risk-averse agents (γa > 1) and risk-tolerant agents (γb = 1)—the model endogenizes
  the funding pressure that drives margin constraints to bind. The resulting pricing formula decomposes
  expected excess returns into a standard beta term plus a margin premium term y_i ψ m_i, so any two securities
  with identical cash flows but different margins must trade at different prices by exactly ψ times the
  margin gap.
counterfactual: Without margin constraints, all securities would be priced by standard consumption CAPM
  regardless of funding structure [s:010]. The shadow cost of capital would remain zero, bases would never
  appear, and the model could not explain why identical cash flows diverge in price during funding stress.
enabling_conditions:
- Two heterogeneous agent types with distinct risk tolerances (γa > 1 vs γb = 1) creating endogenous leverage
  demand
- Margin constraints specified as explicit linear inequalities on portfolio weights with observable collateral
  haircuts
- Shadow cost of capital ψ observable via the LIBOR-GC repo spread as a real-world proxy
- Margin requirements mi are exogenous, known, and differ across securities with otherwise identical cash
  flows
- Risk-tolerant agent b is the marginal holder whose constraint binds, making ψ well-defined
problem_structure:
  objects: Securities with cash flows, margin requirements mi ∈ [0,1], portfolio weight vectors θi for
    two agent types, and a consumption-based risk-free rate rc.
  unknown: The cross-sectional map from margin requirements and systematic risk (beta) to expected excess
    returns µi − rc, and the equilibrium basis between securities with identical cash flows but different
    margins.
  constraints: Each agent's portfolio must satisfy ∑i mi|θi| + ηu ≤ 1 (margin constraint). Agent a cannot
    trade derivatives. Risk-tolerant agent b's constraint binds when wealth share cb drops below a threshold
    (~0.22 in calibration).
  objective: Derive a closed-form pricing formula decomposing expected excess returns into a systematic-risk
    (beta) component and a margin-premium component, then prove the basis between two securities equals
    ψ(mi − mk) or ψ(mi + mk) depending on position direction.
  regime: Dynamic general-equilibrium regime where margin constraints bind (funding stress). In normal
    times ψ → 0 and margin effects vanish, recovering standard CAPM [s:010].
  invariants: The shadow cost ψ is the same across all margin-constrained securities at a given time.
    The decomposition µi − rc = βCb,i + y_i ψ m_i holds regardless of the number of securities. The basis
    between two identical-cash-flow securities depends only on their margin gap and ψ, not on their individual
    betas.
failed_attempts:
- approach: Frictionless capital markets with uniform funding costs (standard consumption CAPM)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These models assumed all investors faced the same funding costs, leaving no mechanism
    to connect funding constraints to cross-sectional return differences, so they could not explain why
    identical cash flows traded at different prices [s:005].
  span: s:005
- approach: Ad hoc liquidity and volatility frictions (Gromb and Vayanos 2002; Brunnermeier and Pedersen
    2009)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models documented empirical patterns of liquidity spirals but did not provide a
    general-equilibrium model where margin constraints generated testable pricing formulas, so they could
    not predict when or why bases would appear [s:005].
  span: s:005
- approach: Limited arbitrage models treating price deviations as exogenous (Shleifer and Vishny 1997)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These models explained price deviations but treated them as exogenous rather than deriving
    them from first principles, so the shadow cost of capital never emerged endogenously from binding
    constraints and varied with macroeconomic conditions [s:009].
  span: s:005
operator_interface:
  requires:
  - A constrained optimization problem with at least one binding inequality constraint whose multiplier
    is unobservable a priori
  - Heterogeneous agents with differing risk tolerances or constraint tightness so that the constraint
    binds for at least one agent type
  - At least two structurally identical entities that differ in their constraint parameters, enabling
    a measurable differential
  produces:
  - A closed-form decomposition of each entity's required return (or cost) into a systematic-risk term
    and a constraint-intensity term proportional to the shadow multiplier
  - An observable proxy for the shadow multiplier via a measurable inter-entity spread, enabling real-time
    calibration
  - Predicted price bases between entity pairs as a deterministic function of the shadow multiplier and
    their constraint-parameter difference
  conflicts_with:
  - When the shadow multiplier is driven to zero by external intervention (e.g., artificial rate suppression),
    the observable proxy becomes biased and the decomposition loses predictive power
  - When multiple distinct constraints bind simultaneously and interact, the single-multiplier decomposition
    breaks down
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'Introduce binding inequality constraints into a general-equilibrium optimization, derive
    the Lagrange multiplier (shadow cost) as the dual variable, and decompose each entity''s equilibrium
    payoff into a systematic-risk component plus a constraint-intensity premium proportional to the shadow
    cost times the entity''s constraint parameter.

    '
  before_state: 'A market or allocation system with heterogeneous agents where all entities face identical
    funding conditions, so equilibrium prices are determined solely by systematic risk (beta) and no price
    dispersion exists among entities with identical cash flows or payoffs.

    '
  obstacle: 'The model assumes frictionless capital, so there is no mechanism to generate price dispersion
    among entities with identical payoffs; the shadow cost of constrained resources is unobservable and
    cannot be calibrated from equilibrium conditions alone.

    '
  transformation: 'Add explicit inequality constraints (margin/collateral requirements) per entity to
    the agent''s optimization problem, derive the Lagrange multiplier ψ on the binding constraint as the
    shadow cost of capital, and prove that expected excess returns decompose as β·(systematic premium)
    + y·ψ·m, where m is the entity-specific constraint parameter and y indicates which agent type holds
    the position.

    '
  invariant_exploited: 'Complementary slackness of the KKT conditions: when the constraint binds, the
    multiplier is strictly positive and the shadow cost enters the pricing kernel additively, so the price
    differential between two entities with identical payoffs but different constraint parameters is exactly
    ψ·Δm — a deterministic identity, not a statistical residual.

    '
  cost_paid: 'Requires exogenous specification of constraint parameters (margins) per entity; the shadow
    cost must be proxied by an observable spread that may be biased under external intervention; the two-agent-type
    heterogeneity is a simplifying assumption that breaks when multiple constraint-binding agent types
    interact.

    '
  preconditions:
  - At least one agent type faces a binding inequality constraint on portfolio or resource allocation
  - Agent heterogeneity in risk tolerance or constraint tightness is sufficient to make the constraint
    bind for at least one type
  - The shadow multiplier is non-degenerate (positive) and not suppressed by external intervention
  - Constraint parameters are exogenous and observable (or at least differentiable across entity pairs)
  failure_modes:
  - When the shadow multiplier approaches zero (abundant unconstrained liquidity), the constraint premium
    vanishes and the decomposition collapses to the frictionless baseline
  - When multiple distinct binding constraints interact, a single Lagrange multiplier is insufficient
    and the additive decomposition fails
  - When the observable proxy for the shadow cost is artificially suppressed (e.g., by external rate intervention),
    the predicted bases are biased downward
  - When agent heterogeneity extends beyond two types with different constraint structures, the closed-form
    pricing formula no longer holds in simple additive form
sources:
- id: W2109718988
  title: Margin-based Asset Pricing and Deviations from the Law of One Price
  url: https://doi.org/10.1093/rfs/hhr027
solves:
- P-margin-based-asset-pricing-and-deviations-from-the-law-o
uses:
- lagrange-multiplier-shadow-pricing
breaks_obstacle:
- frictionless-capital-blindness-to-binding-constraints
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7894d72fef62
  domain_engineer:
    role: eng-03
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 58.89
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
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
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Standard asset pricing models assumed frictionless capital, so they could not explain why securities with identical cash flows traded at different prices during the 2007 liquidity crisis, nor why risk-free rates dropped while risky-asset Sharpe ratios spiked [s:002].
- **What Changed:** The authors introduced margin constraints into a dynamic general-equilibrium model with two agent types—risk-averse and risk-tolerant—deriving required returns as a function of both beta and margin requirements [s:009].
- **What Moved:** The model quantitatively predicted the CDS-bond basis, interest-rate spreads, and the effects of Fed lending facilities using shadow cost of capital and margin differentials [s:004].
- **One-Sentence Insight:** When margin constraints bind, securities' required returns depend on their margin requirements, not just their systematic risk [s:009].
- **The Trick:** Model the shadow cost of capital ψ as the Lagrange multiplier on margin constraints, making it observable through the LIBOR-GC repo spread [s:009].
- **Counterfactual:** Without margin constraints, all securities would be priced by standard consumption CAPM regardless of funding structure [s:010].

## 1. What Was the Problem?

During the 2007 global liquidity crisis, securities with nearly identical cash flows traded at dramatically different prices, creating "bases"—price gaps that violated the Law of One Price [s:002]. Traditional asset pricing models could not explain why Treasury rates dropped sharply while interest-rate spreads increased, or why hedge funds relying on bank funding became forced sellers [s:002]. The CDS-bond basis, for example, showed corporate bonds yielding more than comparable credit derivatives despite identical default risk [s:004]. Existing models lacked a mechanism to connect funding constraints to cross-sectional return differences [s:005]. The problem was not just explaining the crisis but building a general framework where margin requirements systematically affected required returns [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior models either assumed frictionless capital markets where all investors faced the same funding costs, or they introduced frictions ad hoc without deriving their equilibrium pricing consequences [s:005]. The literature on market liquidity and volatility (Gromb and Vayanos 2002, Brunnermeier and Pedersen 2009) documented empirical patterns but did not provide a general-equilibrium model where margin constraints generated testable pricing formulas [s:005]. Models with limited arbitrage (Shleifer and Vishny 1997) explained price deviations but treated them as exogenous rather than deriving them from first principles [s:005]. The key bottleneck was the absence of a model where the shadow cost of capital emerged endogenously from binding constraints and varied with macroeconomic conditions [s:009]. Without this, researchers could not predict when or why bases would appear [s:004].

## 3. What Solution Worked

The authors built a dynamic general-equilibrium model with two agent types: risk-averse agents (pension funds, retail investors) with low risk tolerance γa > 1, and risk-tolerant agents (banks, hedge funds) with logarithmic utility γb = 1 [s:007]. Each security carries a margin requirement mi ∈ [0,1], and agents face the constraint ∑i mi|θi| + ηu ≤ 1, where θi is the portfolio weight and ηu is uncollateralized borrowing [s:007]. The breakthrough was deriving Proposition 1: a security's expected excess return equals µi − rc = βCb,i + yiψtmi, where ψt is the shadow cost of capital and yi indicates the risk-tolerant agent's position [s:009]. This formula decomposes returns into systematic risk (beta) and margin-based funding costs [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define margin constraints explicitly:** Each agent's wealth must satisfy ∑i mi|θi| + ηu ≤ 1, where margins reflect collateral haircuts on each position [s:007].
2. **Introduce heterogeneous risk aversion:** Risk-averse agent a has γa > 1, risk-tolerant agent b has γb = 1, creating demand for leverage from agent b [s:007].
3. **Derive the Lagrange multiplier:** The shadow cost ψ emerges as the multiplier on agent b's margin constraint, representing the marginal value of relaxing funding by one dollar [s:009].
4. **Prove the margin CAPM:** Expected excess returns decompose as µi − rc = λββi + λm,imi, where λm,imi is the margin premium [s:011].
5. **Connect to observable spreads:** Proposition 2 shows ru − rc = ψ, so the LIBOR-GC repo spread directly measures the shadow cost of capital [s:009].
6. **Predict the basis:** For securities with identical cash flows but different margins, the basis equals ψ(mi − mik) when agent b is long both, or ψ(mi + mik) when long/short [s:011].
7. **Calibrate with realistic parameters:** Using µC = 0.03, σC = 0.08, γa = 8, m = 0.4, the model matches crisis-period bases and interest-rate spreads [s:017].
8. **Validate empirically:** The CDS-bond basis tracks the LIBOR-GC spread over time, and cross-sectional bases scale with margin differentials as predicted [s:020].

## 5. Concrete Walkthrough / Core Equation

Consider a simple two-security example: a corporate bond (security i) and a CDS (derivative ik) with identical default risk but different margins [d:toy_check]. Let the shadow cost of capital be ψ = 0.10 (10%), the bond margin be mi = 0.25 (25%), and the CDS margin be mik = 0.05 (5%) [s:004]. When agent b is long both securities, Proposition 5 predicts the basis equals ψ(mi − mik) = 0.10 × (0.25 − 0.05) = 0.02, or 2% [s:011]. This matches the empirical CDS-bond basis during the crisis [s:004]. The formula µi − µik = ψ(mi − mik) is deterministic given the parameters [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:004]
psi = 0.10  # shadow cost of capital
m_i = 0.25  # bond margin
m_ik = 0.05  # CDS margin

# Proposition 5: basis when long both securities
basis = psi * (m_i - m_ik)

# Verify against empirical value from [s:004]
assert abs(basis - 0.02) < 1e-10, f"Basis should be 2%, got {basis}"
```

## 6. Verification & Where It Breaks

The model's predictions hold when margin constraints bind, which occurs when agent b's wealth share cb drops below 0.22 in the calibrated economy [s:017]. During normal times with abundant liquidity, ψ approaches zero and margin effects vanish [s:010]. The framework assumes margins are exogenous and observable, but in practice margins are opaque and vary with market stress [s:020]. The model also assumes agent a cannot trade derivatives, which may not hold in all markets [s:008]. Empirically, the LIBOR-GC spread underestimates the true shadow cost during periods of Fed intervention, because the Fed keeps LIBOR artificially low [s:020]. The model breaks down when multiple binding constraints interact or when agent heterogeneity extends beyond two types [s:014].
