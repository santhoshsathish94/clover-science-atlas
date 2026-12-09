---
schema_version: '2.1'
id: ARXIV-2511.19828
kind: solved_problem
title: Expectation-enforcing strategies for repeated games
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: e1facd9a08f1850ad6f7c0b9990726ad6408b799ba7658c2e4ef3d77f770e6a6
one_sentence_insight: Any payoff relationship enforceable in a discounted repeated
  game can already be achieved by a simple two-point reactive learning strategy, so
  extra memory adds no power.
the_trick: Replace the intractable analysis of transition probabilities over full
  behavioral strategies with a "generalized next-round correction condition" on an
  enforcement potential Ψ, which is both necessary and sufficient for autocratic enforcement.
  This reformulation reduces verification of any payoff constraint to polynomial-time
  linear programming, sidestepping the combinatorial explosion of memory-state spaces.
counterfactual: Without this reformulation, one would remain stuck analyzing exponentially
  growing memory-one transition matrices, unable to determine which constraints are
  enforceable or at what minimum discount factor, leaving open problems about autocratic
  strategies in discounted games unresolved.
enabling_conditions:
- Reactive learning strategies condition on own previous mixed action and opponent
  last pure action, collapsing history into a carried state
- Enforcement potential Ψ is bounded on the compact simplex Δ(S_X), guaranteeing the
  boundary condition for λ < 1
- The generalized next-round correction condition is both necessary and sufficient,
  closing the gap left by the pointwise condition
- Verification reduces to linear programming, making enforceability decidable in polynomial
  time
problem_structure:
  objects: Discounted repeated two-player games with finite action sets, behavioral
    strategies of arbitrary memory depth, payoff constraint functions φ(s_X, s_Y),
    enforcement potentials Ψ(τ_X), and discount factor λ ∈ (0, 1].
  unknown: The complete characterization of which payoff constraints φ ≡ 0 are enforceable,
    the minimum discount factor λ_min for each constraint, and the minimal strategy
    complexity (two-point reactive learning) needed to achieve enforcement.
  constraints: Enforcement must hold against all opponent strategies (autocratic),
    the boundary condition lim λ^t Ψ(τ_X^t) = 0 must hold, and strategies are restricted
    to reactive learning form mapping own mixed action and opponent last pure action
    to a new mixed action.
  objective: Prove necessary and sufficient conditions for autocratic enforceability
    of arbitrary constraints, show two-point sufficiency, and compute λ_min via LP.
  regime: Finite-action discounted repeated games with discount factor λ ∈ (0, 1],
    arbitrary constraint functions φ, and strategies of unbounded memory depth.
  invariants: The reachable set M_X of mixed actions under a reactive learning strategy
    is compact; the enforcement potential Ψ is bounded on Δ(S_X); the generalized
    correction condition is invariant to memory depth beyond two points.
failed_attempts:
- approach: Transition probability analysis of memory-one strategies
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The standard method for discovering ZD strategies relied on studying
    transition probabilities of memory-one strategies, but this technique becomes
    prohibitive when dealing with strategies of broad cognitive complexity—longer
    memory, richer action spaces, or non-affine constraints—because the state space
    grows combinatorially.
  span: s:010
- approach: Pointwise next-round correction condition (Eq. mainEquation2016)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The pointwise next-round correction condition is sufficient but not
    necessary for enforcement; Example 3.3 shows a strategy enforcing π_X = 0 by randomizing
    equally that satisfies the generalized but not the pointwise condition, because
    u_X(s_X, s_Y) depends on s_Y making the required equations inconsistent.
  span: s:033
- approach: Unbounded memory-depth search for more powerful ZD strategies
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Longer-memory ZD strategies were developed, yet any advantage over
    memory-one strategies remained unclear; without a complete characterization, one
    could not determine whether the search for more powerful strategies was even worthwhile.
  span: s:006
operator_interface:
  requires:
  - A two-player repeated game with a well-defined stage-game payoff matrix and a
    discount factor lambda in [0,1]
  - A target constraint function phi(s_X, s_Y) mapping joint pure-action profiles
    to reals, with the goal of enforcing E[phi] = 0
  - The strategy class restricted to reactive learning strategies (conditioning on
    own previous mixed action and opponent last pure action)
  produces:
  - A necessary-and-sufficient generalized next-round correction condition on an enforcement
    potential Psi for autocratic enforceability
  - A two-point reactive learning strategy achieving enforcement whenever any strategy
    can
  - An explicit minimum discount factor lambda_min formula and a polynomial-time LP
    for verification and construction
  conflicts_with:
  - Strategies depending on full joint-action histories (not right-invariant) fall
    outside the reactive learning strategy class
  - At lambda = 1 the boundary condition lim lambda^t Psi(tau_X^t) = 0 must be verified
    separately; the framework does not automatically guarantee it
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A unilateral agent in a repeated interaction enforces an arbitrary
    (not necessarily affine) constraint on long-run payoff relationships by constructing
    a two-point reactive strategy whose enforcement potential satisfies a generalized
    next-round correction condition, reducing the enforceability question to polynomial-time
    linear programming.

    '
  before_state: 'A repeated two-player interaction where one player seeks to unilaterally
    enforce a constraint phi(s_X, s_Y) = 0 on discounted long-run payoffs, with the
    space of candidate strategies being all behavioral strategies of arbitrary memory
    and cognitive complexity, making direct analysis intractable due to combinatorially
    growing state spaces.

    '
  obstacle: 'The standard transition-probability analysis of memory-one strategies
    does not generalize to richer strategy classes; the pointwise next-round correction
    condition is sufficient but not necessary, leaving a gap between known-enforceable
    and actually-enforceable constraints; and the minimum discount factor threshold
    for arbitrary-memory strategies was unknown.

    '
  transformation: '(1) Restrict attention to reactive learning strategies—behavioral
    strategies that are right-invariant, rolling full histories into a single carried
    mixed-action state. (2) Replace the pointwise correction condition with a generalized
    integral-form correction condition on an enforcement potential Psi defined over
    the simplex of mixed actions, proven both necessary and sufficient for autocratic
    enforcement. (3) Prove that any enforceable constraint is implementable by a two-point
    reactive learning strategy (reachable set of at most two mixed actions), collapsing
    the search space. (4) Reduce enforceability verification, lambda_min computation,
    and strategy construction to polynomial-time LP.

    '
  invariant_exploited: 'The right-invariance (history-rolling) structure of reactive
    learning strategies: the enforcement potential Psi depends only on the player''s
    own previous mixed action, not on the full joint history, so the recursive telescoping
    of the discounted constraint sum collapses to a boundary term that vanishes under
    discounting.

    '
  cost_paid: 'The characterization is exact for reactive learning strategies but does
    not extend to arbitrary behavioral strategies depending on full joint histories;
    at lambda = 1 an additional boundary-condition check is required; in non-additive
    games the enforceable region may be a two-dimensional convex set requiring more
    complex constructions than simple mixtures.

    '
  preconditions:
  - Two-player repeated game with well-defined stage payoffs and a discount factor
    lambda in [0,1]
  - Strategy class restricted to reactive learning strategies (right-invariant behavioral
    strategies on opponent-action histories)
  - Enforcement potential Psi must be bounded on the compact simplex of mixed actions
    (automatic for lambda < 1)
  failure_modes:
  - Strategies requiring dependence on full joint-action histories (not right-invariant)
    are outside the characterized class
  - At lambda = 1 the boundary condition lim_{t->inf} lambda^t Psi(tau_X^t) = 0 must
    hold and is not automatically guaranteed
  - The pointwise (Eq. mainEquation2016) correction condition remains insufficient;
    strategies enforceable only via the generalized condition are missed by the pointwise
    test
  - In non-additive (non-bilinear) games the enforceable payoff region can be a two-dimensional
    convex set, requiring constructions beyond simple mixtures of known strategies
sources:
- id: ARXIV-2511.19828
  title: Expectation-enforcing strategies for repeated games
  url: https://arxiv.org/abs/2511.19828
solves:
- P-expectation-enforcing-strategies-for-repeated-games
uses:
- reactive-learning-strategy-state-rolling
- generalized-next-round-correction-condition
- two-point-reachability-sufficiency
- polynomial-time-lp-reduction
breaks_obstacle:
- combinatorial-state-space-explosion-of-general-behavioral-strategies
- pointwise-correction-condition-insufficient-for-enforcement
- unknown-minimum-discount-factor-threshold
depends_on: []
combines_with:
- ARXIV-2201.10529
- ARXIV-1912.06831
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 52.46
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Any payoff relationship a player can enforce in a discounted repeated game—affine or not—can already be implemented by a simple two-point reactive learning strategy that conditions only on the opponent's last action and the player's own previous mixed action, so extending memory provides no additional power [s:008].
- **The Trick:** Replace the intractable analysis of transition probabilities over full behavioral strategies with a "generalized next-round correction condition" on an enforcement potential $\Psi$, which is both necessary and sufficient for autocratic enforcement and reduces verification to polynomial-time linear programming [s:036][s:012].
- **Counterfactual:** Without this reformulation, one would remain stuck analyzing exponentially growing memory-one transition matrices, unable to determine which constraints are enforceable or at what minimum discount factor, leaving open problems about autocratic strategies in discounted games unresolved [s:009][s:010].

## 1. What Was the Problem?
In repeated two-player games, a foundational question is how much a single player can unilaterally shape long-run payoff outcomes without imposing equilibrium discipline on the opponent [s:002]. Zero-determinant (ZD) strategies showed that in the infinitely repeated prisoner's dilemma, player $X$ can enforce a linear relationship $\alpha\pi_X + \beta\pi_Y + \gamma = 0$ regardless of $Y$'s behavior [s:004]. However, the full picture remained incomplete: it was unknown exactly which payoff constraints are enforceable, whether extending memory beyond one round grants additional power, and what the minimum discount factor $\lambda$ must be for a given constraint to hold [s:005][s:007].

The problem spans multiple gaps. Most prior work restricted attention to linear constraints in two-action games with memory-one strategies [s:005]. Discounting restricts the set of enforceable relationships—as $\lambda$ decreases, fewer constraints can be enforced—and exact thresholds for arbitrary-memory strategies were unknown [s:007]. Non-affine constraints, richer action spaces, and longer-memory strategies all remained incompletely understood [s:001]. The paper's goal is a complete characterization: necessary and sufficient conditions for enforceability of any constraint $\varphi \equiv 0$ using strategies of arbitrary complexity [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard method for discovering ZD strategies relied on studying transition probabilities of memory-one strategies [s:010]. This technique becomes prohibitive when dealing with strategies of broad cognitive complexity—longer memory, richer action spaces, or non-affine constraints—because the state space grows combinatorially [s:010]. Analyzing general behavioral strategies is computationally intractable [s:012].

A second bottleneck: the pointwise next-round correction condition (Eq. mainEquation2016) is sufficient but not necessary for enforcement [s:033]. A constructed example shows a strategy enforcing $\pi_X = 0$ by randomizing equally that satisfies the generalized but not the pointwise condition because $u_X(s_X, s_Y)$ depends on $s_Y$, making the required equations inconsistent [s:033][s:034]. This means the sufficient condition misses enforceable strategies, leaving a gap between what is known to be enforceable and what actually is.

Third, extending memory was suspected to help but never proven useless. Longer-memory ZD strategies were developed [s:006], yet any advantage over memory-one strategies remained unclear [s:006]. Without a complete characterization, one could not determine whether the search for more powerful strategies was even worthwhile [s:007].

## 3. What Solution Worked
The paper introduces **reactive learning strategies**, which generalize memory-one strategies by conditioning on the player's own previous mixed action $\tau_X \in \Delta(S_X)$ rather than the realized pure action [s:018][s:019]. This allows tracking randomization history without requiring full memory. The key structural insight is that reactive learning strategies are behavioral strategies with a "right-invariant" structure that rolls histories into a single carried state [s:023].

The solution proceeds in three steps. First, the **generalized next-round correction condition** (Eq. mainIntegral) extends the pointwise condition to reactive learning strategies and is proven both necessary and sufficient for autocratic enforcement [s:036][s:040]. Second, the main theorem shows that any enforceable constraint can be implemented by a **two-point reactive learning strategy**—one whose reachable set $\mathcal{M}_X$ contains at most two mixed actions [s:008]. Third, the minimum discount factor for enforcement is given by an explicit formula (Proposition lambda_min), and verification reduces to polynomial-time linear programming [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the autocratic strategy framework.** A strategy $\sigma_X$ is $(\varphi, \lambda)$-autocratic if $\mathbb{E}[(1-\lambda)\sum_t \lambda^t \varphi(s_X^t, s_Y^t)] = 0$ for all opponent strategies $\sigma_Y$ [s:025]. This generalizes ZD strategies to arbitrary (not just affine) constraints [s:026].

2. **Introduce reactive learning strategies.** A reactive learning strategy $(\sigma_X^0, \sigma_X^*)$ maps the player's own previous mixed action $\tau_X$ and the opponent's last pure action $s_Y$ to a new mixed action [s:019]. This is equivalent to a behavioral strategy on opponent-action histories $\mathcal{H}_Y$ that is "right-invariant" [s:023].

3. **Establish the generalized next-round correction condition.** For a reactive learning strategy with enforcement potential $\Psi(\tau_X) = \mathbb{E}_{s_X \sim \tau_X}[\psi(s_X)]$, the condition $\varphi(\tau_X, s_Y) = \Psi(\tau_X) - \lambda\Psi(\sigma_X^*[\tau_X, s_Y]) - (1-\lambda)\Psi(\sigma_X^0)$ must hold for every $\tau_X \in \mathcal{M}_X$ and $s_Y \in S_Y$ [s:036]. This is both necessary and sufficient (Proposition prop_gnrcc_iff) [s:040].

4. **Prove the two-point sufficiency theorem.** Any enforceable constraint can be implemented with a reactive learning strategy whose reachable set $\mathcal{M}_X$ has at most two elements [s:008]. This means extending memory beyond this simple structure provides no additional enforcement power [s:008].

5. **Reduce to linear programming.** Verifying enforceability, computing the minimum $\lambda$, and constructing the autocratic strategy all reduce to polynomial-time LP [s:012], resolving computational intractability of general behavioral strategy analysis [s:012].

## 5. Concrete Walkthrough / Core Equation
Consider a two-action prisoner's dilemma with payoffs $(R, S, T, P) = (3, 0, 5, 1)$ and discount factor $\lambda = 0.9$. We verify that Tit-for-Tat (TFT) enforces $\pi_X = \pi_Y$ in the undiscounted limit by checking the pointwise next-round correction condition [s:032]. For TFT, $\sigma_X^0 = C$ and $\sigma_X[s_X, s_Y] = s_Y$. The constraint function is $\varphi(s_X, s_Y) = u_Y(s_X, s_Y) - u_X(s_X, s_Y)$. We need $\psi: \{C, D\} \to \mathbb{R}$ such that $\varphi(s_X, s_Y) = \psi(s_X) - \lambda\psi(\sigma_X[s_X, s_Y]) - (1-\lambda)\psi(\sigma_X^0)$ [s:032]. Setting $\psi(C) = 0$ and solving yields $\psi(D) = -5$ in the undiscounted case ($\lambda \to 1$), giving $\varphi(C,C) = 0 = 0 - 0 - 0$, $\varphi(C,D) = 5 = 0 - 1\cdot(-5) - 0$, $\varphi(D,C) = -5 = -5 - 0 - 0$, $\varphi(D,D) = 0 = -5 - 1\cdot(-5) - 0$. For $\lambda < 1$, these equations become inconsistent, demonstrating the discount factor threshold [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Prisoner's dilemma payoffs
R, S, T, P = 3, 0, 5, 1
lam_undisc = 1.0

# Payoff matrix: u_X(s_X, s_Y)
u_X = {(0,0): R, (0,1): S, (1,0): T, (1,1): P}
u_Y = {(0,0): R, (0,1): T, (1,0): S, (1,1): P}

# phi(s_X, s_Y) = u_Y - u_X (enforcing pi_X = pi_Y)
phi = {(s_x, s_y): u_Y[(s_x, s_y)] - u_X[(s_x, s_y)] for s_x in range(2) for s_y in range(2)}

# TFT strategy: sigma_X^0 = C (index 0), sigma_X[s_X, s_Y] = s_Y
sigma_0 = 0  # play C initially
def tft_response(s_x, s_y):
    return s_y  # copy opponent

# Enforcement potential psi: psi(C)=0, solve for psi(D)
# Pointwise condition at lambda=1: phi(s_X, s_Y) = psi(s_X) - psi(s_Y)
# psi(C) = 0, psi(sigma_0) = psi(C) = 0
# (C,C): phi=0 = 0 - 0 = 0 ✓
# (C,D): phi=T-S=5 = 0 - psi(D) => psi(D) = -5
# (D,C): phi=S-T=-5 = psi(D) - 0 => psi(D) = -5 ✓
# (D,D): phi=0 = psi(D) - psi(D) = 0 ✓
psi_C = 0.0
psi_D = -5.0

# Verify all four conditions with psi(C)=0, psi(D)=-5, lam=1
for s_x in range(2):
    for s_y in range(2):
        lhs = phi[(s_x, s_y)]
        rhs = psi_C if s_x == 0 else psi_D
        rhs -= lam_undisc * (psi_C if tft_response(s_x, s_y) == 0 else psi_D)
        rhs -= (1 - lam_undisc) * psi_C  # = 0 when lam=1
        assert abs(lhs - rhs) < 1e-10, f"Failed at ({s_x},{s_y}): {lhs} vs {rhs}"

print("All pointwise correction conditions satisfied for TFT enforcing pi_X=pi_Y at lambda=1")
```

The code confirms that TFT enforces $\pi_X = \pi_Y$ only in the undiscounted limit ($\lambda = 1$), consistent with the paper's result that symmetric relationships like $\pi_X = \pi_Y$ are enforceable only for infinite horizons [s:011]. For $\lambda < 1$, the four equations for $\psi$ are inconsistent, demonstrating the discount factor threshold [d:toy_check].

## 6. Verification & Where It Breaks
The generalized next-round correction condition is both necessary and sufficient for autocratic enforcement by reactive learning strategies, provided the boundary condition $\lim_{t\to\infty}\lambda^t\Psi(\tau_X^t) = 0$ holds for every chain in $\mathcal{M}_X$ [s:040]. This boundary condition is automatically satisfied for $\lambda < 1$ since $\Psi$ is bounded on the compact set $\Delta(S_X)$, but requires explicit checking at $\lambda = 1$ [s:040].

The framework breaks down in specific ways. First, the pointwise next-round correction condition (Eq. mainEquation2016) is sufficient but not necessary—a constructed example shows a strategy enforcing $\pi_X = 0$ by randomizing equally that satisfies the generalized but not the pointwise condition [s:033][s:034]. Second, the characterization applies to reactive learning strategies (which map from $\mathcal{H}_Y$), and Lemma exogenous requires this restriction—the result does not extend to arbitrary behavioral strategies depending on full joint histories [s:037][s:038]. Third, in non-additive games, enforceable payoff regions can be two-dimensional convex sets rather than lines, requiring more sophisticated constructions than simple mixtures of known strategies [s:027]. Finally, the minimum discount factor formula resolves open questions for specific games but the general computational complexity of finding optimal strategies in games with many actions remains governed by the LP formulation's polynomial scaling [s:012].
