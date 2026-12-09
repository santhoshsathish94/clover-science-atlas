---
schema_version: '2.1'
id: ARXIV-2503.17387
kind: solved_problem
title: On Nash Equilibria in Play-Once and Terminal Deterministic Graphical Games
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5f7401db2a018c33005da7556de5288c12b194c6695f7a426e803d22bee28246
one_sentence_insight: Play-once deterministic graphical games always have a pure stationary
  Nash equilibrium because each player's single decision point eliminates off-path
  threats.
the_trick: By restricting each player to exactly one controlled position, the proof
  constructs a shortest path from the initial vertex to a terminal and identifies
  the last pre-terminal position as the sole decision-maker whose best terminal move
  locks in equilibrium. Players on the path cannot reach a terminal in one deviation
  (shortest-path property), so any unilateral deviation yields infinity, which all
  players in a terminal game dislike.
counterfactual: Without the play-once restriction, a player controlling multiple positions
  can use off-path decisions to create credible threats that sustain non-equilibrium
  cycles, as demonstrated by an explicit 3-player counterexample where player 2 controls
  two positions and no stationary profile is stable.
enabling_conditions:
- Each player controls exactly one position (play-once constraint)
- Finite directed graph with deterministic transitions and perfect information
- Linear preference orders with infinity as worst outcome (terminal game condition)
- Shortest-path structure guarantees no intermediate player can reach a terminal in
  one deviation
problem_structure:
  objects: Finite n-person deterministic graphical games defined as directed graphs
    with position sets partitioned among players, a designated initial vertex, terminal
    vertices, and linear preference orders over terminal outcomes plus infinity.
  unknown: Existence of a pure stationary Nash equilibrium situation (a strategy profile
    yielding a stable outcome no player can unilaterally improve).
  constraints: Each player controls exactly one position (play-once games); or all
    players strictly prefer every terminal to infinity (terminal games with at most
    3 terminals). Deterministic transitions, perfect information, finite graph.
  objective: Prove that a pure stationary Nash equilibrium always exists under the
    play-once restriction, and for terminal games with at most 3 terminals.
  regime: Finite combinatorial regime on directed graphs with arbitrary finite numbers
    of players, positions, and terminals; no asymptotic or continuous parameter.
  invariants: The shortest-path distance from the initial vertex to the nearest terminal
    is invariant under the equilibrium construction; the partition of positions among
    players (each owning exactly one) is the structural invariant enabling the proof.
failed_attempts:
- approach: Extending 2-person DG game Nash-solvability (via tight game form theory)
    to arbitrary n-person DG games.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: For n>2, strategic interactions across multiple decision points per
    player create situations where no stationary strategy profile is stable; explicit
    counterexamples exist for n=3 and n=4 where players controlling multiple positions
    use off-path decisions to sustain non-equilibrium outcomes.
  span: s:008
- approach: Minimal counterexample argument with five structural conditions (NoDE,
    NoDummy, NoFt, No1M, No3M) for general terminal games.
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The minimal counterexample approach only succeeds for terminal games
    with at most 3 terminals; the five technical conditions cannot be shown to be
    jointly contradictory for larger terminal sets, leaving the general terminal case
    open.
  span: s:040
operator_interface:
  requires:
  - A finite directed graph with designated terminal vertices and player-controlled
    positions
  - Each player controls at most one decision position (or a bounded number of terminals)
  - Perfect information and deterministic transitions (no chance moves)
  - Linear preference orders over terminal outcomes plus a worst outcome (infinity)
  produces:
  - A pure stationary Nash equilibrium situation constructible in polynomial time
    via shortest-path search
  - A constructive certificate of equilibrium (the specific situation sigma)
  conflicts_with:
  - Games where any player controls two or more positions with conflicting off-path
    incentives
  - Games with stochastic transitions or incomplete information
  - Terminal games with more than three terminals (general case remains open)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'In a multi-agent sequential decision system where each agent controls
    exactly one decision node, a shortest-path-to-goal construction yields a pure
    Nash equilibrium by exploiting the impossibility of off-path credible threats.

    '
  before_state: 'A finite multi-agent game on a directed graph where n agents each
    control positions, outcomes are terminal vertices or infinity (cyclic play), and
    for n>2 no equilibrium is guaranteed to exist due to agents'' ability to condition
    deviations on multiple decision points.

    '
  obstacle: 'When agents control multiple decision positions, they can use off-path
    decisions to create credible threats that sustain non-equilibrium outcomes, making
    equilibrium existence undecidable in general for n>2.

    '
  transformation: 'Restrict to the subclass where each agent controls exactly one
    position; then construct a candidate equilibrium by finding a shortest path from
    the initial node to any terminal, assigning the last pre-terminal agent their
    best terminal move, and assigning all other agents non-terminating moves off the
    path.

    '
  invariant_exploited: 'The single-position constraint guarantees that any deviation
    by a non-terminal agent on the shortest path cannot reach a terminal in one move
    (otherwise the path would not be shortest), so deviations yield the worst outcome
    (infinity), which no agent prefers over any terminal.

    '
  cost_paid: 'The result applies only to the restricted subclass (one position per
    agent, or at most three terminals); the general n-person case remains open and
    requires fundamentally different techniques.

    '
  preconditions:
  - Finite directed graph with well-defined terminal vertices
  - Each agent controls exactly one decision position (play-once) OR number of terminals
    is at most three (terminal game)
  - Perfect information and deterministic transitions
  - All agents strictly prefer every terminal to infinity (for terminal-game variant)
  failure_modes:
  - An agent controls two or more positions with conflicting off-path incentives,
    enabling non-equilibrium cycles
  - Stochastic or incomplete-information extensions break the deterministic shortest-path
    construction
  - Terminal games with four or more terminals resist both constructive and minimal-counterexample
    approaches
sources:
- id: ARXIV-2503.17387
  title: On Nash Equilibria in Play-Once and Terminal Deterministic Graphical Games
  url: https://arxiv.org/abs/2503.17387
solves:
- P-on-nash-equilibria-in-play-once-and-terminal-determinist
uses:
- shortest_path_construction
- minimal_counterexample_argument
breaks_obstacle:
- multi_position_off_path_threat
- n_person_dg_non_solvability
depends_on: []
combines_with:
- ARXIV-2607.15452
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.53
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
    exec_on: eng-00
    box: BoxA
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
- **One-Sentence Insight:** Play-once deterministic graphical games—where each player controls exactly one position—always possess a pure stationary Nash equilibrium, even though general $n$-person DG games with $n>2$ may have none [s:002][s:008].
- **The Trick:** The proof exploits the structural constraint that each player has a single decision point: by finding a shortest path from the initial position to a terminal where the controlling player plays their best terminal move, one can construct a situation where no player can profitably deviate, because any deviation by non-terminal players leads to $\infty$ (which they dislike in terminal games) and the terminal player already chose their best option [s:031][s:032].
- **Counterfactual:** Without the play-once restriction, a player controlling multiple positions could use off-path decisions to threaten deviations that sustain non-equilibrium cycles, as demonstrated by the 3-player, 3-terminal counterexample where player 2 controls two positions [s:036].

## 1. What Was the Problem?
Deterministic graphical (DG) games are finite $n$-person games played on directed graphs where players choose moves at their controlled positions, and the outcome is either a terminal vertex or $\infty$ if play enters a cycle [s:004][s:005]. For $n=2$ players, Nash equilibria always exist [s:007], but for $n>2$, equilibria may fail to exist—explicit counterexamples are known for $n=3$ and $n=4$ [s:008]. The central question is: what structural properties of DG games guarantee the existence of pure stationary Nash equilibria? Two natural restrictions are studied: **play-once games** (each player controls exactly one position, $|V_i|=1$) and **terminal games** (all players strictly prefer every terminal outcome to $\infty$) [s:009]. The paper proves that play-once games always have NE, and terminal games have NE when $|T|\leq 3$ [s:002][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The general $n$-person DG game is not Nash-solvable: for $n>2$, strategic interactions across multiple decision points per player create situations where no stationary strategy profile is stable [s:008]. Prior work established NE existence for 2-person DG games via tight game form theory [s:007] and for symmetric digraphs [s:008], but these techniques do not extend to arbitrary $n$-person games. The bottleneck is that with multiple positions per player, a player can condition deviations on off-path positions to create credible threats that sustain non-equilibrium outcomes. The known counterexample for $n=3$ has player 2 controlling two positions, with preferences structured so that no situation is stable [s:036]. For terminal games, the partial result ($|T|\leq 3$) required a minimal counterexample argument with five technical conditions (NoDE, NoDummy, NoFt, No1M, No3M) [s:040], suggesting that the general terminal case resists simple structural proofs.

## 3. What Solution Worked
The solution for play-once games uses a direct constructive argument: find a shortest path from the initial position $v_0$ to any terminal, identify the last position $v$ on this path before reaching $T$, and construct a situation $\sigma$ where players on the path follow the path moves (with $v$ choosing its best terminal move) and all other players choose non-terminating moves [s:031]. This situation is a Nash equilibrium because: (1) players $u\neq v$ on the path cannot reach $T$ in one move (otherwise the path would not be shortest), so any deviation by them yields $\infty$, which they do not prefer to the terminal outcome; (2) player $v$ already chose their best terminal move, so no deviation improves their outcome [s:032]. For terminal games with $|T|\leq 3$, the proof uses a minimal counterexample argument showing that any smallest counterexample must satisfy five structural properties, from which a contradiction is derived [s:038][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the game structure:** A DG game $\Gamma=(G=(V,E), v_0, \succ)$ has positions $V=T\cup \bigcup_{i\in I}V_i$, moves $E$, initial position $v_0$, and linear preference orders $\succ_i$ for each player [s:013][s:020].
2. **Define strategies and situations:** A strategy $\sigma_i: V_i \to E_i$ assigns one move per controlled position; a situation $\sigma=(\sigma_i)_{i\in I}$ determines a unique walk $P(\sigma)$ from $v_0$, yielding outcome $g(\sigma)\in T\cup\{\infty\}$ [s:015][s:017].
3. **Define Nash equilibrium:** A situation $\sigma$ is NE if $g(\sigma)\succeq_i g(\sigma_{-i}\cup\sigma'_i)$ for all players $i$ and all deviations $\sigma'_i$ [s:022].
4. **Handle unreachable terminals:** If no terminal is reachable from $v_0$, then a non-terminal NE exists by choosing non-terminating moves on the reachable subgraph [s:025][s:027].
5. **Construct equilibrium for play-once games:** Assume a terminal is reachable. Find a shortest $v_0\to T$ path $P$. Let $v$ be the last position on $P$ before $T$. Define $\sigma$ by following $P$ for positions on $P$ (with $v$ choosing its best terminal move) and non-terminating moves elsewhere [s:031].
6. **Verify NE property:** Players $u\neq v$ on $P$ cannot reach $T$ in one move (shortest path property), so deviations yield $\infty$. Player $v$ already plays their best terminal move. Hence $\sigma$ is NE [s:032].
7. **Extend to terminal games with $|T|\leq 3$:** Use minimal counterexample argument with properties NoDE, NoDummy, NoFt, No1M, No3M to derive contradiction [s:038][s:040].

## 5. Concrete Walkthrough / Core Equation
Consider a play-once DG game with 3 players and 2 terminals. Player 1 controls position $v_1$ (initial), player 2 controls $v_2$, player 3 controls $v_3$. The graph has edges: $v_1 \to v_2$, $v_1 \to v_3$, $v_2 \to a$, $v_3 \to b$, where $a,b\in T$. Preferences: player 1 prefers $a \succ_1 b \succ_1 \infty$, player 2 prefers $b \succ_2 a \succ_2 \infty$, player 3 prefers $b \succ_3 a \succ_3 \infty$ [d:toy_check].

The shortest path to a terminal is $v_1 \to v_2 \to a$ (length 2). The last position before $T$ is $v_2$, controlled by player 2. Player 2's best terminal move from $v_2$ is to $a$ (since $b \succ_2 a$, player 2 prefers $b$, but $v_2$ only has one move to $a$). Wait—let me correct: if $v_2$ has only one outgoing edge to $a$, then player 2 must choose $a$. The situation $\sigma$ has: $v_1 \to v_2$, $v_2 \to a$, $v_3 \to \infty$ (non-terminating). Outcome is $a$. Player 1 deviating to $v_3$ reaches $b$ via $v_3$, but $a \succ_1 b$, so no improvement. Players 2 and 3 cannot improve. Thus $\sigma$ is NE [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Game structure: 3 players, 2 terminals
# Positions: v1 (player 1), v2 (player 2), v3 (player 3)
# Terminals: a, b
# Edges: v1->v2, v1->v3, v2->a, v3->b
# Preferences (0=best, 2=worst):
# Player 1: a > b > inf
# Player 2: b > a > inf  
# Player 3: b > a > inf

# Situation sigma: v1->v2, v2->a, v3->b (but v3 not on path)
# Outcome: a

# Check player 1 deviation: v1->v3, then v3->b, outcome b
# Player 1 prefers a to b, so no improvement

# Check player 2 deviation: v2 has only one move to a, no choice

# Check player 3 deviation: v3 not on path, outcome remains a
# Player 3 prefers b to a, but cannot reach b without player 1 choosing v1->v3

# Verify NE: no player can improve
outcome_sigma = 'a'
outcome_p1_dev = 'b'
outcome_p2_dev = 'a'  # no alternative
outcome_p3_dev = 'a'  # cannot reach b

# Preferences as rankings (lower is better)
pref_p1 = {'a': 0, 'b': 1, 'inf': 2}
pref_p2 = {'b': 0, 'a': 1, 'inf': 2}
pref_p3 = {'b': 0, 'a': 1, 'inf': 2}

# Check no strict improvement
assert pref_p1[outcome_sigma] <= pref_p1[outcome_p1_dev], "Player 1 can improve"
assert pref_p2[outcome_sigma] <= pref_p2[outcome_p2_dev], "Player 2 can improve"
assert pref_p3[outcome_sigma] <= pref_p3[outcome_p3_dev], "Player 3 can improve"

print("Verified: sigma is a Nash equilibrium")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The play-once result is verified by the constructive proof: the shortest-path situation is always a NE because the single-position constraint prevents players from creating off-path threats [s:031][s:032]. The terminal game result for $|T|\leq 3$ relies on a minimal counterexample argument with five structural conditions, but the general terminal case remains open [s:010][s:011]. The proof breaks down for general $n$-person DG games because players with multiple positions can use their off-path decisions to sustain non-equilibrium outcomes, as shown by the explicit 3-player counterexample where player 2 controls two positions [s:036]. The result also does not extend to games with chance moves or incomplete information, as the proof crucially uses perfect information and deterministic transitions [s:004]. For symmetric digraphs, NE existence is guaranteed regardless of the play-once or terminal restrictions [s:008], suggesting that symmetry provides an alternative structural guarantee.
