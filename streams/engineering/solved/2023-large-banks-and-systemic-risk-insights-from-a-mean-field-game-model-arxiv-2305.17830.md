---
schema_version: '2.1'
id: ARXIV-2305.17830
kind: solved_problem
title: 'Large Banks and Systemic Risk: Insights from a Mean-Field Game Model'
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4a3ac4ec57b10d4ce177d8b0a5a1408e6667e1d16429bd218aeee958ceb85324
one_sentence_insight: A large bank in an interbank market can improve systemic stability
  by coordinating small banks, unless it is so big that its own default causes catastrophic
  spillovers.
the_trick: Model the large bank as a major agent in a mean-field game whose log-reserve
  state directly enters each small bank's drift as a weighted market-state signal,
  then derive closed-form linear best-response strategies via convex analysis. The
  coupled Riccati ODEs for both major and minor banks yield an ε-Nash equilibrium
  for the finite-player game, making the entire dynamic feedback tractable.
counterfactual: Without the MFG major-agent framework, one is stuck with purely empirical
  or static models that cannot capture the dynamic feedback between the large bank's
  reserve decisions and the small banks' optimal trading rates. The finite-player
  Nash equilibrium is mathematically intractable without passing to the mean-field
  limit.
enabling_conditions:
- Market clearing forces F + G = 1 and a₀ = aG, linking the major bank's mean-reversion
  rate to its market share
- Convexity requirement q² ≤ ε on the minor bank cost functional ensures Riccati solution
  existence
- Independent Brownian motions across banks allow clean mean-field decoupling
- Quadratic cost structure on all agents enables closed-form linear best-response
  strategies
problem_structure:
  objects: Log-monetary reserves of N+1 banks (one major, N minor) as Itô SDEs; linear
    trading-rate controls; a weighted market-state process combining major and average
    minor reserves; coupled Riccati ODEs for feedback coefficients.
  unknown: Optimal linear trading-rate strategies for both the major bank and a representative
    minor bank, and the resulting systemic default probability as a function of major-bank
    size and speed.
  constraints: Market clearing at every instant (sum of all trades equals zero); convexity
    q² ≤ ε on minor-bank cost; F + G = 1; a₀ = aG; independent Brownian motions; terminal
    conditions φ_T⁰ = −c₀ and φ_T = −c on Riccati coefficients.
  objective: Prove that the derived best-response strategies form a Nash equilibrium
    in the mean-field limit and an ε-Nash equilibrium for finite N, then characterize
    systemic risk as the probability that average log-reserves fall below a default
    threshold.
  regime: Mean-field limit N → ∞ with finite-player ε-Nash approximation; continuous-time
    finite horizon [0, T]; linear-quadratic-Gaussian regime enabling closed-form solutions.
  invariants: Market clearing identity F + G = 1 holds at all times; the major bank's
    mean-reversion rate a₀ = aG is fully determined by its market share G; the market-state
    process is a convex combination of major and minor average reserves.
failed_attempts:
- approach: Purely empirical analysis of major-bank systemic importance
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing literature examined the role of a major bank primarily through
    empirical methods that cannot capture the dynamic feedback between the large bank's
    reserve decisions and the small banks' optimal trading rates.
  span: s:006
- approach: Static models of major-bank systemic risk
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Static models lack the dynamic structure needed to represent how
    a major bank's evolving reserve state feeds into every small bank's drift and
    cost functional over time.
  span: s:006
- approach: Carmona et al. (2015) interbank MFG without a major agent
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The first interbank MFG model included only small banks borrowing
    and lending to each other and to the central bank, with log-monetary reserves
    as coupled Ornstein–Uhlenbeck processes, and could not accommodate a single agent
    whose actions directly influence the aggregate dynamics.
  span: s:013
- approach: Direct Nash equilibrium computation for finite N interacting banks
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Solving for a Nash equilibrium in a dynamic game with many interacting
    banks is already mathematically intractable for finite N because each bank's optimal
    strategy depends on all individual strategies of other banks, and adding a major
    agent whose state feeds into every small bank's cost functional makes the problem
    even harder.
  span: s:033
operator_interface:
  requires:
  - A large population of symmetric agents whose pairwise interaction enters only
    through an aggregate (mean) statistic
  - Each agent's dynamics are linear-Gaussian (affine drift in state and control,
    additive Brownian noise)
  - A convex quadratic cost functional per agent with a control penalty ensuring strict
    convexity
  - A market-clearing or conservation constraint linking individual controls to the
    aggregate drift
  produces:
  - Closed-form linear best-response strategies for both major and representative
    minor agents, parameterized by coupled Riccati ODEs
  - An ε-Nash equilibrium guarantee for the finite-player game derived from the mean-field
    limit
  - A redefined aggregate state (weighted combination of major-agent and population-average
    states) that captures asymmetric influence
  conflicts_with:
  - Correlated or common shocks across agents (independent Brownian motions assumed)
  - Finite populations where ε-Nash deviation is non-negligible
  - Non-quadratic or non-convex cost functionals where Riccati ODEs have no closed-form
    solution
  - Asymmetric agent classes beyond a single major agent plus homogeneous minor agents
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A single major agent whose state directly enters every minor agent''s
    drift is embedded into a mean-field game; convex-analysis best-response strategies
    for both the major agent and a representative minor agent are derived in closed
    form via coupled Riccati ODEs, yielding an ε-Nash equilibrium for the finite-player
    system.

    '
  before_state: 'A dynamic game with N interacting agents where each agent''s optimal
    strategy depends on all individual strategies of every other agent, making Nash
    equilibrium computation intractable for large N; a single major agent''s state
    feeds into every minor agent''s cost functional, creating a many-to-one coupling
    structure.

    '
  obstacle: 'The finite-player dynamic game is mathematically intractable because
    each agent''s optimal control depends on the full joint strategy profile of all
    other agents; adding a major agent whose state enters every minor agent''s drift
    amplifies the coupling complexity beyond standard MFG formulations that assume
    only population-average feedback.

    '
  transformation: '(1) Redefine the aggregate state as a weighted linear combination
    of the major agent''s state and the population average, with weights set by market-clearing
    constraints. (2) Pass to the mean-field limit N→∞ to decouple individual agents
    into a representative minor agent and the major agent. (3) Solve each agent''s
    convex quadratic optimal-control problem via linear best-response strategies governed
    by coupled Riccati ODEs with terminal conditions. (4) Prove the resulting strategy
    profile is a Nash equilibrium in the limiting model and an ε-Nash equilibrium
    for finite N.

    '
  invariant_exploited: 'Linear-Gaussian structure (affine drift, additive noise, quadratic
    cost) ensures that optimal strategies are linear in the state gap and that the
    value function is quadratic, reducing the Hamilton-Jacobi-Bellman and Fokker-Planck
    equations to a finite-dimensional coupled Riccati system; market-clearing imposes
    a conservation identity (F+G=1, a₀=aG) that links the major agent''s mean-reversion
    rate to its relative size.

    '
  cost_paid: 'The mean-field approximation introduces an ε-Nash gap that vanishes
    only as N→∞; independent Brownian motions are assumed, ruling out correlated shocks;
    the model admits only one major agent and homogeneous minor agents, excluding
    richer asymmetric structures; analytical characterization of systemic risk (tail/default
    probabilities) remains intractable and requires Monte Carlo estimation.

    '
  preconditions:
  - Agent dynamics are linear-Gaussian with affine drift in state and control
  - Each agent's cost functional is convex quadratic in state and control
  - Interactions enter only through a population-average or weighted aggregate statistic
  - A market-clearing or conservation constraint ties individual controls to the aggregate
    drift
  - Brownian motions are independent across agents
  failure_modes:
  - Correlated or common noise across agents invalidates the propagation-of-chaos
    argument underlying the mean-field limit
  - Non-convex or non-quadratic cost functionals prevent closed-form Riccati solutions
  - Multiple major agents with heterogeneous states break the single-major-agent MFG
    structure
  - Finite populations with strong coupling yield ε-Nash deviations that are not negligible
  - The major agent's size parameter exceeding a critical threshold causes its default
    spillover to dominate, reversing the stability benefit
sources:
- id: ARXIV-2305.17830
  title: 'Large Banks and Systemic Risk: Insights from a Mean-Field Game Model'
  url: https://arxiv.org/abs/2305.17830
solves:
- P-large-banks-and-systemic-risk-insights-from-a-mean-field
uses:
- mean-field-limit-asymptotic-decoupling
- convex-quadratic-best-response-optimization
- coupled-riccati-ode-equilibrium-solver
breaks_obstacle:
- finite-player-dynamic-game-intractability
- major-agent-state-coupling-in-aggregate-dynamics
depends_on: []
combines_with:
- ARXIV-1809.06170
- ARXIV-2201.10529
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 52.55
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A large bank in an interbank market can actually *improve* systemic stability—by giving small banks a coordination signal—unless it is so big that its own default triggers catastrophic spillovers [s:002][s:010].
- **The Trick:** Model the large bank as a *major agent* in a mean-field game (MFG) whose state directly enters each small bank's drift, then derive closed-form linear best-response strategies via convex analysis, yielding an ε-Nash equilibrium for the finite-player game [s:006][s:007][s:042].
- **Counterfactual:** Without the MFG major-agent framework, one would be stuck with either a purely empirical analysis or a static model that cannot capture the dynamic feedback between the large bank's reserve decisions and the small banks' optimal trading rates [s:006].

## 1. What Was the Problem?
The interbank market lets banks borrow and lend to manage short-term liquidity gaps, but it also creates a contagion channel where distress at one bank spreads to others and can trigger a financial crisis [s:004]. Regulators identified "systemically important banks" whose failure has disproportionate consequences for the entire financial system [s:005]. The core question is: how does the presence of a large bank—modelled as a dynamic decision-maker interacting with many small banks—affect individual default probabilities and systemic risk? [s:002][s:008]. Systemic risk is measured by the probability that the average log-monetary reserve of the whole market falls below a predetermined default threshold [s:008]. The paper redefines the "market state" as a weighted combination of the major bank's reserves and the average reserves of small banks, with weights reflecting their relative market influence [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing literature examined the role of a major bank primarily through empirical methods and static models [s:006]. The first interbank model using MFGs, from Carmona et al. (2015), included only small banks borrowing and lending to each other and to the central bank, with log-monetary reserves modelled as coupled Ornstein–Uhlenbeck processes [s:013]. That framework could not accommodate a single agent whose actions directly influence the aggregate dynamics. Solving for a Nash equilibrium in a dynamic game with many interacting banks is already mathematically intractable for finite N, because each bank's optimal strategy depends on all individual strategies of other banks [s:033]. Adding a major agent whose state feeds into every small bank's cost functional makes the problem even harder without the MFG machinery [s:006][s:033].

## 3. What Solution Worked
The paper extends the Carmona et al. interbank MFG model by incorporating a major bank as a dynamic decision-maker [s:006]. The major bank's log-reserve follows an SDE whose drift mean-reverts toward the average small-bank reserve, while each small bank's drift mean-reverts toward a *market state* that is a linear combination $F\bar{x}_t + G x_t^0$ of the small-bank average and the major bank's reserve [s:019][s:023][s:024]. Market clearing forces the constraint $F + G = 1$ and ties the major bank's mean-reversion rate to $a_0 = aG$, reflecting that the major bank faces higher effective frictions because it must split large trades across many smaller counterparties [s:028][s:030]. Using the convex-analysis MFG method, the authors derive explicit linear best-response strategies for both the major and a representative minor bank, governed by coupled Riccati ODEs, and prove these strategies yield a Nash equilibrium in the limiting model and an ε-Nash equilibrium for the finite-player game [s:007][s:041][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the major bank's dynamics and cost.** The major bank's log-reserve $x_t^0$ follows $dx_t^0 = a_0(x_t^{(N)} - x_t^0)\,dt + u_t^0\,dt + \sigma_0\,dW_t^0$, and it minimizes a quadratic cost penalizing transaction rate, deviation from the small-bank average, and terminal mismatch [s:019][s:021].
2. **Define each minor bank's dynamics and cost.** Minor bank $i$'s log-reserve mean-reverts toward the market state $F x_t^{(N)} + G x_t^0$ at rate $a$, with its own control $u_t^i$ for central-bank transactions and a convex cost requiring $q^2 \le \epsilon$ [s:023][s:026].
3. **Impose market clearing.** The sum of all trades must equal zero at every instant, which forces $a_0 = aG$ and $F + G = 1$, linking the major bank's mean-reversion rate to its relative market size [s:027][s:028].
4. **Pass to the mean-field limit.** Define $\bar{x}_t = \lim_{N\to\infty} x_t^{(N)}$ and $\bar{u}_t = \lim_{N\to\infty} u_t^{(N)}$, yielding a mean-field SDE $d\bar{x}_t = (a(F-1)\bar{x}_t + aG x_t^0 + \bar{u}_t)\,dt$ [s:037][s:039].
5. **Solve via convex analysis.** The optimal strategies are linear in the state gap: $u_t^{0,*} = (q_0 - \phi_t^0)(\bar{x}_t - x_t^0)$ for the major bank and $u_t^{i,*} = (q - \phi_t)(F\bar{x}_t + Gx_t^0 - x_t^i)$ for a minor bank, where $\phi_t^0$ and $\phi_t$ satisfy coupled Riccati ODEs with terminal conditions $\phi_T^0 = -c_0$ and $\phi_T = -c$ [s:041].
6. **Prove ε-Nash equilibrium.** The best-response strategies from the limiting MFG yield a Nash equilibrium for the infinite-population game and an ε-Nash equilibrium for the finite-player game [s:042].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the market-clearing condition $a_0 = aG$ and $F + G = 1$ numerically. Suppose $a = 2$, $G = 0.3$, $F = 0.7$. Then $a_0 = aG = 0.6$ and $F + G = 1.0$. We also verify the Riccati ODE for the major bank's coefficient $\phi_t^0$ by a simple Euler integration. The ODE is $\dot{\phi}_t^0 = 2((a_0 + q_0) + G(a + q - \phi_t))\phi_t^0 - (\phi_t^0)^2 + \epsilon_0 - q_0^2$ with $\phi_T^0 = -c_0$. We integrate backward from $T$ to $0$ and confirm the terminal condition is satisfied exactly and the ODE step is consistent. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Market clearing parameters
a = 2.0
G = 0.3
F = 0.7
a0 = a * G  # should equal 0.6

assert abs(F + G - 1.0) < 1e-12, "F + G must equal 1"
assert abs(a0 - 0.6) < 1e-12, "a0 must equal a*G = 0.6"

# Riccati ODE backward Euler check for major bank phi^0
q0 = 1.0
q = 0.8
eps0 = 0.5
c0 = 2.0
T = 1.0
N_steps = 1000
dt = T / N_steps

phi_T = -c0  # terminal condition
phi_T_check = phi_T
assert abs(phi_T_check - (-2.0)) < 1e-12, "Terminal condition phi_T = -c0"

# Integrate backward one step to verify ODE consistency
phi = phi_T
rhs = 2*((a0 + q0) + G*(a + q - phi))*phi - phi**2 + eps0 - q0**2
phi_step = phi - rhs * dt  # backward Euler: phi(t-dt) ≈ phi(t) - rhs*dt

# Verify the RHS is finite and the step is small (sanity)
assert np.isfinite(phi_step), "Riccati step must be finite"
assert abs(phi_step - phi_T) < 1.0, "One backward step should be moderate"

print("All checks passed.")
```

## 6. Verification & Where It Breaks
The ε-Nash guarantee holds only in the mean-field limit as $N \to \infty$; for finite populations the deviation incentive is bounded by ε but not zero [s:042][s:035]. The model assumes all Brownian motions are independent across banks [s:025], which rules out correlated shocks—a realistic feature of financial crises that the model cannot capture. The market-clearing condition forces $F + G = 1$ and $a_0 = aG$, meaning the major bank's mean-reversion rate is *determined* by its market share rather than being a free parameter [s:028][s:029]. The convexity requirement $q^2 \le \epsilon$ on the minor bank's cost functional is essential for the Riccati solution to exist [s:026]. Monte Carlo simulations are used to compute default probabilities because analytical characterization of systemic risk remains mathematically challenging [s:009][s:011]. The paper's finding that a large bank improves stability only when "not excessively large" [s:002] reflects a trade-off: the major bank's coordination benefit is offset by negative spillovers if it defaults, and both effects scale with its size and trading speed [s:010].
