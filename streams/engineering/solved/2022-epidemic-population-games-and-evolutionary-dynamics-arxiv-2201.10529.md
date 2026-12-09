---
schema_version: '2.1'
id: ARXIV-2201.10529
kind: solved_problem
title: Epidemic Population Games And Evolutionary Dynamics
year: 2022
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d8c705f8d93a58f595a9fd7e3825c63eaa1041ceb0ee662df5862c1dba73a009
one_sentence_insight: A Lyapunov-coupled dynamic payoff mechanism steers strategically
  interacting agents to the endemic equilibrium with the lowest feasible transmission
  rate under a cost budget.
the_trick: The mechanism introduces an auxiliary variable q whose dynamics G are tightly
  coupled to the SIRS epidemic state through four error terms—linear deviation, logarithmic
  barrier, transmission-rate error, and recovered-state correction—so that a single
  composite Lyapunov function over (I, R, x, q) certifies both global convergence
  to the target equilibrium and provides explicit anytime upper bounds on the infectious
  fraction I(t). The reward r = qβ + r* feeds the coupled dynamics back into the evolutionary
  game, shifting agent behavior in real time.
counterfactual: Without the Lyapunov-coupled design, a naïve potential-game reward
  decoupled from the epidemic state would still converge to the optimal transmission
  rate asymptotically but would provide no useful anytime upper bound on I(t), leaving
  the planner blind to transient infection levels during the convergence process.
enabling_conditions:
- The evolutionary protocol must be Nash-stationary, meaning the protocol variation
  vanishes if and only if the population state is a best response to the payoff.
- The protocol must satisfy δ-passivity with the homogeneity condition P(x, αp) ≥
  P(x, p) for α ≥ 1, which handles the lack of an a-priori bound on the payoff magnitude
  since q grows without bound.
- Assumption 1 (diminishing cost-effectiveness ratio) must hold to guarantee uniqueness
  of the LP solution x* when n ≥ 3 strategies are available.
- The model requires exact knowledge of transmission-rate vectors β, cost vectors
  c, and epidemic parameters σ, γ, ω.
problem_structure:
  objects: A population of bounded-rationality agents choosing among n strategies,
    each with an inherent cost c_ℓ and a disease-transmission-rate effect β_ℓ. The
    population state x lives on the probability simplex. A continuous-time SIRS epidemic
    model tracks infectious fraction I and recovered fraction R, driven by the aggregate
    transmission rate B = β'x. An auxiliary variable q evolves through coupled dynamics
    G.
  unknown: The dynamic payoff mechanism—dynamics G(I, R, x, q) and reward map H(I,
    R, x, q)—that steers the coupled epidemic-game system to the endemic equilibrium
    (I*, R*) corresponding to the minimum feasible transmission rate β* subject to
    a long-term average cost constraint.
  constraints: Long-term average cost constraint limsup x'r ≤ c*. Well-mixed population
    with no network structure. Fixed population size N(t) = e^{gt}N(0) with constant
    birth-death differential g. Deterministic large-population limit for evolutionary
    dynamics. Strategies ordered so costs decrease and transmission rates increase
    along the risk spectrum.
  objective: Prove global convergence of (I, R, B) to (I*, R*, β*) while satisfying
    the cost budget, and extract explicit anytime upper bounds on I(t) from the Lyapunov
    function.
  regime: Deterministic large-population mean-field limit with continuous-time SIRS
    dynamics coupled to evolutionary game theory. The regime is endemic (not epidemic-suppression),
    operating at a fixed positive transmission rate rather than driving R₀ below one.
  invariants: The population state x remains on the probability simplex (sum to one,
    non-negative). The epidemic state satisfies I + R + S = 1 at all times. The target
    transmission rate β* is the optimal value of a linear program over the simplex
    with a cost-budget constraint. The Lyapunov function is non-increasing along trajectories
    of the closed-loop system.
failed_attempts:
- approach: Prior epidemic control via suppression (vaccination, antidotes, curing
    rates)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work focused on suppressing spread entirely—driving R₀ below
    one—rather than minimizing the endemic transmission rate under a cost constraint,
    so the regime and objective were fundamentally different from the problem addressed
    here.
  span: s:025
- approach: Optimal timing of non-pharmaceutical interventions (lockdowns, quarantine)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These studies did not account for strategic interactions among many
    bounded-rationality agents who revise their choices over time, making them unable
    to capture the coupled game-epidemic dynamics that the payoff mechanism must control.
  span: s:022
- approach: Naïve potential-game reward r = c̃ + μ(x̌ − x) decoupled from epidemic
    state
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This reward would guarantee asymptotic convergence to β* for large
    classes of protocols but would impart no useful anytime bounds on I(t), because
    the reward is not coupled to the epidemic state and therefore cannot enter a Lyapunov
    function that bounds transient infection levels.
  span: s:016
operator_interface:
  requires:
  - A population of bounded-rationality agents whose strategy distribution evolves
    under a Nash-stationary protocol with δ-passivity and homogeneity
  - A known convex cost-effectiveness frontier (diminishing cost-effectiveness ratio)
    enabling a unique LP-optimal target
  - Exact or well-estimated system parameters for the underlying dynamical model
  - A well-mixed (mean-field) interaction topology with a deterministic large-population
    limit
  produces:
  - Asymptotic convergence of the coupled system to the LP-optimal equilibrium
  - Explicit anytime upper bounds on the transient state deviation (not just asymptotic
    guarantees)
  - A certified cost-constraint satisfaction in the long-term average sense
  conflicts_with:
  - Network-structured or heterogeneous interaction topologies that violate the mean-field
    assumption
  - Unknown or time-varying system parameters that invalidate the reference-state
    construction
  - Protocols that are not δ-passive or lack the homogeneity condition on the supply
    rate
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A dynamic payoff mechanism, coupled to an external dynamical system
    through a composite Lyapunov function and an auxiliary integral variable, steers
    a population of strategic agents to the constrained optimum of a linear program
    while certifying both asymptotic convergence and transient deviation bounds.

    '
  before_state: 'A population of bounded-rationality agents freely selecting among
    strategies that influence a coupled dynamical system, with no mechanism to steer
    aggregate behavior toward a constrained optimum or to bound transient deviations.

    '
  obstacle: 'A naïve static or decoupled payoff (e.g., a simple potential-game reward)
    guarantees asymptotic convergence to the correct equilibrium but provides no useful
    anytime bound on the transient state, because the payoff is not tightly coupled
    to the dynamical system''s state trajectory.

    '
  transformation: 'Introduce an auxiliary integral variable q driven by dynamics G
    that penalize deviation from a reference state computed from the current population
    distribution, set the reward as r = qβ + r* where r* encodes the LP-optimal support,
    and construct a composite Lyapunov function over the full (dynamical-state, population-state,
    auxiliary-variable) space whose level sets yield both convergence and transient
    bounds.

    '
  invariant_exploited: 'The δ-passivity inequality with homogeneity of the supply
    rate provides a storage function that, when combined with the epidemic-system
    error terms, forms a single Lyapunov function certifying global convergence; the
    diminishing cost-effectiveness ratio ensures the LP optimum activates at most
    two strategies, making the target well-defined and the reward decomposition tractable.

    '
  cost_paid: 'Requires exact knowledge of all system parameters (transmission rates,
    costs, dynamical model constants); requires the protocol to satisfy δ-passivity
    with homogeneity (excluding arbitrary learning rules); requires a well-mixed mean-field
    topology; the auxiliary variable q grows without bound in general, making the
    homogeneity condition essential for stability.

    '
  preconditions:
  - Agents follow a Nash-stationary protocol with δ-passivity and supply-rate homogeneity
  - The cost-effectiveness ratio is diminishing (Assumption 1), ensuring a unique
    LP-optimal target
  - The interaction topology admits a deterministic large-population mean-field limit
  - System parameters are known or accurately estimated
  failure_modes:
  - Non-mean-field (network) interaction topology invalidates the deterministic evolutionary
    dynamics
  - Unknown or drifting parameters cause the reference-state construction to mismatch
    the true equilibrium
  - A learning protocol that is not δ-passive or lacks supply-rate homogeneity breaks
    the Lyapunov certificate
  - For n ≥ 3 strategies without the diminishing cost-effectiveness ratio, the LP
    optimum may be non-unique, undermining the target definition
sources:
- id: ARXIV-2201.10529
  title: Epidemic Population Games And Evolutionary Dynamics
  url: https://arxiv.org/abs/2201.10529
solves:
- P-epidemic-population-games-and-evolutionary-dynamics
uses:
- lyapunov_coupled_feedback_synthesis
- constrained_linear_programming_target
- passivity_based_stability_certification
- evolutionary_game_dynamics
breaks_obstacle:
- uncoupled_payoff_lacks_transient_bound
- strategic_agent_interaction_blocks_direct_optimization
depends_on: []
combines_with:
- ARXIV-2605.31072
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.45
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-10
    box: BoxC
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A dynamic payoff mechanism, coupled to the SIRS epidemic state through a carefully constructed Lyapunov function, provably steers a population of strategically interacting agents to the endemic equilibrium with the smallest infectious fraction subject to a cost budget [s:001].
- **The Trick:** The mechanism defines a reference endemic state $(\hat{I}, \hat{R})$ from the current population state $x$ via $\mathcal{B} = x'\beta$, then drives an auxiliary variable $q$ through dynamics $G(I,R,x,q)$ that penalize deviation from the target transmission rate $\beta^*$, while the reward $r = q\beta + r^*$ feeds back into the evolutionary dynamics to shift agent behavior [s:031].
- **Counterfactual:** Without the Lyapunov-coupled design, a naïve potential-game reward $r = \tilde{c} + \mu(\check{x} - x)$ would still converge to $\beta^*$ asymptotically but would provide no useful anytime upper bound on $I(t)$, leaving the planner blind to transient infection levels [s:016].

## 1. What Was the Problem?

A population of bounded-rationality agents repeatedly chooses among $n$ strategies that affect the disease transmission rate $\mathcal{B}$, which in turn drives a continuous-time SIRS epidemic model [s:003][s:004]. Each strategy $\ell$ has an inherent cost $c_\ell$ and a transmission-rate effect $\beta_\ell$, with costs decreasing and transmission rates increasing as one moves to riskier strategies [s:012]. A social planner wants to design a dynamic payoff mechanism—dynamics $\dot{q} = G(I,R,x,q)$ and reward map $r = H(I,R,x,q)$—that steers the epidemic to the endemic equilibrium $(I^*, R^*)$ corresponding to the smallest feasible transmission rate $\beta^*$, subject to a long-term average cost constraint $\limsup_{t\to\infty} x'r \leq c^*$ [s:015]. The target $\beta^*$ is the solution of a linear program: minimize $\beta'x$ over the simplex subject to $\tilde{c}'x \leq c^*$ [s:014]. Crucially, the planner also needs anytime bounds on $I(t)$, not just asymptotic guarantees [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on epidemic control focused on suppressing spread entirely—through vaccination, antidotes, or curing rates—rather than minimizing the endemic transmission rate under a cost constraint [s:025]. Studies on optimal timing of non-pharmaceutical interventions (lockdowns, quarantine) did not account for strategic interactions among many bounded-rationality agents who revise their choices over time [s:022][s:025]. A naïve approach using a simple potential-game reward $r = \tilde{c} + \mu(\check{x} - x)$, decoupled from the epidemic state, would guarantee asymptotic convergence to $\beta^*$ for large classes of protocols but would impart no useful anytime bounds on $I(t)$ [s:016]. The real bottleneck is that the payoff mechanism must be tightly coupled to the epidemic dynamics so that a single Lyapunov function certifies both convergence to the correct equilibrium and provides transient infection bounds [s:015].

## 3. What Solution Worked

The authors propose specific dynamics $G$ and reward map $H$ defined in equation set (eq:GHchoice) [s:031]. The auxiliary variable $q$ evolves as $\dot{q} = G(I,R,x,q) = (\hat{I} - I) + \eta(\ln I - \ln \hat{I}) + \upsilon^2(\beta^* - \mathcal{B}) + \frac{\mathcal{B}}{\gamma}(R - \hat{R})(1 - \eta - R)$, where $(\hat{I}, \hat{R})$ are reference endemic values computed from the current $\mathcal{B} = x'\beta$ [s:030][s:031]. The reward is $r = q\beta + r^*$, where $r^*$ is a stationary reward vector that penalizes strategies outside the optimal support by subtracting a design parameter $\rho^*$ [s:031]. The design parameters are $\upsilon > 0$, $\rho^* > 0$, and the cost budget $c^* \in (0, \tilde{c}_1)$ [s:032]. The main result (Theorem 1) guarantees that this coupled system drives $(I, R, \mathcal{B}) \to (I^*, R^*, \beta^*)$ while satisfying the cost constraint, for any Nash-stationary protocol satisfying a $\delta$-passivity condition with homogeneity [s:036][s:039][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the target.** Given cost budget $c^*$, solve the linear program to find $x^*$ and $\beta^* = \beta'x^*$, the minimum feasible transmission rate [s:014][s:029]. Under Assumption 1 (diminishing cost-effectiveness ratio), $x^*$ is unique and activates at most two strategies [s:028][s:029].

2. **Construct reference epidemic state.** From the current population state $x$, compute $\mathcal{B} = \beta'x$ and the corresponding reference endemic values $\hat{I} = \eta(1 - \sigma/\mathcal{B})$, $\hat{R} = (1-\eta)(1 - \sigma/\mathcal{B})$ [s:030].

3. **Define the coupling dynamics $G$.** The dynamics $\dot{q} = G(I,R,x,q)$ combine four terms: a linear deviation $(\hat{I} - I)$, a logarithmic barrier $\eta(\ln I - \ln \hat{I})$, a transmission-rate error $\upsilon^2(\beta^* - \mathcal{B})$, and a recovered-state correction $\frac{\mathcal{B}}{\gamma}(R - \hat{R})(1 - \eta - R)$ [s:031].

4. **Define the reward map $H$.** Set $r = q\beta + r^*$, where $r^*_i = \tilde{c}_i - \rho^*$ for strategies outside the optimal support and $r^*_i = \tilde{c}_i$ otherwise [s:031]. The payoff is $p = r - c$ [s:005].

5. **Verify $\delta$-passivity.** For IPC protocols with non-decreasing $\phi_j$, explicit storage and supply functions $\mathcal{S}$ and $\mathcal{P}$ satisfy the $\delta$-passivity inequality plus the homogeneity condition $\mathcal{P}(x, \alpha p) \geq \mathcal{P}(x, p)$ for $\alpha \geq 1$ [s:039][s:040][s:042].

6. **Construct the Lyapunov function.** A composite Lyapunov function over the full state $(I, R, x, q)$ is built from the epidemic error terms and the $\delta$-passivity storage function $\mathcal{S}(x, p)$, certifying global convergence [s:015][s:031].

7. **Extract anytime bounds.** The Lyapunov function yields explicit anytime upper bounds on $I(t)$, not just asymptotic guarantees [s:015][s:025].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with $n = 2$ strategies [d:toy_check]. Let $\beta = [0.3, 0.6]$ (strategy 1 is safer, lower transmission) and $c = [5, 1]$ (strategy 1 is costlier). Set $\sigma = 0.1$, $\gamma = 0.5$, $\omega = 0.5$, so $\eta = \omega/(\omega + \gamma) = 0.5$. The cost budget is $c^* = 2.0$. Then $\tilde{c} = [4, 0]$, and the LP gives $x^* = [0.5, 0.5]$ with $\beta^* = 0.45$. The target endemic infectious fraction is $I^* = 0.5(1 - 0.1/0.45) \approx 0.3889$. We verify that the reference state formula and the LP solution are consistent [d:toy_check].

```python
# [d:toy_check]
import numpy as np

beta = np.array([0.3, 0.6])
c = np.array([5.0, 1.0])
sigma, gamma, omega = 0.1, 0.5, 0.5
eta = omega / (omega + gamma)  # 0.5
c_tilde = c - c[-1]  # [4.0, 0.0]
c_star = 2.0

# Solve LP: min beta'x s.t. c_tilde'x <= c_star, sum(x)=1, x>=0
# With n=2: x = [x1, 1-x1], constraint: 4*x1 <= 2 => x1 <= 0.5
# Minimize 0.3*x1 + 0.6*(1-x1) = 0.6 - 0.3*x1 => maximize x1 => x1=0.5
x_star = np.array([0.5, 0.5])
beta_star = beta @ x_star  # 0.45

# Verify LP optimality
assert np.isclose(beta_star, 0.45), f"beta_star={beta_star}"
assert np.isclose(c_tilde @ x_star, c_star), "cost constraint tight"

# Compute target endemic equilibrium
I_star = eta * (1 - sigma / beta_star)
R_star = (1 - eta) * (1 - sigma / beta_star)
assert np.isclose(I_star, 0.5 * (1 - 0.1 / 0.45)), f"I_star={I_star}"
assert np.isclose(I_star + R_star, 1 - sigma / beta_star), "I*+R* check"

# Verify reference state formula at x_star
B_at_xstar = beta @ x_star
I_hat = eta * (1 - sigma / B_at_xstar)
assert np.isclose(I_hat, I_star), "reference state matches equilibrium at x*"

# Verify G vanishes at equilibrium (I=I*, R=R*, B=beta*)
I_eq, R_eq = I_star, R_star
B_eq = beta_star
I_hat_eq = eta * (1 - sigma / B_eq)
R_hat_eq = (1 - eta) * (1 - sigma / B_eq)
v = 1.0  # design parameter upsilon
G_at_eq = (I_hat_eq - I_eq) + eta * (np.log(I_eq) - np.log(I_hat_eq)) \
          + v**2 * (beta_star - B_eq) + (B_eq / gamma) * (R_eq - R_hat_eq) * (1 - eta - R_eq)
assert np.isclose(G_at_eq, 0.0, atol=1e-12), f"G at equilibrium = {G_at_eq}"
print("All checks passed.")
```

## 6. Verification & Where It Breaks

The main theorem's guarantee holds under two key conditions: (1) the protocol must be Nash-stationary, meaning $\mathcal{V}(x,p) = 0$ if and only if $x$ is a best response to $p$ [s:036], and (2) the protocol must satisfy $\delta$-passivity with the homogeneity condition $\mathcal{P}(x, \alpha p) \geq \mathcal{P}(x, p)$ for $\alpha \geq 1$ [s:040]. IPC protocols with non-decreasing $\phi_j$ satisfy both conditions, with explicit $\mathcal{S}$ and $\mathcal{P}$ provided [s:042]. The homogeneity condition is essential for handling the lack of an a-priori bound on $|p(t)|$, since $q$ grows without bound in general [s:040]. Assumption 1 (the diminishing cost-effectiveness ratio, equation eq:BetaAndCIneq) is required for uniqueness of $x^*$ when $n \geq 3$ [s:028]. For $n = 2$, the design parameter $\rho^*$ does not appear in $r^*$, simplifying the construction [s:035]. The model assumes a well-mixed population (no network structure) [s:023], a fixed population size $N(t) = e^{gt}N(0)$ with constant birth-death differential $g$ [s:011], and a deterministic large-population limit for the evolutionary dynamics [s:008]. The anytime bounds derived from the Lyapunov function are only as tight as the Lyapunov function's level sets, and the approach requires exact knowledge of $\beta$, $c$, $\sigma$, $\gamma$, and $\omega$ [s:031].
