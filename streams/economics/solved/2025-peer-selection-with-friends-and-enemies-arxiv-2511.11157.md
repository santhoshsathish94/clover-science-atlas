---
schema_version: '2.1'
id: ARXIV-2511.11157
kind: solved_problem
title: Peer Selection with Friends and Enemies
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f93bdbefb830047c3d5056d8f72e7f5c478fefa58f8a4c311c63fd416df8785d
one_sentence_insight: Routing all selection probability through agents' impartial
  neighbors—those with no stake in the outcome—makes truthful reporting a dominant
  strategy and guarantees efficiency.
the_trick: Define each agent's selection probability to depend exclusively on reports
  cast by that agent's impartial neighbors, so no agent's own report can influence
  her own probability or any friend's or enemy's probability. This structural isolation
  of each agent's report from all socially relevant outcomes is exactly what dominant-strategy
  incentive compatibility demands, and the Intersection Condition (every pair of agents
  shares at least one common impartial neighbor) then ensures that non-needy agents
  are always filtered out, concentrating probability on the needy.
counterfactual: Without the impartiality filter, any agent could manipulate outcomes
  by misreporting neediness of friends or enemies, destroying incentive compatibility.
  Even in the simpler setting without social preferences, no deterministic efficient
  DSIC mechanism exists, so adding friendship and enmity externalities makes the impossibility
  strictly worse.
enabling_conditions:
- Planner knows each agent's bilateral impartiality network I_i for all agents
- 'Intersection Condition I holds: I_i ∩ I_j ≠ ∅ for every pair of agents i, j'
- Agents report a binary characteristic (needy vs. not needy) that only they observe
- 'Lexicographic social preferences: self > friends > impartial > enemies'
problem_structure:
  objects: A finite set V of n agents, each with a privately observed binary type
    (needy or not), a bilateral social network partitioning every other agent into
    friend, enemy, or impartial, and a planner-designed probabilistic selection mechanism
    mapping reported type profiles to a probability distribution over agents.
  unknown: 'A selection mechanism g: M → Δ(V) that is simultaneously dominant-strategy
    incentive compatible and efficient (all probability mass on needy agents whenever
    at least one exists).'
  constraints: '["DSIC: for every agent j, g_j must be independent of j''s own report
    m_j, and for every friend or enemy i of j, g_i must also be independent of m_j.",
    ''Validity: probabilities must sum to at most 1 for every report profile.'', ''Efficiency:
    g_j = 0 for all non-needy agents j whenever the needy set N is nonempty.'', ''The
    planner may or may not know the full bilateral friendship/enemy/impartiality network.'']'
  objective: Construct a probabilistic mechanism that is simultaneously DSIC and efficient,
    or prove impossibility and characterize the best achievable approximation under
    each information regime.
  regime: Finite-agent combinatorial mechanism design with social preferences; no
    asymptotic or large-market regime—the problem is structural and holds for any
    n ≥ 2.
  invariants: Each agent's own report never enters the computation of her own selection
    probability; the selection probability of any agent depends only on reports from
    a disjoint set of impartial neighbors; probabilities always sum to at most 1 regardless
    of the report profile.
failed_attempts:
- approach: Deterministic efficient DSIC mechanism (Holzman-Moulin framework)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Holzman and Moulin proved that no deterministic mechanism can simultaneously
    satisfy efficiency and dominant-strategy incentive compatibility in the peer selection
    problem, even without social preferences; adding friendship and enmity externalities
    only deepens the impossibility because agents can now manipulate outcomes for
    others in addition to themselves.
  span: s:007
- approach: Approximately efficient stochastic mechanisms (Alon et al. framework)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Alon et al. showed the same impossibility for selecting k individuals
    and constructed only approximately efficient stochastic mechanisms; these mechanisms
    assumed agents care only about their own selection probability, so they cannot
    handle lexicographic social preferences where agents also evaluate friends' and
    enemies' probabilities.
  span: s:010
- approach: Any efficient DSIC mechanism with no network knowledge
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: When the planner does not know any bilateral relationships among
    agents, no efficient DSIC mechanism exists at all; the planner must fall back
    to random dictatorships or duples, which are DSIC but only second-best in efficiency.
  span: s:008
operator_interface:
  requires:
  - A bilateral relationship graph over agents partitioning each agent's neighbors
    into self-interested (friend/enemy) and impartial categories
  - Each agent reports a private binary type observable only to agents, not to the
    planner
  - Intersection Condition I (or E(k) for enemy-based variant) holds on the impartial
    (or enemy) neighbor sets
  produces:
  - A DSIC probabilistic selection mechanism whose output probability for each agent
    depends only on reports of that agent's impartial neighbors
  - Efficiency guarantee (all probability mass on qualifying agents) when the intersection
    condition is satisfied
  conflicts_with:
  - When the planner has zero knowledge of bilateral relationships, no efficient DSIC
    mechanism exists
  - When the intersection condition fails, probability mass leaks to non-qualifying
    agents
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Route all selection probability through a designated neutral subset
    of each agent''s neighbors—those with zero stake in the outcome—so that every
    agent''s self-report is structurally irrelevant to her own and to any socially
    connected agent''s outcome probability, thereby achieving incentive compatibility
    without sacrificing efficiency.

    '
  before_state: 'A set of agents with private binary types, a bilateral relationship
    graph encoding self-interested (ally/adversary) and neutral (impartial) edges,
    and a planner who must select one agent based on the unobservable types while
    satisfying incentive compatibility and efficiency.

    '
  obstacle: 'Each agent''s report simultaneously influences her own selection probability
    and the probabilities of her allies and adversaries, creating a two-sided manipulation
    channel (boost self, boost allies, suppress adversaries) that defeats any deterministic
    or naive stochastic mechanism; the classical impossibility for deterministic efficient
    DSIC mechanisms is already established even without these social externalities.

    '
  transformation: 'Define a mechanism where agent i''s selection probability is a
    function solely of the reports cast by i''s impartial neighbors (those with no
    friend/enemy tie to i). Because agent i is never impartial to herself, her own
    report cannot enter the function computing her own probability; because any ally
    or enemy j of i is not in i''s impartial set, j''s report cannot enter i''s probability
    either. The probability is distributed uniformly over the set of agents receiving
    unanimous positive votes from i''s impartial neighbors.

    '
  invariant_exploited: 'The structural asymmetry that an agent is never impartial
    to herself (j ∉ I_j) guarantees self-report irrelevance, while the disjointness
    of impartial and self-interested relation types guarantees cross-agent report
    irrelevance—both are exact, not approximate.

    '
  cost_paid: 'Efficiency requires the Intersection Condition (every pair of agents
    shares at least one common impartial neighbor), a structural constraint on the
    relationship graph that may fail in sparse or polarized networks; when the condition
    fails, probability mass leaks to non-qualifying agents, degrading efficiency to
    an approximation ratio bounded by the fraction of agents whose impartial neighborhoods
    fail to jointly screen out non-qualifiers.

    '
  preconditions:
  - The planner must observe the full impartial-neighbor set I_i for every agent i
    (or the enemy sets for the enemy-based variant)
  - Agents must report their private types truthfully or be deterred from misreporting
    by the mechanism's DSIC property
  - The relationship graph must satisfy Intersection Condition I (or E(k) for the
    enemy-based variant) to guarantee efficiency
  failure_modes:
  - When the intersection condition fails, the mechanism remains DSIC but loses efficiency—non-qualifying
    agents receive positive probability
  - When the planner has no knowledge of bilateral relationships, no efficient DSIC
    mechanism exists at all; the operator cannot be instantiated
  - Under structural balance (enemy-of-enemy-is-friend), the necessary and sufficient
    condition for existence may fail, collapsing the mechanism entirely
sources:
- id: ARXIV-2511.11157
  title: Peer Selection with Friends and Enemies
  url: https://arxiv.org/abs/2511.11157
solves:
- P-peer-selection-with-friends-and-enemies
uses:
- intersection_condition_on_neighbor_sets
- impartial_neighbor_routing
- lexicographic_preference_decomposition
breaks_obstacle:
- deterministic_impossibility_with_social_externalities
- self_report_incentive_leakage
depends_on: []
combines_with:
- ARXIV-2510.20606
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 58.77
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When agents care about *who* gets selected (friends vs. enemies), a planner can still build a truthful, efficient selection mechanism by routing all selection probability through agents' *impartial* neighbors—those who have no stake in the outcome and therefore cannot be bribed by their own strategic incentives [s:002][s:026].
- **The Trick:** Define a mechanism $g^1$ where each agent's selection probability depends *only* on votes cast by their impartial neighbors, making every agent's own report irrelevant to their own probability and to any friend/enemy's probability, which is exactly what DSIC requires [s:029][s:035].
- **Counterfactual:** Without the impartiality filter, any agent could manipulate outcomes by misreporting neediness of friends or enemies, destroying incentive compatibility; the prior deterministic framework (Holzman-Moulin-Alon) already had impossibility, and adding friendship/enmity externalities makes it strictly worse [s:007][s:013].

## 1. What Was the Problem?

A planner must select one agent from $n$ agents based on a binary characteristic (e.g., "needy" vs. "not needy") that the planner cannot observe but all agents can [s:004][s:005]. The planner wants a dominant strategy incentive compatible (DSIC) mechanism that is also *efficient*—meaning whenever at least one needy agent exists, only needy agents are selected [s:007][s:023]. The complication is that agents have social preferences: each agent most prefers being selected herself, then prefers a friend being selected, then an impartial agent, and least prefers an enemy being selected [s:002][s:020]. This means incentive compatibility must prevent agents from manipulating not only their own selection probability but also the probabilities of their friends and enemies [s:006]. The planner may or may not know the bilateral friendship/enemy/impartiality network among agents [s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The classical peer selection literature (Holzman-Moulin, Alon et al.) assumed agents only care about whether they are selected—no externalities from who else is chosen [s:013]. Even in that simpler setting, Holzman and Moulin proved that *no deterministic* efficient DSIC mechanism exists [s:007][s:010]. Alon et al. showed the same impossibility for selecting $k$ individuals and constructed only *approximately* efficient stochastic mechanisms [s:010]. The bottleneck deepens here because agents now have lexicographic preferences: they first check their own probability, then evaluate the weighted sum of friends' minus enemies' probabilities [s:019][s:020]. This means a mechanism must simultaneously prevent an agent from boosting her own probability *and* from boosting or suppressing her friends' or enemies' probabilities through misreporting [s:006]. When the planner does not know the bilateral relationships at all, no efficient DSIC mechanism exists—period [s:008].

## 3. What Solution Worked

The paper constructs three distinct probabilistic mechanisms depending on what network information the planner possesses [s:024]. **Mechanism $g^1$ (impartial-based):** Each agent $i$ is assigned positive probability only if *all* of $i$'s impartial neighbors vote positively (i.e., report $i$ as needy), and the probability is $1/|\pv(\bm{m}_{I_i})|$ where $\pv(\bm{m}_{I_i})$ is the set of agents receiving positive votes from all of $i$'s impartial neighbors [s:029][s:030]. Under the **Intersection Condition I** ($I_i \cap I_j \neq \emptyset$ for all pairs $i,j$), this mechanism is valid, DSIC, and efficient [s:031]. **Mechanism $g^{2,k}$ (enemy-based with sink):** Uses a distinguished agent $k$ as a "sink" and routes selection through common enemies of $k$, requiring **Intersection Condition E(k)** ($E_i \cap E_j \cap E_k \neq \emptyset$ for all $i,j \in V\setminus\{k\}$) [s:039][s:042]. When the planner knows nothing about the network, the paper shows random dictatorships and duples are DSIC but not efficient, and compares their relative efficiency [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Identify the DSIC constraint:** For any agent $j$, the mechanism's output $g_j(\bm{m})$ must be independent of $j$'s own report $m_j$, and for any agent $i$ who is not impartial to $j$, $g_i(\bm{m})$ must also be independent of $j$'s report [s:035].
2. **Route through impartial neighbors:** Mechanism $g^1$ makes $g^1_i(\bm{m})$ depend only on $\bm{m}_{I_i}$—the reports of $i$'s impartial neighbors [s:029][s:035]. Since $j \notin I_j$ (an agent is never impartial to herself), agent $j$'s report cannot affect $g^1_j$ [s:035].
3. **Block cross-agent manipulation:** For any agent $i$ who is *not* impartial to $j$ (i.e., $i$ is a friend or enemy of $j$), the set $\bm{m}_{I_i}$ does not include $j$'s report, so $g^1_i$ is also immune to $j$'s manipulation [s:035].
4. **Ensure validity (probabilities sum to $\leq 1$):** The proof constructs an auxiliary $q_i(\bm{m})$ based on *all* impartial neighbors (not just $i$'s), shows $\pv(\bm{m}) \subseteq \pv(\bm{m}_{I_i})$, hence $g^1_i \leq q_i$, and $\sum_i q_i = 1$ [s:032][s:034].
5. **Ensure efficiency under Intersection Condition I:** When $I_i \cap I_j \neq \emptyset$ for all pairs, any non-needy agent $j$ receives a negative vote from some $k \in I_i \cap I_j$, so $j \notin \pv(\bm{m}_{I_i})$ and $g^1_j = 0$; all needy agents get equal probability $1/z$ where $z = |N|$ [s:036][s:037].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with $V = \{1, 2, 3\}$ where agent 1 is needy ($N = \{1\}$), and the impartiality network is: $I_1 = \{2, 3\}$, $I_2 = \{1, 3\}$, $I_3 = \{1, 2\}$ [d:toy_check]. This satisfies Intersection Condition I since every pair shares at least one common impartial agent. Under truthful reporting, agent 1 receives positive votes from all impartial neighbors of agents 1 and 2, while agent 2 receives a negative vote from agent 1 (since 1 is needy and 2 is not—wait, actually agents report *who is needy*, so agent 2 reports $m_2 = \{1\}$, meaning agent 2 gives a positive vote to agent 1 and a negative vote to agents 2 and 3) [d:toy_check]. Let's trace $g^1$: For agent 1, $\pv(\bm{m}_{I_1})$ = agents receiving positive votes from both agents in $I_1 = \{2, 3\}$. Agent 2 reports $\{1\}$ (positive on 1, negative on 2,3), agent 3 reports $\{1\}$ (positive on 1, negative on 2,3). So both 2 and 3 vote positively on 1 only. Thus $\pv(\bm{m}_{I_1}) = \{1\}$, giving $g^1_1 = 1/1 = 1$ [d:toy_check]. For agent 2, $I_2 = \{1, 3\}$: agent 1 reports $\{1\}$ (negative on 2), so agent 2 gets a negative vote from agent 1, hence $g^1_2 = 0$ [d:toy_check]. Similarly $g^1_3 = 0$ [d:toy_check]. Efficiency is achieved: all probability mass goes to the needy agent.

```python
# [d:toy_check]
import numpy as np

# Toy example: V = {1,2,3}, N = {1} (agent 1 is needy)
# Impartiality: I_1={2,3}, I_2={1,3}, I_3={1,2}
# Check Intersection Condition I: I_i ∩ I_j ≠ ∅ for all i≠j
I = {1: {2, 3}, 2: {1, 3}, 3: {1, 2}}
for i in [1, 2, 3]:
    for j in [1, 2, 3]:
        if i != j:
            assert I[i] & I[j] != set(), f"Intersection Condition I fails for {i},{j}"

# Truthful reports: each agent reports the set of needy agents
N = {1}  # only agent 1 is needy
m = {i: N for i in [1, 2, 3]}  # everyone truthfully reports N

# Compute pv(m_{I_i}) for each agent i
def compute_pv(m, I_i):
    """Agents receiving positive votes from ALL agents in I_i."""
    candidates = set(m.keys())
    # Fix: iterate over a static list, not the set being modified
    for j in list(candidates):
        for reporter in I_i:
            if j not in m[reporter]:  # reporter gives negative vote to j
                candidates.discard(j)
                break
    return candidates

g1 = {}
for i in [1, 2, 3]:
    pv = compute_pv(m, I[i])
    if i in pv:
        g1[i] = 1.0 / len(pv)
    else:
        g1[i] = 0.0

# Verify: agent 1 (needy) gets probability 1, others get 0
assert g1[1] == 1.0, f"Expected g1[1]=1.0, got {g1[1]}"
assert g1[2] == 0.0, f"Expected g1[2]=0.0, got {g1[2]}"
assert g1[3] == 0.0, f"Expected g1[3]=0.0, got {g1[3]}"
assert sum(g1.values()) <= 1.0, "Validity violated"
print("All assertions passed. Efficiency achieved: needy agent selected with prob 1.")
```

## 6. Verification & Where It Breaks

**When it works:** The $g^1$ mechanism is valid and DSIC unconditionally (whenever the planner knows $I_i$ for all agents), but efficiency requires the Intersection Condition I: every pair of agents must share at least one common impartial neighbor [s:031]. The paper's own counterexample shows failure without this condition: with $V=\{1,2,3\}$, $I_1=\{2\}$, $I_2=\{1\}$, $I_3=\emptyset$, and $N=\{1\}$, agent 1 (needy) gets only $g^1_1 = 1/3$ instead of 1, violating efficiency [s:037]. The enemy-based mechanism $g^{2,k}$ requires the stronger Intersection Condition E(k): for all $i,j \in V\setminus\{k\}$, $E_i \cap E_j \cap E_k \neq \emptyset$, which forces $E_k$ to contain at least three agents [s:039][s:042]. **Where it breaks entirely:** When the planner does not know *any* bilateral relationships, no efficient DSIC mechanism exists [s:008]. The paper then falls back to random dictatorships and duples, which are DSIC but only second-best in efficiency [s:008]. Under structural balance (enemy of enemy is friend, friend of enemy is enemy), the paper provides a necessary and sufficient condition for existence of an efficient DSIC mechanism [s:009].
