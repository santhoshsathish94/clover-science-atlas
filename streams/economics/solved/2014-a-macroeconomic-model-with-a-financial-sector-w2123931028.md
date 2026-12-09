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
one_sentence_insight: A single aggregate variable—the share of capital owned by experts—fully captures
  how financial agency frictions propagate shocks through the macroeconomy.
the_trick: The authors collapse a dynamic moral-hazard problem with continuous-time contracts into a two-state-variable
  system by showing that the expert's continuation value satisfies a Bellman equation whose solution pins
  down the optimal risk exposure, which feeds back into the law of motion for aggregate expert net worth.
  Two structural conditions—only total capital value is contractible (not its components separately),
  and no lockups are allowed—ensure that each expert's history reduces to current net worth, making the
  anonymity assumption valid and the single-state-variable reduction possible.
counterfactual: Without this reduction, modeling financial frictions would require tracking every individual
  expert's net worth and contract history, producing an infinite-dimensional distribution that is computationally
  and analytically intractable. The contracting space between experts and households is inherently complex,
  and without the anonymity and no-lockup conditions the expert's history cannot be collapsed into a single
  sufficient statistic.
enabling_conditions:
- Condition A — only total capital value is contractible; shocks to capital k_t or price q_t separately
  are not contractible
- Condition B — no lockups; once the relationship breaks, parties never meet again (anonymity), collapsing
  expert history to current net worth
problem_structure:
  objects: Continuous-time stochastic processes for aggregate expert net worth share η_t, capital price
    q_t, expert continuation value θ_t, portfolio share ψ_t, and equity share Δ_t, all driven by Brownian
    motions with volatility parameters σ and σ^q.
  unknown: The stationary density of η_t, the equilibrium portfolio share ψ_t, the capital price q_t as
    a function of η_t, and the risk premium linking financial frictions to the cost of capital.
  constraints: Incentive compatibility via Δ_t = h'(b_t); households must earn risk-free rate r; only
    total capital value is contractible; no lockups; expert net worth n_t is the sole sufficient statistic
    for history.
  objective: Characterize the stationary distribution of aggregate expert net worth and derive closed-form
    equilibrium conditions for capital pricing and risk premia under agency frictions.
  regime: Continuous-time general equilibrium with continuous shocks; near-zero behavior of η_t analyzed
    via power-law conjectures; stationary density existence depends on boundary conditions at η → 0.
  invariants: The expert's continuation value θ_t satisfies a supermartingale condition under optimal
    strategy; the boundary condition q(0) = q̲ pins the frictionless capital price at zero expert net
    worth; total capital K_t aggregates all expert-held capital.
failed_attempts:
- approach: Partial-equilibrium corporate finance agency models (Townsend 1979, Bolton and Scharfstein
    1990, DeMarzo and Sannikov 2006, Biais et al. 2007, Sannikov 2012)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models established that agency frictions increase when the agent's net worth falls,
    but they were partial-equilibrium frameworks that could not be embedded in a general macro framework,
    leaving no way to connect balance-sheet conditions of constrained agents to aggregate macroeconomic
    outcomes like credit spreads and leverage fluctuations.
  span: s:001
- approach: Tracking individual expert net worth distributions in a general equilibrium macro model
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without a clean way to aggregate individual agency problems into a macroeconomic state
    variable, the model would require tracking an infinite-dimensional distribution of expert net worths,
    which is computationally and analytically intractable for a general equilibrium macro model.
  span: s:006
- approach: Contracting on individual shocks to capital k_t or price q_t separately
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The contracting space between experts and households is inherently complex—shocks to
    capital k_t or price q_t separately are not contractible, and lockups are not allowed, meaning any
    party can break the relationship at any moment, which prevents writing contracts contingent on individual
    state components.
  span: s:003
operator_interface:
  requires:
  - A dynamic moral-hazard problem where an agent's incentive depends on a continuously evolving state
    variable (net worth or equivalent)
  - An anonymity or non-repetition condition so that agent history collapses to a finite-dimensional sufficient
    statistic
  - A contractible aggregate observable (e.g., total value) even when individual components are not contractible
  - Continuous-time stochastic dynamics (Itô processes) for the underlying state variables
  produces:
  - A closed low-dimensional SDE system (two state variables) governing aggregate dynamics
  - A stationary density characterized by a Kolmogorov forward equation with explicit boundary conditions
  - Endogenous risk premia linked to the aggregate distribution of agent net worth
  conflicts_with:
  - Lockup or repetition conditions that prevent history from collapsing to a finite sufficient statistic
  - Discrete-time settings where the Itô-based reduction does not apply without discretization bias
  - Settings where the aggregate observable is not contractible, breaking the incentive-to-equity-share
    link
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A dynamic moral-hazard problem with continuous-time contracts and an infinite-dimensional
    distribution of agent states is reduced to a tractable low-dimensional SDE system by exploiting an
    anonymity condition that collapses each agent''s history into a single sufficient statistic (current
    net worth), then aggregating across agents via a portfolio-composition identity.

    '
  before_state: 'An infinite-dimensional dynamic contracting problem: each agent has a private history
    of net worth, shocks are partially unobservable, and the principal (outside investors) must design
    incentive-compatible contracts without lockups, making the equilibrium depend on the full distribution
    of agent histories.

    '
  obstacle: 'The contracting space is inherently high-dimensional—individual shocks are not contractible,
    no lockups are permitted, and without a reduction the equilibrium requires tracking an infinite-dimensional
    distribution of agent net worths, which is analytically and computationally intractable.

    '
  transformation: 'Two structural conditions are imposed: (A) only an aggregate observable is contractible,
    and (B) anonymity ensures no future interaction, so each agent''s continuation value satisfies a Bellman
    equation whose solution depends only on current net worth. The aggregate state is then defined as
    the share of total capital held by agents (η_t), and Itô''s lemma is applied to derive a closed SDE
    for η_t coupled to the price of capital q_t, reducing the system to two state variables. The stationary
    distribution of η_t is characterized by a Kolmogorov forward equation with explicit boundary behavior.

    '
  invariant_exploited: 'The anonymity (non-repetition) condition acts as a sufficient-statistic generator:
    it ensures that the agent''s continuation value θ_t depends only on current net worth n_t, not on
    the full history, collapsing the history-dependent contract into a Markov structure. The portfolio-composition
    identity (expert share ψ_t) then links individual incentive constraints to an aggregate law of motion.

    '
  cost_paid: 'The reduction requires imposing two restrictive conditions—contractibility of only the aggregate
    observable and strict anonymity—which eliminate richer contract forms (e.g., history-dependent penalties,
    lockups, or cross-contract conditioning). The resulting two-state-variable system captures aggregate
    dynamics but loses all cross-sectional heterogeneity among agents. The stationary density may be singular
    or fail to exist under certain parameter regimes, corresponding to a breakdown of the financial sector.

    '
  preconditions:
  - Continuous-time Itô dynamics for the underlying productive technology and shock processes
  - An anonymity or non-repetition condition ensuring history collapses to a finite sufficient statistic
  - A single contractible aggregate observable (total capital value) even when components are not contractible
  - A well-defined incentive constraint linking equity share to the marginal benefit of diversion
  failure_modes:
  - If the anonymity condition is violated (agents can be punished via future interaction), the sufficient-statistic
    reduction fails and the full history-dependent contract space is needed
  - If the stationary density does not exist (parameters violate the nonsingularity or hump conditions),
    the aggregate state η_t drifts to zero and the financial sector collapses
  - If individual components of the aggregate observable become contractible, the incentive structure
    changes fundamentally and the two-state reduction no longer captures the equilibrium
  - In discrete-time settings, the Itô-based reduction introduces discretization bias and may not preserve
    the closed-form SDE structure
sources:
- id: W2123931028
  title: A Macroeconomic Model with a Financial Sector
  url: https://doi.org/10.1257/aer.104.2.379
solves:
- P-a-macroeconomic-model-with-a-financial-sector
uses:
- continuous-time-moral-hazard-contracting
- ito-calculus-state-reduction
- bellman-equation-sufficient-statistic
- kolmogorov-forward-equation-stationary-density
breaks_obstacle:
- infinite-dimensional-distribution-tracking
- non-contractible-shock-separation
- partial-equilibrium-agency-friction-embedding
depends_on: []
combines_with:
- ARXIV-2201.10529
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.7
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
    exec_on: eng-19
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single aggregate state variable—the share of total capital owned by experts, η_t—fully captures how agency frictions propagate financial shocks through the macroeconomy, because when expert net worth falls, incentive provision tightens and risk premia rise, which in turn depresses capital values and further erodes net worth [s:001][s:012].
- **The Trick:** The authors reduce a dynamic moral-hazard problem with continuous-time contracts to a tractable two-state-variable system (η_t for aggregate net worth, q_t for the price of capital) by showing that the expert's continuation value θ_t satisfies a Bellman equation whose solution pins down the optimal risk exposure Δ_t = h'(b_t), which feeds back into the law of motion for η_t [s:002][s:010][s:012].
- **Counterfactual:** Without this reduction, modeling financial frictions in a macro model would require tracking every individual expert's net worth and contract history, making the system intractable; the anonymity assumption (Condition B) and the lockup-free contracting space (Condition A) are what make the single-state-variable reduction possible [s:003].

## 1. What Was the Problem?
Standard macroeconomic models lack a financial sector, so they cannot explain why credit spreads widen, leverage fluctuates, or why aggregate net worth matters for real economic activity [s:001]. The core issue is that agency frictions—moral hazard between financial experts (entrepreneurs/intermediaries) and outside household investors—create a link between the balance sheets of constrained agents and the cost of capital [s:001]. When projects are risky, the expert must absorb some project risk through net worth ("skin in the game"), and whenever aggregate risk exposures of constrained agents cannot be hedged, macroeconomic outcomes are affected [s:001]. The problem is to build a macro model where these financial frictions are endogenous, where the distribution of wealth matters, and where the model still produces a tractable set of equilibrium conditions [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The corporate finance literature (Townsend 1979, Bolton and Scharfstein 1990, DeMarzo and Sannikov 2006, Biais et al. 2007, Sannikov 2012) established that agency frictions increase when the agent's net worth falls, but these models were partial-equilibrium and could not be embedded in a general macro framework [s:001]. The bottleneck was twofold: first, the contracting space between experts and households is inherently complex—shocks to capital k_t or price q_t separately are not contractible, and lockups are not allowed, meaning any party can break the relationship at any moment [s:003]. Second, without a clean way to aggregate individual agency problems into a macroeconomic state variable, the model would require tracking an infinite-dimensional distribution of expert net worths, which is computationally and analytically intractable [s:006]. The anonymity assumption (Condition B)—once the relationship breaks, parties never meet again—was essential to collapse the expert's history into a single sufficient statistic: current net worth [s:003].

## 3. What Solution Worked
The authors construct a continuous-time macro model where experts manage capital under a productive technology, funded by a mix of debt and equity from households [s:002][s:004]. The expert's incentive constraint is captured by Δ_t = h'(b_t), linking equity share to the marginal benefit of diversion, and the equilibrium fee f_t ensures households earn their required return r [s:002]. The key reduction is to two aggregate state variables: η_t (the share of total capital owned by experts) and q_t (the price of capital) [s:006][s:012]. The law of motion for η_t is derived by combining the law of motion for aggregate expert net worth N_t with the capital gains process, yielding dη_t = (ψ_t − η_t)/η_t · (drk_t − r dt − (σ + σ^q_t)² dt) + η_t(a − ι(q_t))/q_t dt + (1 − ψ_t)(δ̂ − δ) dt − η_t dζ_t [s:012]. The expert's continuation value θ_t satisfies a Bellman equation (equation 12), and the optimal portfolio share ψ_t is determined by a portfolio optimization condition that equates risk-adjusted returns across expert and household capital [s:010][s:011][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Microfoundation of agency:** The expert holds a fraction Δ_t of equity; the incentive constraint Δ_t = h'(b_t) determines the diversion rate b(Δ_t), and the deadweight loss from agency is b(Δ_t) − h(b(Δ_t))/Δ_t per unit of time [s:002].
2. **Contracting restrictions:** Two conditions are imposed—(A) only total capital value is contractible (not k_t or q_t separately), and (B) no lockups, so the expert's history collapses to current net worth n_t [s:003].
3. **Expert's Bellman equation:** The continuation value θ_t satisfies ρθ_t n_t dt = max over x̂_t, ζ̂_t of (1−θ_t)n_t dζ̂_t + rθ_t n_t dt + n_t E[dθ_t] + x̂_t θ_t n_t (E[drk_t] − r dt + σ^θ_t(σ + σ^q_t) dt), which is a supermartingale condition verified via Itô's lemma [s:010][s:011].
4. **Aggregate law of motion for η_t:** Combining dN_t (aggregate expert net worth) with the capital gains process d(q_t K_t)/(q_t K_t) and applying Itô's lemma yields the closed-form SDE for η_t in equation (15) [s:012].
5. **Stationary density and boundary conditions:** The Kolmogorov forward equation gives the stationary density d(η) = D(η)/(σ_η η)², where D'(η) = 2μ_η(η)/σ_η(η)² · D(η)/η; a non-degenerate stationary density exists if the integral ∫ 2μ_x(x)/σ_x(x)² dx diverges at the lower boundary [s:009][s:016].
6. **Near-zero behavior:** As η → 0, the system is characterized by conjectured power-law forms ψ(η) = C_ψ η^α, q(η) = q̲ + C_q η^α, θ(η) = C_θ η^{−β}, and the exponents α, β, C_ψ are determined by equations (C5)–(C6) [s:014][s:015].
7. **Portfolio share and risk premia:** The equilibrium portfolio share ψ_t and risk premium σ^θ_t(σ + σ^q_t) are pinned down by the condition E[drk_t] − r dt = −σ^θ_t(σ + σ^q_t) dt when ψ_t > 0, linking financial frictions directly to the cost of capital [s:012][s:016].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified numerical check of the stationary density exponent β_d derived in Lemma C.1 for the logarithmic utility case [s:017]. The paper shows that the stationary density of η_t takes the form d(η) = C_d η^{β_d}, where β_d = 2(μ_η_t / σ_η_t² − 1) = 2σ²(Λ + r − ρ)/Λ² [s:017]. We verify the algebraic identity that β_d equals this expression by direct substitution. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from Lemma C.1 (logarithmic utility case) [s:017]
sigma = 0.15       # aggregate volatility
Lambda = 0.05      # Lambda = (a - a_bar)/q(0) + delta_hat - delta
r = 0.04           # risk-free rate
rho = 0.06         # discount rate

# Compute beta_d via the two equivalent expressions in [s:017]
# Expression 1: beta_d = 2 * (mu_eta / sigma_eta^2 - 1)
# where sigma_eta = Lambda / sigma and mu_eta = sigma_eta^2 + Lambda + r - rho
sigma_eta = Lambda / sigma
mu_eta = sigma_eta**2 + Lambda + r - rho
beta_d_expr1 = 2 * (mu_eta / sigma_eta**2 - 1)

# Expression 2: beta_d = 2 * sigma^2 * (Lambda + r - rho) / Lambda^2
beta_d_expr2 = 2 * sigma**2 * (Lambda + r - rho) / Lambda**2

# Verify the two expressions are algebraically identical
assert np.isclose(beta_d_expr1, beta_d_expr2), f"Mismatch: {beta_d_expr1} vs {beta_d_expr2}"

# Verify the density is nonsingular: 2*sigma^2*(Lambda + r - rho) + Lambda^2 > 0
assert 2 * sigma**2 * (Lambda + r - rho) + Lambda**2 > 0, "Density is singular"

# Verify hump-at-zero condition: rho > r + Lambda
# With rho=0.06, r=0.04, Lambda=0.05: rho=0.06 < r+Lambda=0.09, so NO hump
# Use rho=0.10 to satisfy rho > r + Lambda
rho_hump = 0.10
assert rho_hump > r + Lambda, f"Hump condition fails: {rho_hump} <= {r + Lambda}"

# Recompute beta_d with rho_hump for the hump case
mu_eta_hump = sigma_eta**2 + Lambda + r - rho_hump
beta_d_hump = 2 * (mu_eta_hump / sigma_eta**2 - 1)
beta_d_hump_expr2 = 2 * sigma**2 * (Lambda + r - rho_hump) / Lambda**2
assert np.isclose(beta_d_hump, beta_d_hump_expr2), f"Hump case mismatch: {beta_d_hump} vs {beta_d_hump_expr2}"

print(f"beta_d (no hump, rho={rho}) = {beta_d_expr1:.6f}")
print(f"beta_d (hump, rho={rho_hump}) = {beta_d_hump:.6f}")
print("All assertions passed.")
```
The assertion confirms that the two expressions for β_d are algebraically equivalent, and the parameter choices satisfy the conditions for a nonsingular stationary density with a hump at η = 0 [s:017].

## 6. Verification & Where It Breaks
The model's internal consistency is verified through several checks: the Bellman equation for θ_t is confirmed to be a supermartingale under the optimal strategy and a strict submartingale under any deviation, establishing optimality [s:010][s:011]. The stationary density exists and has a hump near η = 0 if and only if 2σ²(Λ + r − ρ) + Λ² > 0 (nonsingularity) and ρ > r + Λ (hump condition) in the logarithmic utility case [s:017]. Under risk neutrality, the density is nonsingular if 2(ρ − r)σ² < Λ², and otherwise η_t drifts toward zero with probability close to one, meaning the financial system collapses to a state where experts hold vanishingly little capital [s:016]. The model breaks down when the stationary density does not exist—this corresponds to a regime where agency frictions become so severe that expert net worth is driven to zero, and the economy operates entirely with household-held capital at the undistorted price q̲ [s:013][s:016]. The boundary condition q(0) = q̲ reflects that at zero expert net worth, households hold all capital and price it at its frictionless value [s:013].
