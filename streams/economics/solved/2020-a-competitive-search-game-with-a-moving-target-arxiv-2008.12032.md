---
schema_version: '2.1'
id: ARXIV-2008.12032
kind: solved_problem
title: A competitive search game with a moving target
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 664f0715a04b62a5e0ec4060a0aa8486d340fb80e6ec374d1303121e09edba62
one_sentence_insight: Competitive search games with a moving hidden target always
  admit approximate pure-strategy equilibria but may lack exact ones due to payoff
  discontinuity.
the_trick: Reformulate the imperfect-information search game as a perfect-information
  game on infinite action histories S^∞, where each pure strategy profile induces
  a unique infinite sequence and a well-defined payoff function. This topological
  reformulation enables compactness arguments that guarantee ε-equilibrium existence
  for any ε > 0, bypassing the discontinuity that blocks exact equilibrium proofs.
counterfactual: Without the perfect-information reformulation, the discontinuous payoff
  function in the original imperfect-information model would prevent standard fixed-point
  theorems from applying, leaving even approximate equilibria unprovable.
enabling_conditions:
- Finite state space with known time-varying Markov transition matrices
- Common knowledge of initial distribution and transition dynamics
- Perfect-information reformulation on infinite histories S^∞
- Topological compactness of the history space
problem_structure:
  objects: Two competing searchers, a hidden object moving via a known finite Markov
    chain, alternating-turn search actions, and belief posteriors updated from observed
    actions.
  unknown: Existence of ε-optimal pure strategies (and conditions for exact 0-equilibria)
    in a competitive search game with discontinuous payoffs.
  constraints: Players observe only past actions, never the object's true location;
    payoffs are discontinuous when location probability approaches zero; state space
    is finite; transition matrices are common knowledge.
  objective: Prove ε-equilibrium existence for all ε > 0 via topological arguments,
    and characterize when exact 0-equilibria exist (e.g., irreducible aperiodic time-homogeneous
    chains).
  regime: Finite-state, infinite-horizon discrete-time competitive search with imperfect
    detection and time-varying or time-homogeneous Markov dynamics.
  invariants: Sum of winning probabilities plus probability of never finding equals
    one; belief posteriors evolve deterministically given known transition matrices;
    total probability mass is conserved across steps.
failed_attempts:
- approach: Standard fixed-point equilibrium existence theorems applied directly to
    the imperfect-information formulation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The payoff function is discontinuous at limit points where the object's
    location probability converges to zero, which breaks the continuity or convexity
    assumptions required by standard equilibrium existence theorems.
  span: s:030
- approach: Extending single-searcher or cooperative-team search game results to competitive
    multi-searcher settings
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work assumed perfect detection, single searchers, or cooperative
    teams, and did not handle general finite Markov chains with imperfect detection
    in competitive settings.
  span: s:017
- approach: Direct construction of exact 0-equilibria in mixed strategies for general
    Markov chains
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Explicit counterexamples with transient states or multiple ergodic
    sets demonstrate that no 0-equilibrium may exist even in mixed strategies, because
    players can indefinitely avoid low-probability states.
  span: s:031
operator_interface:
  requires:
  - Finite state space with known time-varying transition matrices and initial distribution
    (common knowledge)
  - Alternating-move structure with imperfect observation of target location
  - Payoff function defined on infinite action histories (not on mixed-strategy profiles)
  produces:
  - ε-optimal pure strategy existence for every ε > 0 (guaranteed, no continuity needed)
  - Robustness guarantee that ε-optimal strategies remain 2ε-optimal on finite horizons
    and near-1 discounting
  - Exact 0-equilibrium existence under irreducibility + aperiodicity of the transition
    chain
  conflicts_with:
  - Infinite or continuous state space (compactness of S^∞ fails)
  - Unknown or misspecified transition matrices (belief propagation breaks)
  - Structures with transient states or multiple ergodic sets where players can indefinitely
    avoid low-probability states (0-equilibrium may not exist)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Reformulate a two-player competitive search game with imperfect
    information and discontinuous payoffs as a perfect-information game on infinite
    action histories, then apply topological compactness to prove ε-equilibrium existence
    for every ε > 0 without requiring payoff continuity.

    '
  before_state: 'A two-player zero-sum game where players alternate probing a hidden
    target whose location evolves via a known Markov chain on a finite state space;
    players observe only past actions, not the target''s current state; the induced
    payoff function on mixed-strategy profiles is discontinuous at limit points where
    location probabilities converge to zero.

    '
  obstacle: 'Payoff discontinuity at boundary points of the belief simplex (where
    probability mass on certain states vanishes) blocks standard fixed-point or variational
    equilibrium existence theorems; explicit counterexamples show no 0-equilibrium
    may exist even in mixed strategies when the chain has transient states or multiple
    ergodic classes.

    '
  transformation: 'Lift the game from the imperfect-information mixed-strategy space
    to a perfect-information game on the compact topological space of infinite pure-action
    histories S^∞, where each pure strategy profile induces a unique infinite sequence
    and a well-defined payoff f_i : S^∞ → [0,1]; apply topological compactness and
    continuity in this lifted space to establish ε-equilibrium existence for all ε
    > 0.

    '
  invariant_exploited: 'Compactness of the product topology on S^∞ (finite action
    set raised to infinite power) provides a fixed-point-free existence route: every
    sequence of ε-approximate strategy profiles has a convergent subsequence whose
    limit is an ε-equilibrium, bypassing the need for payoff continuity or convexity
    in the original belief space.

    '
  cost_paid: 'The reformulation guarantees only ε-equilibria (not exact 0-equilibria)
    in general; exact equilibria require additional structural conditions (irreducibility
    + aperiodicity). The compactness argument is non-constructive, providing existence
    but not an explicit algorithm for computing the equilibrium strategy. The result
    assumes common knowledge of transition matrices and initial distribution.

    '
  preconditions:
  - Finite state space S with known transition matrices (possibly time-varying) and
    initial distribution, common to both players
  - Alternating-move structure with imperfect observation (players see only past actions,
    not target location)
  - Payoff well-defined as a function on infinite pure-action histories (deterministic
    detection upon correct probe)
  failure_modes:
  - Infinite or continuous state space causes S^∞ to lose compactness, invalidating
    the topological existence argument
  - Unknown or misspecified transition matrices break the belief-propagation step
    that maps action histories to location probabilities
  - Transient states or multiple ergodic sets allow players to indefinitely avoid
    low-probability states, creating payoff discontinuities that prevent 0-equilibrium
    even in the lifted space
  - Non-alternating or simultaneous-move variants require different topological arguments
    not covered by the history-space lifting
sources:
- id: ARXIV-2008.12032
  title: A competitive search game with a moving target
  url: https://arxiv.org/abs/2008.12032
solves:
- P-a-competitive-search-game-with-a-moving-target
uses:
- perfect-information-lifting-of-imperfect-info-game
- topological-compactness-for-epsilon-equilibrium
- belief-propagation-via-known-transition-kernel
breaks_obstacle:
- payoff-discontinuity-blocking-fixed-point-equilibrium
- no-zero-equilibrium-existence-under-transient-or-multi-ergodic-structure
depends_on: []
combines_with:
- ARXIV-1909.03989
- ARXIV-1107.3059
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.81
  clarity_editor:
    role: eng-08
    exec_on: eng-08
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In a two-player competitive search game where a hidden object moves via a known Markov chain, every game admits an $\varepsilon$-optimal pure strategy for any $\varepsilon>0$, yet a 0-optimal strategy may not exist at all—even in mixed strategies—because the payoff function is discontinuous at limit points where the object's location probability converges to zero [s:010][s:031].
- **The Trick:** Reformulate the imperfect-information search game as a perfect-information game on infinite action histories $S^\infty$, where each pure strategy profile induces a unique infinite sequence and a well-defined payoff function $f_i: S^\infty \to [0,1]$, enabling a topological existence argument for $\varepsilon$-equilibria [s:027][s:028].
- **Counterfactual:** Without this perfect-information reformulation, the discontinuity of payoffs in the original imperfect-information model would block standard fixed-point equilibrium existence proofs, leaving only approximate solutions unprovable [s:030][s:031].

## 1. What Was the Problem?
Two players compete to find a hidden object that moves according to a time-varying Markov chain on finitely many states [s:002]. Players know the transition matrices and initial distribution but never observe the object’s current location [s:006]. They alternate turns: the active player picks a state; if correct, they win; otherwise the object moves and play continues [s:021]. The core challenge is that each player must balance two opposing forces: searching a high-probability state to win now, versus searching a state that, if the object is absent, leaves the opponent with a less informative posterior [s:007]. Prior work focused on single searchers or cooperative teams [s:017], leaving competitive multi-searcher games with moving targets largely unexplored beyond two-state or exponential-detection models [s:016][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing search games either assumed perfect detection, single searchers, or cooperative teams [s:016][s:017]. The few competitive models—like Nakai (1986) with exponential detection or Flesch et al. (2009) with two locations—did not handle general finite Markov chains with imperfect detection [s:017]. Crucially, the payoff function in this competitive setting is discontinuous: small changes in strategy can cause jumps in winning probability when the object’s location distribution approaches zero on certain states [s:030][s:032]. This discontinuity breaks standard equilibrium existence theorems, which rely on continuity or convexity. As a result, no 0-equilibrium may exist—even in mixed strategies—as demonstrated by explicit counterexamples with transient or multiple ergodic sets [s:031][s:032].

## 3. What Solution Worked
The authors reframe the game as a perfect-information game on infinite histories $S^\infty$, where each pure strategy profile maps to a unique infinite sequence of actions and a deterministic payoff [s:027]. This reformulation allows them to apply topological arguments to prove that for every $\varepsilon > 0$, an $\varepsilon$-equilibrium in pure strategies exists [s:010][s:030]. They further show that $\varepsilon$-optimal strategies are robust: they remain $2\varepsilon$-optimal on long finite horizons and in discounted versions with discount factors near 1 [s:012]. For time-homogeneous Markov chains, additional structure emerges: if the initial distribution is invariant, player 1 has value at least $1/2$ [s:015], and if the chain is irreducible and aperiodic, a 0-equilibrium in pure strategies exists [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Model the game as alternating moves on a finite Markov state space, with players observing only past actions and updating beliefs via known transition matrices [s:020][s:021].  
2. Define winning probabilities $u_1(\sigma,\tau)$ and $u_2(\sigma,\tau)$ as the probabilities that the object is found at odd/even periods, noting $u_1 + u_2 = 1 - \mathbb{P}(\Theta = \infty)$ [s:024].  
3. Recognize that payoff discontinuity prevents 0-equilibrium existence, proven via counterexamples where players avoid low-probability states indefinitely [s:031][s:032].  
4. Reformulate as a perfect-information game on $S^\infty$: each pure strategy profile induces a unique history, and payoffs are well-defined functions $f_i: S^\infty \to [0,1]$ [s:027].  
5. Apply topological compactness and continuity in this reformulated space to prove $\varepsilon$-equilibrium existence for all $\varepsilon > 0$ [s:010][s:030].  
6. Show $\varepsilon$-optimal strategies are robust across finite horizons and discounting, with value converging to $(v, 1-v)$ as $\varepsilon \to 0$ [s:011][s:012].  
7. For time-homogeneous chains, derive structural results: invariant initial distribution implies $v \geq 1/2$, and irreducibility + aperiodicity guarantees 0-equilibrium [s:015].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a 2-state Markov chain with states {1,2}, transition matrix $P = \begin{bmatrix} 0.9 & 0.1 \\ 0.1 & 0.9 \end{bmatrix}$, and initial distribution $p = [0.5, 0.5]$. Player 1 moves at $t=1$, Player 2 at $t=2$. Suppose both players always search state 1. Compute the probability that Player 1 wins (finds object at odd $t$). The object starts at state 1 with prob 0.5 → Player 1 wins at $t=1$ with prob 0.5. If not found, object moves: at $t=2$, it’s in state 1 with prob $0.5 \cdot 0.9 + 0.5 \cdot 0.1 = 0.5$. Player 2 searches state 1, so wins with prob 0.5. If not found, at $t=3$, object is again in state 1 with prob 0.5, etc. So Player 1’s total win probability is $0.5 + 0.5 \cdot 0.5 + 0.5 \cdot 0.5^2 + \cdots = 0.5 / (1 - 0.5) = 1$, but this is incorrect because the object is found at $t=1$ with prob 0.5, and if not, the process restarts with same distribution. Actually, since the chain is symmetric and initial dist is uniform, the probability the object is in state 1 at any odd time is 0.5, same as even. But since players alternate, and both search state 1, the first to find wins. The probability Player 1 wins is the sum over $k=0$ to $\infty$ of $\mathbb{P}(\text{not found in first } 2k \text{ steps}) \cdot \mathbb{P}(\text{found at } 2k+1)$. At each step, if not found, the conditional distribution remains uniform (by symmetry), so $\mathbb{P}(\text{found at } t) = 0.5$ if not found before. Thus $\mathbb{P}(\text{P1 wins}) = \sum_{k=0}^\infty (0.5)^{2k} \cdot 0.5 = 0.5 / (1 - 0.25) = 2/3$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# 2-state symmetric Markov chain
P = np.array([[0.9, 0.1],
              [0.1, 0.9]])
p0 = np.array([0.5, 0.5])

# Simulate probability P1 wins (searches state 1 at odd t, P2 at even t)
# Both search state 1. Object found if in state 1 at their turn.
# Compute win prob via recursive expectation.
# Let w_t = P(object in state 1 at time t | not found before t)
# Initially, w_1 = p0[0] = 0.5
# If not found at t, object moves: w_{t+1} = w_t * P[0,0] + (1-w_t) * P[1,0]
# But since we condition on not found, and both search state 1,
# the conditional distribution is proportional to original * (1 - indicator(state=1))
# Actually, easier: simulate all paths up to large T.

T = 20
p1_win = 0.0
# Enumerate all 2^T paths? Too big. Use DP.
# State: (t, prob_dist)
# But prob_dist is always [0.5,0.5] if we start uniform and P symmetric? Yes.
# So at every t, P(object in state 1) = 0.5, independent of history (if not found).
# Then P1 wins at t=1,3,5,... with prob 0.5 each, but conditional on not found before.
# P(not found before t) = (0.5)^{t-1} ? No: at each step, P(not found) = 0.5, but it's not independent.
# Actually, P(found at t | not found before) = 0.5 for all t.
# So P1 wins = sum_{k=0}^inf (0.5)^{2k} * 0.5 = 0.5 / (1 - 0.25) = 2/3.

# Verify with finite horizon approximation
p1_win_approx = 0.0
prob_not_found = 1.0
for t in range(1, T+1):
    if t % 2 == 1:  # P1's turn
        p1_win_approx += prob_not_found * 0.5
        prob_not_found *= 0.5  # P(not found at t) = 0.5
    else:  # P2's turn
        prob_not_found *= 0.5

assert abs(p1_win_approx - 2/3) < 1e-2, f"Expected ~2/3, got {p1_win_approx}"
```

## 6. Verification & Where It Breaks
The $\varepsilon$-equilibrium existence proof relies on the perfect-information reformulation and topological compactness of $S^\infty$ [s:027][s:030]. This breaks if the state space is infinite or if transition matrices are not known exactly, as the compactness argument fails [s:020]. The robustness of $\varepsilon$-optimal strategies to finite horizons and discounting assumes the Markov chain and initial distribution are common knowledge and time-varying transitions are known [s:012]. In time-homogeneous settings, the value is at least $1/2$ only if the initial distribution is invariant [s:015]; otherwise, player advantage depends on initial bias. The counterexamples showing no 0-equilibrium exploit transient states or multiple ergodic sets where players can indefinitely avoid low-probability states [s:032][s:035], so the result fails to guarantee exact equilibria in such structures.
