---
schema_version: '2.1'
id: W2123931028
kind: solved_problem
title: A Macroeconomic Model with a Financial Sector
year: 2014
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 36ed0079aae8699e15535a9befb20cbc0aea84fb88bebc626729f432748f3c17
one_sentence_insight: Agency frictions tighten when an expert's net worth falls, making
  aggregate net worth distribution the key state variable driving risk premia and
  capital allocation.
the_trick: The authors reduce the full economy to two state variables—the shares of
  net worth belonging to entrepreneurs and intermediaries—and derive a closed system
  of ODEs governing their dynamics. This reduction exploits two contracting restrictions
  (profit allocation depends only on total capital value, and no lockups are allowed)
  so that the expert's incentive constraint collapses to a function of net worth alone,
  enabling computation of the stationary density via a Kolmogorov forward equation
  without solving an intractable dynamic contracting problem at every point in time.
counterfactual: Without this two-variable reduction, macro models with financial frictions
  would remain confined to partial-equilibrium or reduced-form specifications, unable
  to trace how agency costs propagate through aggregate capital prices and output.
  The state space would explode because every expert's net worth, the aggregate capital
  stock, the price of capital, and the wealth distribution would all interact simultaneously.
enabling_conditions:
- Profit allocation in contracts depends on total capital value rather than separate
  shocks to capital quantity or price, collapsing the contracting problem to expert
  net worth alone.
- No lockups are allowed—any party can break the contractual relationship at any moment—so
  the expert's continuation value depends only on current net worth, not on past performance
  history.
- The expert's incentive constraint takes the closed-form first-order condition Delta_t
  = h'(b_t), linking equity stake directly to the marginal benefit of diversion.
- The stationary density of net worth shares can be computed by solving a Kolmogorov
  forward equation with well-defined boundary conditions at zero (solvency) and at
  the consumption threshold.
problem_structure:
  objects: Experts (entrepreneurs and intermediaries) managing physical capital under
    a productive technology, financed partly by household equity; each expert holds
    a net worth n_t and an equity stake Delta_t in the managed capital. Aggregate
    capital stock k_t, price of capital q_t, and the distribution of net worth across
    experts.
  unknown: The stationary density of net worth shares (eta_t for entrepreneurs, eta^I_t
    for intermediaries), the equilibrium price of capital q(eta), the expert's continuation
    value theta(eta), and the endogenous risk premium on expert capital.
  constraints: Incentive compatibility requires the expert to absorb project risk
    through net worth (skin in the game). Profit allocation depends on total capital
    value, not separate shocks. No lockups are permitted. The expert's net worth must
    remain non-negative (solvency constraint at eta = 0). The expert's continuation
    value must satisfy a transversality condition.
  objective: Characterize the general-equilibrium dynamics of capital prices, leverage,
    and risk premia as functions of the net worth distribution, and prove existence
    of a stationary density for the net worth shares.
  regime: Continuous-time general equilibrium with aggregate shocks; the analysis
    operates in the regime where the expert's net worth share eta_t is a one-dimensional
    diffusion (or two-dimensional with intermediaries), and boundary behavior near
    eta = 0 determines whether a non-degenerate stationary distribution exists.
  invariants: The expert's equity stake Delta_t is pinned down by the incentive constraint
    Delta_t = h'(b_t) at every instant. The deadweight loss from agency is a deterministic
    function of the equity stake. The total capital stock evolves according to the
    productive technology net of agency deadweight losses. The martingale property
    of the expert's continuation value is preserved under the Bellman equation.
failed_attempts:
- approach: Direct solution of continuous-time dynamic contracting with moral hazard
    embedded in a full general-equilibrium macro model with aggregate shocks.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The contracting problem with continuous-time moral hazard is notoriously
    intractable because the expert's incentive constraint involves a first-order condition
    linking equity stake to the marginal benefit of diversion, and embedding this
    into a general-equilibrium macro model with aggregate shocks creates a state space
    explosion where every expert's net worth, the aggregate capital stock, the price
    of capital, and the distribution of wealth all interact simultaneously.
  span: s:002
- approach: Partial-equilibrium or reduced-form financial friction specifications
    that bypass explicit dynamic contracting.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without a principled microfoundation of agency problems between experts
    and outside investors, macro models cannot generate endogenous leverage cycles,
    risk premia, and capital misallocation from first principles, leaving financial
    frictions as ad hoc add-ons rather than jointly determined equilibrium objects.
  span: s:001
- approach: Allowing profit allocation to depend on separate shocks to capital quantity
    and capital price, or permitting lockup clauses in contracts.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These richer contracting spaces would require the contract to depend
    on a summary of past performance history rather than only current expert net worth,
    dramatically expanding the state space and making the model unsolvable or uncalibratable.
  span: s:003
operator_interface:
  requires:
  - A scalar aggregate state variable whose dynamics are driven by a stochastic law
    of motion with endogenous feedback (lower state → tighter constraint → higher
    cost → further state reduction)
  - A well-defined boundary at zero (absorbing or reflecting) for the aggregate state
    variable
  - Contractible profit allocation that depends only on aggregate value, not on separate
    shock realizations
  - No lockup or commitment device available to any party
  produces:
  - A closed low-dimensional system of ODEs (or Kolmogorov forward equation) governing
    the stationary density of the aggregate state variable
  - Endogenous risk premia expressed as a function of the volatility of the constrained
    agent's continuation value
  - Existence/uniqueness conditions for a non-degenerate stationary density via an
    integral divergence criterion
  conflicts_with:
  - When the drift near the boundary is too weak relative to volatility (integral
    condition ∫ 2μ/σ² dx diverges), the stationary density degenerates and the reduction
    yields no useful interior equilibrium
  - When agents of different types cannot be collapsed into a single aggregate share
    without loss (heterogeneous monitoring technologies or non-separable contracting
    frictions)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A high-dimensional dynamic contracting problem with endogenous feedback
    is reduced to a closed low-dimensional system by identifying a scalar aggregate
    state variable whose dynamics, together with a boundary-value problem for its
    stationary density, fully determine equilibrium prices and risk premia.

    '
  before_state: 'A dynamic contracting problem in which each agent''s incentive constraint
    depends on their individual net worth, which evolves stochastically under aggregate
    shocks, creating a high-dimensional coupled system of HJB/Bellman equations indexed
    by agent state.

    '
  obstacle: 'State-space explosion: embedding continuous-time moral hazard into a
    general-equilibrium setting couples every agent''s net worth, aggregate capital,
    prices, and the wealth distribution, making direct solution or calibration intractable.

    '
  transformation: '(1) Impose two contracting restrictions—profit allocation depends
    only on aggregate value (not separate shocks) and no lockups are allowed—so that
    the incentive constraint depends only on a scalar net-worth share. (2) Define
    the aggregate state as the share of total net worth held by constrained agents.
    (3) Derive a law of motion for this share driven by capital returns net of endogenous
    deadweight loss. (4) Solve the Kolmogorov forward equation for the stationary
    density of the share, with boundary conditions at zero (solvency) and at the consumption
    threshold. (5) Express equilibrium risk premia as a function of the volatility
    of the constrained agent''s continuation value evaluated at the stationary distribution.

    '
  invariant_exploited: 'The contracting restrictions ensure that the incentive constraint
    and deadweight loss depend only on the scalar equity stake Δ_t, which is a deterministic
    function of the agent''s net worth via the first-order condition Δ_t = h''(b_t).
    This collapses the agent-level heterogeneity into a single aggregate share variable,
    exploiting the fact that profit allocation is a function of total capital value
    rather than individual shock realizations.

    '
  cost_paid: '(1) The contracting restrictions (no lockups, aggregate-value-only allocation)
    are economically restrictive and rule out richer incentive schemes. (2) The reduction
    to one or two state variables is exact only when all constrained agents are homogeneous
    in technology and contracting; heterogeneous agents require additional state variables.
    (3) The stationary density may fail to exist (integral divergence at the boundary),
    in which case the long-run distribution degenerates to a point mass near zero.

    '
  preconditions:
  - Agent incentive constraint is a first-order condition linking equity stake to
    a marginal benefit function, yielding a deterministic deadweight-loss schedule.
  - Profit allocation is contractible only as a function of aggregate value, not as
    a function of individual shock realizations.
  - No lockup or commitment device is available; any party can exit at any time.
  - All constrained agents share the same technology and contracting technology (or
    can be collapsed into a single aggregate share).
  - The aggregate state variable has a well-defined boundary at zero (solvency constraint).
  failure_modes:
  - When the drift near the boundary is insufficiently strong relative to volatility
    (∫ 2μ(x)/σ(x)² dx diverges), the stationary density does not exist and the aggregate
    state is absorbed near zero with probability one, destroying the interior equilibrium.
  - When agents are heterogeneous in monitoring technology or contracting frictions,
    the single-share reduction is invalid and the state space re-expands.
  - When the contracting restrictions are relaxed (e.g., lockups allowed or shock-specific
    allocation permitted), the incentive constraint depends on additional state variables
    and the reduction breaks down.
sources:
- id: W2123931028
  title: A Macroeconomic Model with a Financial Sector
  url: https://doi.org/10.1257/aer.104.2.379
solves:
- P-a-macroeconomic-model-with-a-financial-sector
uses:
- dynamic-contracting-incentive-constraint
- kolmogorov-forward-equation-stationary-density
- bellman-martingale-verification
breaks_obstacle:
- high-dimensional-state-explosion-in-dynamic-contracting-macro-models
- intractable-continuous-time-moral-hazard-contracting
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c2bb0d707dc4
  domain_engineer:
    role: eng-03
    exec_on: eng-18
    box: BoxE
    port: '19018'
    tok_s: 63.06
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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
- **One-Sentence Insight:** Agency frictions intensify when an agent's net worth falls, so the aggregate net worth of end borrowers and intermediaries becomes a critical macroeconomic state variable that drives risk premia, capital allocation, and the entire equilibrium dynamics of the economy [s:001].
- **The Trick:** The authors reduce the full economy to two state variables—the shares of net worth belonging to entrepreneurs (η_t) and intermediaries (η^I_t)—and derive a closed system of ODEs for their dynamics, enabling computation of the stationary density and endogenous risk premia without solving an intractable dynamic contracting problem at every point in time [s:006].
- **Counterfactual:** Without this reduction, macro models with financial frictions would remain confined to partial-equilibrium or reduced-form specifications, unable to trace how agency costs propagate through aggregate capital prices and output [s:001].

## 1. What Was the Problem?
Standard macroeconomic models lacked a principled financial sector where agency problems between experts (entrepreneurs/intermediaries) and outside household investors could generate endogenous leverage cycles, risk premia, and capital misallocation [s:001]. The core issue was that incentive provision requires the agent to have "skin in the game"—the expert must absorb some project risk through net worth—yet when aggregate risk exposures of constrained agents cannot be hedged, macroeconomic outcomes are distorted [s:001]. The problem was to build a general-equilibrium macro model where balance sheets, agency costs, and capital prices are jointly determined, with the agency friction endogenously linked to the net worth of end borrowers and intermediaries [s:001]. Prior corporate finance models of agency (e.g., Townsend 1979, DeMarzo and Sannikov 2006, Sannikov 2012) existed but had not been embedded into a full macro framework with capital accumulation and aggregate shocks [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was twofold. First, dynamic contracting problems with continuous-time moral hazard are notoriously intractable: the expert's incentive constraint involves a first-order condition linking equity stake Δ_t to the marginal benefit of diversion b'(Δ_t), and the expert's net worth follows a stochastic law of motion driven by capital returns net of the deadweight loss from agency [s:002]. Second, embedding such contracting into a general-equilibrium macro model with aggregate shocks creates a state space explosion—every expert's net worth, the aggregate capital stock, the price of capital, and the distribution of wealth all interact [s:006]. Without a tractable reduction, the model could not be solved or calibrated. The contracting space itself imposed restrictions: profit allocation was determined by total capital value (shocks to k_t or q_t separately were not contractible), and lockups were not allowed—any party could break the contractual relationship at any moment [s:003]. These restrictions simplified analysis by focusing only on expert net worth rather than a summary of past performance history, but they still left a high-dimensional problem [s:003].

## 3. What Solution Worked
The authors construct a macro model where experts manage capital under a productive technology, financed partly by household equity, and derive equilibrium dynamics governed by two state variables: η_t (the share of net worth belonging to entrepreneurs) and η^I_t (the share belonging to intermediaries) [s:006]. The key mechanism is that the expert's equity stake Δ_t = h'(b_t) determines the deadweight loss rate b(Δ_t) − h(b(Δ_t))/Δ_t from the agency problem, and the expert's net worth evolves according to a law of motion driven by capital gains minus this deadweight loss [s:002]. The equilibrium risk premium on expert capital satisfies E[drk_t] − r dt = −σ^θ_t (σ + σ^q_t) dt when ψ_t > 0, linking the price of capital to the volatility of the expert's continuation value [s:012]. The stationary density of η_t is computed by solving a Kolmogorov forward equation, with boundary conditions at η = 0 (solvency constraint) and η* (where experts consume) [s:013]. The model also incorporates a double moral-hazard structure with intermediaries who monitor entrepreneurs at cost, reducing diversion benefits [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Microfoundation of agency:** The expert holds a fraction Δ_t of equity and receives income flow h(b_t)dt from diversion; the incentive constraint Δ_t = h'(b_t) pins down the deadweight loss from agency as a function of the equity stake [s:002].
2. **Net worth dynamics:** The expert's net worth follows d(n_t/n_t) = x_t(E[drk_t] − r dt) + ... − deadweight loss, so lower net worth tightens incentives and raises the deadweight loss, creating a feedback loop [s:002].
3. **Contracting restrictions:** Two restrictions are imposed—(A) profit allocation depends on total capital value, not separate shocks to k_t or q_t, and (B) no lockups are allowed—simplifying the analysis to depend only on expert net worth [s:003].
4. **Reduction to two state variables:** The equilibrium depends on η_t and η^I_t; in special cases (e.g., if entrepreneurs and intermediaries can contract on aggregate shocks among themselves), the sum η_t + η^I_t suffices [s:006].
5. **Bellman equation and martingale verification:** The expert's continuation payoff θ_t satisfies a Bellman equation (12); Lemma II.1 shows that if the Bellman equation holds and the transversality condition is satisfied, then θ_t is indeed the expert's maximal expected future payoff, verified via a martingale argument [s:010].
6. **Stationary density computation:** The stationary density d(x) is found by solving D'(x) = 2μ_x(x)/σ_x(x)² · D(x), where D(x) = σ_x(x)²d(x); a non-degenerate stationary density exists if the integral condition ∫ 2μ_x(x)/σ_x(x)² dx = ∞ holds near the boundary [s:009].
7. **Boundary conditions at η = 0:** As η → 0, the model conjectures geometric Brownian motion behavior with ψ(η) = C_ψη + o(η), q(η) = q + C_q η^α + o(η^α), and θ(η) = C_θη^{−β} + o(η^{−β}), and solves for β, C_ψ, and α from equations (C5)–(C6) [s:014].
8. **Existence of stationary density:** The stationary density has a hump near η = 0 if 2(ρ − r)σ² < Λ²; otherwise the integral of d(η) is infinite and η_t ends up in an arbitrarily small neighborhood of 0 with probability close to 1 [s:016].

## 5. Concrete Walkthrough / Core Equation
We verify the key algebraic identity from equation (C6) in the paper, which determines the exponent β governing the behavior of the expert's continuation value θ(η) = C_θη^{−β} near η → 0 [d:toy_check]. Equation (C6) states: ρ − r = Λ − β(a − ι(q)/q + Λ) + (1 − β)Λ²/(2βσ²). We pick concrete parameter values and verify that the equation holds for the computed β [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

# Equation (C6) from the paper:
# rho - r = Lambda - beta*(a_iota_q + Lambda) + (1-beta)*Lambda**2 / (2*beta*sigma**2)
# We verify this identity holds exactly for a concrete set of parameters.

rho_minus_r = sp.Rational(4, 100)   # 0.04
Lambda      = sp.Rational(8, 100)   # 0.08
a_iota_q    = sp.Rational(2, 100)   # 0.02
sigma       = sp.Rational(15, 100)  # 0.15

beta = sp.symbols('beta', positive=True)

lhs = rho_minus_r
rhs = (Lambda
       - beta * (a_iota_q + Lambda)
       + (1 - beta) * Lambda**2 / (2 * beta * sigma**2))

# Solve equation (C6) for beta in (0, 1)
solutions = sp.solve(sp.Eq(lhs, rhs), beta)

# Filter for the solution in (0, 1)
valid = [s for s in solutions if s.is_real and 0 < s < 1]
assert len(valid) == 1, f"Expected exactly 1 solution in (0,1), got {valid}"

beta_val = valid[0]

# Verify by direct substitution
residual = lhs - rhs.subs(beta, beta_val)
assert sp.simplify(residual) == 0, f"Residual is {residual}, expected 0"

print(f"beta = {beta_val} = {float(beta_val):.6f}")
print("Equation (C6) verified exactly via sympy.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model's stationary density exists and has a hump near η = 0 if and only if 2(ρ − r)σ² < Λ², where Λ = (a − a)/q(0) + δ − δ; otherwise the integral of d(η) diverges and η_t ends up in an arbitrarily small neighborhood of 0 with probability close to 1, implying a near-degenerate long-run distribution [s:016]. Under logarithmic utility, the stationary density is nonsingular if 2σ²(Λ + r − ρ) + Λ² > 0 and has a hump at 0 if ρ > r + Λ, which differs from the risk-neutral case where β = 1 + O(σ²) [s:017]. The boundary condition at η = 0 requires q(0) = q̲, the price households are willing to pay for capital they must hold forever, and at η* the conditions θ(η*) = 1, q'(η*) = 0, and θ'(η*) = 0 hold as standard reflecting-boundary conditions [s:013]. The model breaks down when the singularity at η = 0 cannot be resolved—specifically, when the drift μ̂ near the boundary is not strong enough relative to volatility to prevent absorption, which occurs when the integral condition ∫ 2μ_x(x)/σ_x(x)² dx diverges [s:009]. The double moral-hazard extension with intermediaries introduces a second state variable η^I_t, and the two shares are generally imperfect substitutes, though they collapse to a single state variable if the two groups can contract on aggregate shocks among themselves [s:006].
