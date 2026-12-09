---
schema_version: '2.1'
id: ARXIV-2502.18984
kind: solved_problem
title: Cycles and collusion in congestion games under Q-learning
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 30780d925c204bac5cb446ef79a33e6c29afaf47e3e2e2ec63964e08272b02c3
one_sentence_insight: A deliberate delay asymmetry between self-learning and monitoring-feedback
  rates in Q-learners generates sustained Edgeworth-like cycles that beat the Pareto-inferior
  Nash equilibrium in congestion games.
the_trick: Introduce two distinct learning rates—fast α for updating the chosen action's
  Q-value and slow β for updating unchosen actions' Q-values via monitoring feedback—so
  that agents react quickly to their own outcomes but lag in reacting to others'.
  This α > β delay asymmetry creates oscillatory dynamics that prevent convergence
  to the bad Nash equilibrium and instead produce endogenous cycling through Pareto-superior
  outcomes.
counterfactual: Without the β-delay asymmetry, or with decaying exploration rates,
  Q-learners converge to the Pareto-inferior all-cross Nash equilibrium (cost 2) instead
  of cycling through better outcomes (cost 1.5). The collective cycling benefit is
  also individually exploitable—any single agent can flip to slow α / fast β for unilateral
  advantage.
enabling_conditions:
- Constant (non-decaying) exploration rate ε > 0 maintained throughout learning
- Strict learning-rate asymmetry α > β between self-feedback and monitoring-feedback
  updates
- Congestion game structure exhibiting a Braess Paradox (Nash equilibrium Pareto-dominated
  by a feasible split)
- Sufficiently large population n for cycle dynamics to stabilize across agents
problem_structure:
  objects: A population of n Q-learners, each maintaining a Q-vector over three actions
    (up, down, cross) in a Braess Paradox congestion game, with two learning rates
    α (self-feedback) and β (monitoring-feedback) and constant ε-greedy exploration.
  unknown: Whether time-averaged payoffs of the Q-learning dynamics converge to the
    Pareto-inferior Nash equilibrium or sustain Pareto-superior cyclical outcomes,
    and whether the parameter regime producing cycling is incentive-compatible in
    a meta-game.
  constraints: Exploration must be constant and non-decaying (ε > 0); monitoring-feedback
    rate must satisfy β < α; the game has a unique pure-strategy Nash equilibrium
    (all-cross, cost 2) that is Pareto-dominated by the social optimum (half up, half
    down, cost 1.5).
  objective: Characterize the learning-rate parameter space (α, β, ε) that produces
    sustained cycles with time-averaged payoffs beating Nash, and determine whether
    those parameters form a Nash equilibrium of the parameter-picking meta-game.
  regime: Finite-population repeated game (n up to 100 agents) with constant exploration,
    operating in the non-asymptotic regime where learning transients and cycle dynamics
    dominate over convergence guarantees.
  invariants: The Braess Paradox cost structure is fixed—Nash cost is always 2 and
    social optimum is always 1.5 regardless of n; the α > β ordering is maintained
    throughout; exploration ε remains constant and never decays to zero.
failed_attempts:
- approach: Single-rate Q-learning with bandit feedback only (agents learn exclusively
    from actions they took)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior algorithmic-collusion studies in Bertrand oligopoly and Prisoner's
    Dilemma assumed bandit feedback only—agents never observe payoffs of unchosen
    actions—so they could not investigate how monitoring-feedback delays affect dynamics
    or generate cycling behavior.
  span: s:023
- approach: Homogeneous-parameter Q-learning without meta-game incentive analysis
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Earlier work assumed all agents share the same learning parameters
    without testing whether those parameters are incentive-compatible in a meta-game
    where agents can choose their own learning rates, leaving open whether the cooperative
    regime is stable under strategic manipulation.
  span: s:006
- approach: Attributing cycles in congestion games to convergence to Markov equilibria
    (Klein 2021)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Cycles observed in earlier congestion-game work were attributed to
    convergence to Markov equilibria rather than to learning-pattern delays, providing
    no framework connecting learning-rate asymmetry between self-feedback and monitoring-feedback
    to cycle generation.
  span: s:011
operator_interface:
  requires:
  - A repeated strategic game with a Pareto-inefficient pure-strategy Nash equilibrium
  - Agents with access to both self-feedback (chosen-action payoff) and monitoring-feedback
    (unchosen-action payoff) signals
  - Ability to set and maintain two distinct learning rates alpha and beta with alpha
    > beta
  - Constant non-decaying exploration rate epsilon > 0
  produces:
  - Endogenous Edgeworth-like cycling whose time-averaged payoffs exceed the stage-game
    Nash equilibrium payoff
  - A two-stage meta-game in which the collectively optimal parameter regime is individually
    exploitable
  conflicts_with:
  - Decaying or zero exploration rate epsilon causes convergence to the Pareto-inferior
    Nash equilibrium
  - Symmetric learning rates (alpha = beta) eliminate the delay asymmetry and collapse
    cycling
  - Heterogeneous endogenous parameter selection dynamics beyond the static meta-game
    are not covered
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Introduce a deliberate asymmetry between two feedback-processing
    rates in a repeated multi-agent learning system so that the resulting delay mismatch
    generates sustained oscillations whose time-averaged outcomes dominate the static
    Nash equilibrium, while simultaneously exposing that the collectively beneficial
    parameter regime is not incentive-compatible in a meta-game over parameter choices.

    '
  before_state: 'A population of agents repeatedly selecting among actions in a strategic
    game with a unique Pareto-inefficient pure-strategy Nash equilibrium; agents use
    a single-rate learning rule with constant exploration, causing convergence to
    the inefficient equilibrium.

    '
  obstacle: 'Single-rate learning with constant exploration drives the population
    to the Pareto-inferior Nash equilibrium because fast convergence to best-response
    eliminates the oscillatory dynamics needed to sustain cooperative outcomes; prior
    work lacked a framework connecting feedback-rate asymmetry to cycle generation
    and to strategic incentive compatibility in parameter selection.

    '
  transformation: 'Split the learning update into two rates—alpha for self-feedback
    on the chosen action and beta < alpha for monitoring-feedback on unchosen actions—creating
    a delay asymmetry that prevents convergence and produces Edgeworth-like cycles;
    then formulate a two-stage meta-game (parameter selection then repeated play)
    to analyze incentive compatibility of the parameter regime.

    '
  invariant_exploited: 'The exponential moving average memory depth ~1/rate creates
    a phase lag between self-feedback and monitoring-feedback signals; when alpha
    > beta, agents react quickly to their own payoff but slowly to others'', producing
    overshoot-and-oscillate dynamics analogous to delayed negative feedback in control
    systems.

    '
  cost_paid: 'The collectively optimal cycling regime (fast alpha, slow beta) is individually
    exploitable—any single agent gains by flipping to slow alpha, fast beta—so the
    mechanism is not a Nash equilibrium of the meta-game and is fragile to strategic
    parameter manipulation; additionally, constant non-decaying exploration is required,
    which is unrealistic in finite-horizon settings.

    '
  preconditions:
  - Repeated strategic game with a Pareto-inefficient pure-strategy Nash equilibrium
  - Agents observe both chosen-action payoff and unchosen-action payoff (monitoring
    feedback)
  - Two distinct learning rates can be set with alpha > beta
  - Constant non-decaying exploration rate epsilon > 0 maintained throughout
  failure_modes:
  - With decaying or zero exploration, agents converge to the Pareto-inferior Nash
    equilibrium and cycling vanishes
  - With symmetric rates (alpha = beta), the delay asymmetry disappears and no oscillation
    is generated
  - The collectively beneficial parameter regime is not a meta-game Nash equilibrium,
    so strategic agents can exploit it
  - Heterogeneous populations with fully endogenous parameter dynamics beyond the
    static meta-game are not addressed
sources:
- id: ARXIV-2502.18984
  title: Cycles and collusion in congestion games under Q-learning
  url: https://arxiv.org/abs/2502.18984
solves:
- P-cycles-and-collusion-in-congestion-games-under-q-learnin
uses:
- epsilon_greedy_exploration
- asymmetric_dual_rate_exponential_moving_average
- repeated_game_cycling
breaks_obstacle:
- pareto_inefficient_nash_convergence
depends_on: []
combines_with:
- ARXIV-2605.31072
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 57.45
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In a Braess Paradox congestion game, Q-learners with fast self-learning ($\alpha$) and slow monitoring-feedback learning ($\beta$) produce Edgeworth-like cycles whose time-averaged payoffs beat the Pareto-inferior Nash equilibrium, but any single agent can unilaterally benefit by flipping to slow self-learning and fast monitoring-feedback learning [s:012].
- **The Trick:** Introduce a second learning rate $\beta$ for monitoring feedback on unchosen actions (always $\beta < \alpha$), creating a delay asymmetry that generates endogenous cycling rather than convergence to Nash [s:023][s:025].
- **Counterfactual:** Without the $\beta$-delay asymmetry—or with decaying exploration rates—Q-learners converge to the Pareto-inferior all-cross Nash equilibrium (cost 2) instead of cycling through Pareto-superior outcomes (cost 1.5) [s:017][s:019][s:011].

## 1. What Was the Problem?
A population of $n$ Q-learners must repeatedly choose among three routes—up, down, and cross—in a generalized Braess Paradox congestion game, aiming to minimize travel cost [s:015]. The unique pure-strategy Nash equilibrium has all agents picking cross, yielding travel cost 2 for everyone, which is Pareto inefficient because splitting the population equally between up and down yields cost 1.5 [s:017][s:s:018][s:019]. The central question is whether a population of Q-learners using $\epsilon$-greedy exploration will converge to this bad Nash equilibrium or achieve Pareto-superior outcomes [s:011]. Prior work on algorithmic collusion in Bertrand and Prisoner's Dilemma settings showed that constant exploration rates can sustain cooperation, but those results did not address congestion games with many players or the role of monitoring feedback delays [s:004][s:005]. This paper extends the analysis by characterizing how learning rates drive cyclical dynamics, analyzing semi-bandit versus full-monitoring feedback, and formulating a parameter-picking meta-game [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier algorithmic-collusion studies in Bertrand oligopoly and Prisoner's Dilemma showed that Q-learning with constant exploration ($0 < \epsilon \leq 0.1$) can sustain Pareto improvements over Nash [s:004]. However, those results assumed bandit feedback only—agents learn exclusively from actions they took—and did not investigate how monitoring feedback on unchosen actions affects dynamics [s:023]. Prior work also assumed homogeneous parameters without testing whether those parameters are incentive-compatible in a meta-game where agents choose their own learning rates [s:006]. In congestion games specifically, cycles observed in earlier work (e.g., Klein 2021) were attributed to convergence to Markov equilibria, not to learning-pattern delays [s:011]. The real bottleneck was the absence of a framework connecting learning-rate asymmetry (between self-feedback and monitoring-feedback) to cycle generation and to strategic incentive compatibility in parameter selection [s:012][s:006].

## 3. What Solution Worked
The authors introduce a two-rate Q-learning scheme: agents update their own chosen action's $Q$-value with learning rate $\alpha$ via $Q(a_i) \leftarrow Q(a_i) + \alpha(r - Q(a_i))$, and simultaneously update unchosen actions' $Q$-values with a slower rate $\beta < \alpha$ via $Q(a_{-i}) \leftarrow Q(a_{-i}) + \beta(r - Q(a_{-i}))$ [s:022][s:024][s:025]. This delay asymmetry—fast self-learning, slow monitoring—generates Edgeworth-like cycles in a Braess Paradox congestion game with $n$ players, where time-averaged payoffs exceed the stage-game Nash [s:012]. The authors then formulate a two-stage meta-game: in stage 1, competitive designers pick parameters; in stage 2, the repeated route-picking game is played [s:027]. They show that the parameter combination fostering collective cycling (fast $\alpha$, slow $\beta$) is not incentive-compatible—any single agent benefits from flipping to slow $\alpha$, fast $\beta$ [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Game setup:** Each of $n$ agents picks among three actions (up, down, cross) with cost functions $u_{\text{up}} = 1 + \frac{f(\text{up})+f(\text{cross})}{n}$, $u_{\text{cross}} = \frac{f(\text{up})+2f(\text{cross})+f(\text{down})}{n}$, $u_{\text{down}} = 1 + \frac{f(\text{down})+f(\text{cross})}{n}$ [s:016].
2. **Nash equilibrium:** All agents pick cross, cost = 2; socially optimal split (half up, half down) gives cost = 1.5 [s:017][s:018][s:019].
3. **Q-learning update:** Agents use $\epsilon$-greedy exploration with constant $\epsilon > 0$; chosen action updated with rate $\alpha$, unchosen actions updated with rate $\beta < \alpha$ [s:021][s:022][s:024][s:025].
4. **Cycle mechanism:** The $\alpha > \beta$ asymmetry means agents react quickly to their own feedback but slowly to others' feedback, creating oscillatory delay dynamics that prevent convergence to Nash [s:023][s:012].
5. **Meta-game incentive:** Fast $\alpha$ / slow $\beta$ produces good collective outcomes but is individually exploitable—flipping to slow $\alpha$ / fast $\beta$ gives a unilateral advantage [s:012][s:027].

## 5. Concrete Walkthrough / Core Equation
Consider a Braess Paradox game with $n = 4$ agents. The cost functions are: $u_{\text{up}} = 1 + \frac{f(\text{up})+f(\text{cross})}{4}$, $u_{\text{cross}} = \frac{f(\text{up})+2f(\text{cross})+f(\text{down})}{4}$, $u_{\text{down}} = 1 + \frac{f(\text{down})+f(\text{cross})}{4}$ [s:016]. At the Nash equilibrium (all cross): $u_{\text{cross}} = \frac{0+8+0}{4} = 2$ [s:017]. At the social optimum (2 up, 2 down): $u_{\text{up}} = 1 + \frac{2+0}{4} = 1.5$ [s:019]. The Q-update for a chosen action is $Q(a_i) \leftarrow Q(a_i) + \alpha(r - Q(a_i))$, an exponential moving average with memory depth $\sim 1/\alpha$ [s:022][s:033]. The monitoring update for unchosen actions uses $\beta < \alpha$, so agents lag in reacting to others' actions [s:024][s:025]. This lag creates the oscillation: when many agents pick cross, their high cost slowly propagates through $\beta$-updates to make up/down look attractive, but by the time $Q$-values adjust, the population has shifted, overshooting in the other direction [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def braess_costs(action_counts, n):
    """Compute costs for up, cross, down given action counts."""
    f_up, f_cross, f_down = action_counts
    u_up = 1 + (f_up + f_cross) / n
    u_cross = (f_up + 2 * f_cross + f_down) / n
    u_down = 1 + (f_down + f_cross) / n
    return u_up, u_cross, u_down

n = 4
# Nash: all cross
costs_nash = braess_costs((0, 4, 0), n)
assert abs(costs_nash[1] - 2.0) < 1e-12, f"Nash cross cost should be 2.0, got {costs_nash[1]}"

# Social optimum: 2 up, 2 down
costs_opt = braess_costs((2, 0, 2), n)
assert abs(costs_opt[0] - 1.5) < 1e-12, f"Optimal up cost should be 1.5, got {costs_opt[0]}"
assert abs(costs_opt[2] - 1.5) < 1e-12, f"Optimal down cost should be 1.5, got {costs_opt[2]}"

# Verify Q-update: exponential moving average with rate alpha
alpha, beta = 0.5, 0.2
Q = np.array([1.5, 2.0, 1.5])  # initial Q-values for up, cross, down
r = 1.75  # observed reward for chosen action 'up'
Q_new = Q + alpha * (r - Q)  # only chosen action updated
assert abs(Q_new[0] - (1.5 + 0.5 * (1.75 - 1.5))) < 1e-12
# Monitoring update for unchosen actions uses beta
Q_monitor = Q + beta * (r - Q)
assert abs(Q_monitor[1] - (2.0 + 0.2 * (1.75 - 2.0))) < 1e-12
# Key asymmetry: alpha > beta means chosen-action Q moves faster
assert abs(Q_new[0] - Q[0]) > abs(Q_monitor[1] - Q[1]), "alpha-update should exceed beta-update"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The paper verifies its claims through numerical simulations of $n$ Q-learners in the Braess Paradox game, measuring time-averaged travel time $\langle C \rangle$ and cycle period/asymmetry [s:028][s:042]. The cycle mechanism is robust for populations up to $n = 100$ agents with small non-decaying exploration rates [s:005]. However, the key finding is that the parameter regime producing collective cycling (fast $\alpha$, slow $\beta$) is **not** a symmetric pure-strategy Nash equilibrium of the parameter-picking meta-game—any single agent can unilaterally deviate to slow $\alpha$ / fast $\beta$ for individual advantage [s:012][s:006]. This incentive incompatibility means the socially beneficial cycling outcome is fragile to strategic parameter manipulation [s:006]. The analysis also assumes constant (non-decaying) exploration $\epsilon > 0$ throughout; with decaying $\epsilon$ or deterministic policies ($\epsilon = 0$), prior work shows Q-learning does not generally converge to Nash or sustain collusion [s:003][s:006]. The framework does not yet address heterogeneous populations with fully endogenous parameter selection dynamics beyond the static meta-game analysis [s:027].
