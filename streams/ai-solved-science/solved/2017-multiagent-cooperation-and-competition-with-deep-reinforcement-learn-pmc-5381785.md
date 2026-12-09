---
schema_version: '2.1'
id: PMC-5381785
kind: solved_problem
title: Multiagent cooperation and competition with deep reinforcement learning
year: 2017
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 238f3aa9d2c8a7e62168008d42e259eab895fab9521d97f119485b4b40c3c08d
raw_observation:
  what_was_getting_in_the_way: When two agents learn at the same time, each one's value function depends
    on the other's ever-changing policy, so the learning target is a moving bullseye that standard Q-learning
    convergence proofs cannot handle [s:005]. Prior work either stayed in tiny grid-worlds or assumed
    agents already had hand-crafted abstract features, sidestepping the real perceptual complexity [s:007].
  what_changed: The authors gave each agent its own independent DQN processing raw 84×84 pixel input from
    a shared Pong environment, with no communication, no shared weights, and no centralized critic—just
    two agents independently maximizing their own reward signals [s:015][s:017]. The critical lever was
    a tunable reward parameter ρ swept from +1 (zero-sum competition) to −1 (pure cooperation) [s:019].
  what_moved: Average paddle-bounces per point increased dramatically under cooperative rewards (ρ = −1)
    versus competitive rewards (ρ = 1), and agents learned to avoid serving the ball entirely when scoring
    yielded no positive reward [s:033][s:042].
one_sentence_insight: Independent DQNs on raw pixels with a tunable reward matrix are sufficient to produce
  emergent cooperation or competition in a high-dimensional visual environment without any explicit coordination
  mechanism.
the_trick: The reward for scoring (ρ) is swept continuously from +1 (zero-sum competition) to −1 (pure
  cooperation), revealing a behavioral phase transition where agents shift from aggressive angled shots
  to horizontal passing strategies [s:019][s:041]. By keeping the penalty for conceding fixed at −1 while
  varying only the scoring reward, the authors could smoothly interpolate between fully competitive and
  fully cooperative tasks within the same game, isolating the reward structure as the sole driver of emergent
  behavior [s:018][s:020].
counterfactual: Without the reward manipulation, one would only observe competitive behavior; without
  independent DQNs on raw pixels, the multiagent setting would remain confined to toy grid-worlds with
  abstract state representations [s:007][s:006].
enabling_conditions:
- Each agent runs an independent DQN with replay memory for decorrelation and a separate target network
  for stability, mapping raw 84×84 pixel input to Q-values over four discrete actions [s:012][s:013][s:017].
- Rewards are normalized across schemes so the sum of absolute values remains equal, ensuring fair comparison
  between competitive and cooperative regimes [s:022].
- Exploration rate is annealed from 1.0 to 0.05 over the first million steps, allowing initial broad exploration
  before converging to exploitation [s:021].
- The environment (Pong) provides a shared visual space where both agents' actions jointly determine state
  transitions, creating the interdependence needed for emergent coordination [s:015].
problem_structure:
  objects: Two autonomous agents, each running an independent Deep Q-Network that maps raw 84×84 pixel
    observations to Q-values over four discrete actions (up, down, still, fire), operating in a shared
    Pong environment with a tunable reward parameter ρ.
  unknown: The emergent behavioral strategies (paddle-bounce patterns, wall-bounce patterns, serving time)
    that arise from independent decentralized learning under varying reward schemes, and whether cooperation
    or competition can be induced purely through reward shaping.
  constraints: No inter-agent communication, no shared parameters, no centralized critic; each agent's
    learning target is non-stationary because the other agent's policy changes during training; Q-learning
    convergence with non-linear function approximators in multiagent settings has no theoretical guarantee
    [s:005][s:013][s:015].
  objective: Maximize each agent's own discounted reward signal independently, while the experimental
    objective is to observe and characterize the behavioral transition from competition to cooperation
    as ρ varies from +1 to −1.
  regime: High-dimensional visual environment (raw pixel input, 84×84 resolution) with continuous training
    over 50 epochs of 250,000 time steps each; two-agent symmetric setting with discrete actions.
  invariants: The penalty for conceding is fixed at −1 across all reward schemes; the sum of absolute
    reward values is normalized to be equal across schemes; the game environment (Pong physics, ball dynamics,
    paddle constraints) remains constant throughout all experiments.
failed_attempts:
- approach: Tabular Q-learning in small discrete state spaces (grid-worlds)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior multiagent reinforcement learning work was largely restricted to simple grid worlds
    or agents already equipped with high-level perception, leaving open whether decentralized learning
    could produce coordinated behavior in complex visual settings [s:007].
  span: s:007
- approach: Standard Q-learning convergence applied to multiagent settings without addressing non-stationarity
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Standard Q-learning convergence proofs assume fixed environment dynamics, but in the
    multiagent case, state transitions and rewards depend on the joint action of all agents, making each
    agent's learning target an ever-moving object [s:005].
  span: s:005
- approach: Multiagent learning with hand-crafted abstract features bypassing perceptual complexity
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work assumed agents already had access to abstract, hand-crafted features that
    sidestepped the perceptual complexity, with no demonstrations of multiagent DQN learning in high-dimensional
    visual environments where agents must process raw pixels and simultaneously adapt to each other's
    strategies [s:007][s:011][s:006].
  span: s:011
operator_interface:
  requires:
  - A shared environment where multiple agents' actions jointly determine state transitions and rewards
  - Each agent has its own independent learnable policy parameterized by a function approximator
  - A tunable reward scheme that can be parametrized along a cooperation-competition axis
  - Raw or high-dimensional observations available as agent input (no hand-crafted features required)
  produces:
  - Emergent cooperative or competitive behavioral regimes controlled by a single scalar reward parameter
  - Measurable behavioral phase transition (e.g., strategy shift) as the reward parameter is swept
  - Stable learned policies per agent despite non-stationary joint environment
  conflicts_with:
  - Asymmetric agent capabilities where one agent's action space or observation space is fundamentally
    different
  - More than two agents without additional coordination structure (coordination failures emerge)
  - Environments where the non-stationarity is too severe for replay-memory and target-network stabilization
    patches
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Parametrizing a scalar reward coefficient ρ across a shared environment and letting
    N independent function-approximating learners each maximize their own ρ-conditioned reward signal
    produces emergent behavioral phase transitions from competitive to cooperative regimes without any
    explicit coordination mechanism.

    '
  before_state: 'Multiple independent agents, each with its own learnable policy, operating in a shared
    environment where joint actions determine transitions and rewards. Each agent''s effective environment
    is non-stationary because other agents'' policies are simultaneously changing.

    '
  obstacle: 'The joint-action dependence of each agent''s value function creates a non-stationary, ever-moving
    learning target that breaks convergence guarantees for standard single-agent reinforcement learning,
    and prior work was confined to small discrete state spaces or hand-crafted abstract features.

    '
  transformation: '(1) Assign each agent an independent DQN mapping raw high-dimensional observations
    to action-value estimates, stabilized by replay memory and a separate target network. (2) Introduce
    a tunable scalar ρ in the reward matrix that continuously interpolates between zero-sum competition
    (ρ = +1) and pure cooperation (ρ = −1). (3) Sweep ρ and observe that independent learning alone produces
    a behavioral phase transition—aggressive adversarial strategies at high ρ, sustained cooperative strategies
    at low ρ—with no communication, shared parameters, or centralized critic.

    '
  invariant_exploited: 'The reward structure is the sole coupling channel between agents; by making it
    a continuous scalar parameter, the entire strategic landscape of the multiagent interaction is controlled
    by a single degree of freedom, allowing a clean sweep from one behavioral regime to another without
    modifying the learning algorithm or architecture.

    '
  cost_paid: 'No convergence guarantee exists for Q-learning with nonlinear function approximation in
    non-stationary multiagent settings; replay memory and target networks are engineering stabilizers,
    not theoretical fixes. The transition is not guaranteed at all intermediate ρ values (some seeds fail
    to reach cooperative strategies). The method scales only to symmetric, two-agent settings without
    additional coordination mechanisms.

    '
  preconditions:
  - Agents are symmetric (same architecture, same action space, same observation space)
  - The environment provides a shared reward signal that can be reparametrized by a single scalar
  - A function approximator with stabilization mechanisms (replay buffer, target network) is available
    for each agent
  - The number of agents is small enough that independent learning does not diverge catastrophically
  failure_modes:
  - With more than two agents or asymmetric capabilities, independent learning may fail to converge or
    produce degenerate strategies
  - At intermediate ρ values, some random seeds never reach the cooperative equilibrium, indicating a
    non-convex loss landscape in strategy space
  - The non-stationarity of the joint environment remains theoretically unresolved; replay and target
    networks are patches, not proofs
  - If the reward parametrization does not cleanly separate cooperative from competitive incentives (e.g.,
    poorly normalized reward magnitudes), the behavioral phase transition may be absent or ambiguous
sources:
- id: PMC-5381785
  title: Multiagent cooperation and competition with deep reinforcement learning
  url: https://doi.org/10.1371/journal.pone.0172395
solves:
- P-multiagent-cooperation-and-competition-with-deep-reinfor
uses:
- independent-decentralized-learning
- reward-scheme-parametrization
breaks_obstacle:
- multiagent-nonstationarity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cc17687ac335
  domain_engineer:
    role: eng-02
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 63.4
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Multiagent reinforcement learning in high-dimensional environments was stuck because each agent's value function depends on the joint actions of all other agents, creating a non-stationary, ever-moving target that breaks convergence guarantees for standard Q-learning [s:005].
- **What Changed:** The authors ran independent DQNs for each agent in a shared Pong environment, using only raw pixel input and a tunable reward scheme, with no explicit communication or shared parameters between agents [s:015][s:017].
- **What Moved:** Average paddle-bounces per point increased dramatically under cooperative rewards (ρ = −1) versus competitive rewards (ρ = 1), and agents learned to avoid serving the ball entirely when scoring yielded no positive reward [s:033][s:042].
- **One-Sentence Insight:** Simply giving each agent its own independent DQN and manipulating the reward matrix is sufficient to produce emergent cooperation or competition in a high-dimensional visual environment without any explicit coordination mechanism [s:002][s:015].
- **The Trick:** The reward for scoring (ρ) is swept continuously from +1 (zero-sum competition) to −1 (pure cooperation), revealing a behavioral phase transition where agents shift from aggressive angled shots to horizontal passing strategies [s:019][s:041].
- **Counterfactual:** Without the reward manipulation, one would only observe competitive behavior; without independent DQNs on raw pixels, the multiagent setting would remain confined to toy grid-worlds with abstract state representations [s:007][s:006].

## 1. What Was the Problem?

The challenge was demonstrating that cooperation and competition can emerge between autonomous learning agents operating in a realistic, high-dimensional environment using only raw sensory input, rather than pre-engineered abstract features [s:002][s:004]. Prior multiagent reinforcement learning work was largely restricted to simple grid worlds or agents already equipped with high-level perception, leaving open whether decentralized learning could produce coordinated behavior in complex visual settings [s:007]. The authors needed to show that Deep Q-Networks—originally designed for single-agent Atari games—could extend to multiagent scenarios where two agents share the same environment and must adapt to each other's evolving policies [s:006][s:015]. The broader scientific motivation was to understand how cooperation and competition arise in biological, social, and technological systems where multiple adaptive agents share a niche and learn by trial-and-error [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck in multiagent reinforcement learning is non-stationarity: when two or more agents learn simultaneously, the environment each agent faces is constantly shifting because the other agent's policy is changing [s:005]. Standard Q-learning convergence proofs assume a fixed environment dynamics, but in the multiagent case, state transitions and rewards depend on the joint action of all agents, making each agent's learning target an ever-moving object [s:005]. Prior work either restricted agents to small discrete state spaces where tabular Q-learning remained tractable, or assumed agents already had access to abstract, hand-crafted features that sidestepped the perceptual complexity [s:007][s:011]. There were no demonstrations of multiagent DQN learning in high-dimensional visual environments where agents must process raw pixels and simultaneously adapt to each other's strategies [s:006][s:015]. The theoretical guarantees for multiagent model-free reinforcement learning were described as "scarce and restricted to specific types of tasks" [s:015].

## 3. What Solution Worked

The authors' solution was deceptively simple: give each agent its own independent DQN with the same architecture, let both agents learn from raw screen pixels in the Pong environment, and use the environment itself as the sole source of interaction [s:015][s:017]. No communication channel, no shared weights, no centralized critic—just two agents independently maximizing their own reward signals in a shared visual space [s:015]. The critical experimental lever was the reward scheme: by varying ρ (the reward for scoring) from +1 down to −1 while keeping the penalty for conceding fixed at −1, the authors could smoothly interpolate between fully competitive and fully cooperative tasks within the same game environment [s:018][s:019][s:020]. Training ran for 50 epochs of 250,000 time steps each, with exploration rate annealed from 1.0 to 0.05 over the first million steps [s:021]. Rewards were normalized across schemes so the sum of absolute values remained equal, ensuring fair comparison [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Each agent runs an independent DQN that maps raw screen input to Q-values over four actions (up, down, still, fire), with a replay memory for decorrelation and a separate target network for stability [s:012][s:013][s:017].
2. The reward scheme is set by choosing ρ: at ρ = 1 the game is zero-sum competitive; at ρ = −1 both players are penalized equally for losing the ball, creating pure cooperation incentive [s:019][s:020].
3. Under competitive rewards (ρ = 1), agents learn to hit the ball aggressively at acute angles, maximizing wall-bounces and minimizing serving time—classic adversarial play emerges from independent learning [s:027][s:028][s:035].
4. Under cooperative rewards (ρ = −1), agents learn to keep the ball alive as long as possible, passing it horizontally without touching walls, and they delay serving because playing can only produce negative rewards [s:033][s:034][s:035].
5. Cooperative agents discover a stable strategy of positioning both paddles at the upper border and bouncing the ball horizontally, which minimizes the effect of random exploration actions since only one direction of random movement is possible from the edge [s:038].
6. Q-values correlate with ball speed: faster balls produce larger drops in predicted reward because there is less time to correct for bad positioning or random moves [s:031][s:036].
7. The behavioral transition from competition to cooperation is gradual: paddle-bounces increase abruptly at ρ = 0.75, wall-bounces decrease as ρ drops below 0, and serving time increases as scoring rewards decrease [s:040][s:041][s:042].
8. Learning against another adaptive agent (rather than a hard-wired algorithm) produces more robust strategies, because the agent must cope with a moving opponent rather than exploiting a fixed pattern [s:002][s:007].

## 5. Concrete Walkthrough / Core Equation

The core mechanism is the Bellman update that each agent's DQN minimizes. For a single agent in a multiagent environment, the target Q-value combines the immediate reward with the discounted maximum Q-value of the next state [s:010][s:012]. The loss function the network minimizes is the squared difference between the predicted Q-value and this target [s:012]. Below is a deterministic toy check verifying the Bellman target formula and the reward-scheme arithmetic described in the paper. All numeric values are chosen for illustration only; the formula structure is grounded in the cited spans.

```python
# [d:toy_check]
import numpy as np

# Bellman target formula: y = r + gamma * max_a' Q'(s', a')
# Structure grounded in [s:010] and [s:012]
gamma = 0.95          # discount rate (illustrative value)
r = -1.0              # immediate reward (illustrative)
Q_next_max = 0.8      # target network max Q-value (illustrative)
Q_current = 0.1       # main network prediction (illustrative)

# Compute Bellman target
y = r + gamma * Q_next_max
assert np.isclose(y, -0.24), f"Bellman target mismatch: {y}"

# MSE loss: (Q_current - y)^2
loss = (Q_current - y) ** 2
assert np.isclose(loss, 0.1156), f"Loss mismatch: {loss}"

# Reward scheme arithmetic from [s:019]:
# Cooperative (rho = -1): both scoring and conceding give -1
rho_coop = -1.0
assert rho_coop + (-1.0) == -2.0, "Cooperative sum should be -2"

# Competitive (rho = 1): scorer gets +1, conceder gets -1, sum = 0
rho_comp = 1.0
assert rho_comp + (-1.0) == 0.0, "Competitive sum should be 0 (zero-sum)"
```

## 6. Verification & Where It Breaks

The behavioral metrics—paddle-bounces, wall-bounces, serving time—were measured by instrumenting the emulator's memory via the Stella integrated debugger, counting specific game events after each training epoch across 10 games with different random seeds [s:023][s:024]. Q-values were tracked as an indicator of training convergence, and the authors confirmed stabilization by 50 epochs [s:021][s:022]. The approach breaks down in several ways: there is no convergence guarantee for Q-learning with non-linear function approximators in multiagent settings [s:013][s:015]. The replay memory and target network are engineering patches that stabilize training but do not resolve the theoretical non-stationarity problem [s:013]. At intermediate ρ values (e.g., ρ = −0.75), some games never reach the collaborative horizontal-passing strategy, showing the transition is not guaranteed [s:040]. The method also assumes agents are symmetric and independent; asymmetric capabilities, communication channels, or more than two agents would require different reward structures and could introduce coordination failures that this simple independent-DQN approach cannot resolve [s:005][s:015].
