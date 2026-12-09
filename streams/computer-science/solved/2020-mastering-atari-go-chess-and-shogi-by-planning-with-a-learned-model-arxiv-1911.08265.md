---
schema_version: '2.1'
id: ARXIV-1911.08265
kind: solved_problem
title: Mastering Atari, Go, chess and shogi by planning with a learned model
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2de08498d604514c7104f28a06770418a10b473e2404a82a4f2ac860231cfbb9
one_sentence_insight: MuZero plans superhumanly across Atari, Go, chess, and shogi
  by learning a model that predicts only reward, policy, and value—never the environment's
  true state.
the_trick: Instead of building a model that reconstructs observations or true dynamics,
  MuZero learns an abstract hidden-state model whose sole job is to predict future
  policies, values, and rewards accurately. The representation, dynamics, and prediction
  functions are trained end-to-end against search-improved targets, so every component
  is optimized for planning rather than for fidelity to the real environment.
counterfactual: Without this abstraction, a model-based planner must either reconstruct
  pixel-level observations (computationally intractable for planning) or maintain
  a latent state sufficient for full reconstruction (wasting capacity on irrelevant
  detail), leaving model-based methods far behind model-free approaches in visually
  complex domains.
enabling_conditions:
- MCTS search provides improved policy and value targets that the learned model is
  trained to match, creating a self-reinforcing loop between planning and model accuracy.
- The hidden state is free of semantic grounding to the true environment, allowing
  the network to discard irrelevant detail and dedicate capacity to prediction-relevant
  features.
- The backup operator is generalized to handle intermediate rewards, discount factors
  other than one, and unbounded value estimates via normalized Q-values from min-max
  statistics in the search tree.
- Terminal states are treated as absorbing states during training, with the network
  always using its own predicted value rather than a simulator-provided terminal value.
problem_structure:
  objects: A partially observed sequential decision process modeled as a latent MDP
    with hidden states, actions, and scalar rewards; observations are high-dimensional
    (e.g., Atari pixels or Go board positions).
  unknown: A policy mapping states to action distributions and a value function estimating
    long-term discounted return, both derived from a learned hidden-state model that
    requires no knowledge of true dynamics.
  constraints: No access to the true environment dynamics or state; the model must
    operate purely from observed trajectories. The hidden state carries no semantic
    grounding to the real environment. The dynamics function is deterministic.
  objective: Minimize prediction error between the model's outputs (policy, value,
    reward at each hypothetical step) and search-improved targets, thereby maximizing
    the quality of MCTS-driven planning.
  regime: Single-agent, fully observed reward settings with high-dimensional observations;
    evaluated across discrete-action domains ranging from precision planning (Go,
    chess, shogi) to visually complex control (Atari 2600).
  invariants: The bootstrapped value target z_t = u_{t+1} + γ·u_{t+2} + ... + γ^{n-1}·u_{t+n}
    + γ^n·ν_{t+n} remains consistent across hypothetical rollout steps; the learned
    model's predictions are anchored to search-improved targets at every iteration
    of training.
failed_attempts:
- approach: Pixel-level observation reconstruction for model-based planning
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Planning at pixel-level granularity is computationally intractable
    in large-scale problems because the observation space is too high-dimensional
    for effective tree search.
  span: s:008
- approach: Latent state-space models focused on reconstructing the full observation
    stream
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models devote the majority of model capacity to potentially
    irrelevant detail in reconstructing observations, leaving insufficient capacity
    for features that actually aid planning.
  span: s:008
- approach: Classical tripartite model-based RL separating representation learning,
    model learning, and planning
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The agent cannot optimize its representation or model for planning
    because the three components are trained independently, preventing end-to-end
    alignment with the planning objective.
  span: s:007
- approach: Value Prediction Networks and similar value-equivalent approaches
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods lacked policy prediction and only utilized value prediction
    in search, limiting the richness of the planning signal available to the tree
    search.
  span: s:011
- approach: Model-free reinforcement learning methods (e.g., IMPALA, R2D2)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Model-free methods dominated visually complex domains but were far
    from state-of-the-art in domains requiring precise lookahead like chess and Go,
    as they lack any mechanism for deliberate planning.
  span: s:004
operator_interface:
  requires:
  - A sequential decision problem with observable rewards and a discrete or discretizable
    action space
  - A differentiable neural network architecture capable of representing three coupled
    functions (representation, dynamics, prediction)
  - A tree-search procedure (e.g., MCTS) that can consume predicted policy, value,
    and reward at internal nodes
  - Sufficient interaction data to train the learned model end-to-end against search-improved
    targets
  produces:
  - A task-relevant abstract hidden-state model that predicts reward, policy, and
    value without reconstructing observations
  - Search-improved policy and value targets suitable for iterative self-improvement
  - A single algorithm applicable across domains with and without known dynamics
  conflicts_with:
  - Domains requiring stochastic transition modeling (dynamics function is deterministic)
  - Settings requiring interpretability or inspection of the hidden state (no semantic
    grounding to true environment state)
  - Imperfect-information settings where the agent cannot observe the full state relevant
    to future rewards
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a task-specific dynamics model with a learned abstract model
    whose sole objective is to predict the three quantities consumed by a tree-search
    planner (reward, policy, value), trained end-to-end against search-improved targets,
    thereby unifying diverse decision problems under a single planning algorithm without
    requiring knowledge of the underlying transition function.

    '
  before_state: 'A planner (tree search) that requires either a perfect simulator
    of environment dynamics or a learned model that reconstructs full observations;
    representation learning, model learning, and planning are separate stages not
    optimized jointly.

    '
  obstacle: 'The model-planning representation mismatch: a model optimized for observation
    reconstruction wastes capacity on task-irrelevant detail, while a model optimized
    for planning accuracy in a compact latent space has no prior method that achieves
    this end-to-end in visually complex domains, leaving model-based methods far behind
    model-free approaches.

    '
  transformation: '(1) Define a learned model with three coupled neural components—representation
    h (observation → hidden state), dynamics g (hidden state + action → reward + next
    hidden state), prediction f (hidden state → policy + value). (2) Run tree search
    using only these predictions at internal nodes, producing improved policy and
    value targets. (3) Train all three components jointly by minimizing prediction
    errors against search-improved targets over K hypothetical steps, with no reconstruction
    loss. (4) Generalize tree-search backup to intermediate rewards, discount factors,
    and unbounded values via normalized Q-values.

    '
  invariant_exploited: 'The Bellman consistency identity: the bootstrapped value target
    z_t = Σ γ^k u_{t+k} + γ^n ν_{t+n} provides a self-consistent training signal that
    couples short-horizon reward prediction with long-horizon value estimation, allowing
    the latent model to be optimized purely for planning-relevant accuracy without
    ever needing to encode the true state.

    '
  cost_paid: '(1) The hidden state is semantically uninterpretable—no guarantee it
    captures the true environment state. (2) The dynamics function is deterministic,
    precluding direct use in stochastic domains. (3) Training requires K-step hypothetical
    rollouts per iteration, increasing per-step compute. (4) In visually complex domains,
    model inaccuracy limits the benefit of deeper search (diminishing returns beyond
    ~100 simulations).

    '
  preconditions:
  - The decision problem admits a sequential formulation with observable (possibly
    delayed) rewards and a discrete action space
  - A tree-search algorithm can operate with predicted (rather than exact) policy,
    value, and reward at internal nodes
  - The environment provides enough interaction data for end-to-end training of the
    learned model against search-improved targets
  - The hidden-state dimensionality and network capacity are sufficient to capture
    task-relevant dynamics for K-step rollouts
  failure_modes:
  - In highly stochastic environments, the deterministic dynamics function cannot
    represent transition uncertainty, leading to compounding prediction errors over
    K steps
  - In domains requiring imperfect-information reasoning (e.g., hidden opponent state),
    the model lacks a mechanism to maintain belief distributions
  - When model inaccuracy is high relative to task complexity (e.g., visually noisy
    domains), deeper search yields diminishing or no improvement, collapsing toward
    model-free performance
  - The learned latent space cannot be inspected or constrained, making it impossible
    to inject domain knowledge or verify correctness of the model's internal representation
sources:
- id: ARXIV-1911.08265
  title: Mastering Atari, Go, chess and shogi by planning with a learned model
  url: https://doi.org/10.1038/s41586-020-03051-4
solves:
- P-mastering-atari-go-chess-and-shogi-by-planning-with-a-le
uses:
- search-improved-self-distillation
- task-relevant-latent-abstraction
breaks_obstacle:
- model-planning-representation-mismatch
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 31b917abdf10
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 60.0
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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

- **One-Sentence Insight:** MuZero achieves superhuman performance in Atari, Go, chess, and shogi by combining tree-based search with a learned model that predicts only the quantities directly relevant to planning—reward, policy, and value—without any knowledge of the environment's underlying dynamics [s:002].
- **The Trick:** Instead of learning a model that reconstructs the true environment state or observation stream, MuZero learns an abstract hidden-state model whose sole purpose is to accurately predict future policies, values, and rewards, trained end-to-end to match search-improved targets [s:006].
- **Counterfactual:** Without this abstraction, a model-based planner must either reconstruct pixel-level observations (computationally intractable for planning) or maintain a latent state sufficient for full reconstruction (wasting capacity on irrelevant detail), both of which historically left model-based methods far behind model-free approaches in visually complex domains like Atari [s:008].

## 1. What Was the Problem?

Tree-based planning methods like AlphaZero achieved superhuman performance in chess and Go, but they relied on a perfect simulator of the environment's dynamics—knowledge of the game rules [s:003]. This dependency prevents direct application to real-world domains like robotics, industrial control, or intelligent assistants where the dynamics governing the environment are complex and unknown [s:002]. Model-based reinforcement learning aimed to address this by learning a model of the environment's dynamics, but prior approaches either focused on reconstructing the true environmental state or the sequence of full observations, remaining far from state-of-the-art in visually rich domains such as Atari 2600 games [s:004]. Meanwhile, model-free methods dominated visually complex domains but were far from state-of-the-art in domains requiring precise lookahead like chess and Go [s:004]. The core problem was: can a single algorithm achieve state-of-the-art performance in both visually complex domains and precision planning tasks, without any knowledge of the underlying dynamics? [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior model-based RL methods focused on reconstructing observations at pixel-level or building latent state-space models sufficient to reconstruct the observation stream [s:008]. Planning at pixel-level granularity is computationally intractable in large-scale problems, while latent reconstruction models focus the majority of model capacity on potentially irrelevant detail [s:008]. None of these prior methods constructed a model that facilitates effective planning in visually complex domains; results lagged behind well-tuned model-free methods even in terms of data efficiency [s:008]. The tripartite separation between representation learning, model learning, and planning in classical model-based RL is potentially problematic because the agent cannot optimize its representation or model for planning [s:007]. Value-equivalent approaches like the Predictron, TreeQN, and Value Prediction Networks moved closer by focusing on predicting value, but Value Prediction Networks lacked policy prediction and only utilized value prediction in search [s:011]. The bottleneck was that no prior method simultaneously achieved effective planning in visually complex domains and superhuman performance in precision planning tasks without a perfect simulator [s:004].

## 3. What Solution Worked

MuZero introduces a learned model with three connected components: a representation function $h$ that maps observations to a hidden state, a dynamics function $g$ that iteratively updates the hidden state given a previous state and action (producing reward and new hidden state), and a prediction function $f$ that computes policy and value from the hidden state [s:012]. The model is trained end-to-end with the sole objective of accurately predicting policy, value, and reward—there is no requirement for the hidden state to capture all information necessary to reconstruct the original observation [s:006]. The search uses MCTS similar to AlphaZero's, but generalized to single-agent domains and intermediate rewards [s:015]. All three components—state transitions, available actions, and terminal node detection—are replaced by a single implicit model learned by a neural network, removing the need for any knowledge of game rules or environment dynamics [s:032]. The algorithm trains for $K=5$ hypothetical steps, using 800 simulations per search in board games and 50 in Atari [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Representation function** $h$ maps past observations (e.g., Atari screen or Go board) into an initial hidden state $s^0$ [s:012].
2. **Dynamics function** $g_\theta(s^{k-1}, a^k)$ produces an immediate reward $r^k$ and a new hidden state $s^k$ at each hypothetical step $k$, mirroring an MDP transition but with no semantics of environment state attached [s:014].
3. **Prediction function** $f_\theta(s^k)$ computes policy $\mathbf{p}^k$ and value $v^k$ from the hidden state [s:014].
4. **MCTS search** uses these predictions at each internal node to produce a recommended policy $\pi_t$ and estimated value $\nu_t$; an action is sampled proportional to visit counts [s:015].
5. **Training targets** are generated by search-improved policy $\pi_{t+k}$ and bootstrapped value $z_t = u_{t+1} + \gamma u_{t+2} + \ldots + \gamma^{n-1}u_{t+n} + \gamma^n \nu_{t+n}$, with reward targets from observed rewards [s:016].
6. **Joint loss** minimizes errors between predicted and target policy, value, and reward for every hypothetical step $k$ [s:016].
7. **No action masking** within the search tree—only at the root where the environment can be queried—because the network learns not to predict actions that never occur in training trajectories [s:034].
8. **Terminal states** are treated as absorbing states during training; the network always uses its predicted value rather than a simulator-provided terminal value [s:035].
9. **Backup** generalizes to intermediate rewards, discount $\gamma \neq 1$, and unbounded value estimates via normalized $\bar{Q}$ values computed from min-max statistics in the search tree [s:040][s:041].
10. **Result:** MuZero matched AlphaZero in Go with fewer residual blocks (16 vs. 20), outperformed R2D2 in 42 of 57 Atari games, and achieved 731% median normalized score with reanalysis [s:021][s:022][s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny 3-step hypothetical rollout in MuZero's dynamics model to verify the bootstrapped value target formula from [s:016]. Suppose at time $t$ we observe rewards $u_{t+1}=1$, $u_{t+2}=0$, $u_{t+3}=2$, discount $\gamma=0.9$, and the search value at step $t+3$ is $\nu_{t+3}=5$. The bootstrapped target is $z_t = u_{t+1} + \gamma u_{t+2} + \gamma^2 u_{t+3} + \gamma^3 \nu_{t+3}$. We verify this algebraically: [d:toy_check]

```python
# [d:toy_check]
import numpy as np

gamma = 0.9
u_t1, u_t2, u_t3 = 1.0, 0.0, 2.0
nu_t3 = 5.0

# Bootstrapped value target from [s:016]:
# z_t = u_{t+1} + gamma*u_{t+2} + gamma^2*u_{t+3} + gamma^3*nu_{t+3}
z_t = u_t1 + gamma * u_t2 + gamma**2 * u_t3 + gamma**3 * nu_t3

# Manual calculation:
# = 1.0 + 0.9*0.0 + 0.81*2.0 + 0.729*5.0
# = 1.0 + 0.0 + 1.62 + 3.645
# = 6.265
expected = 1.0 + 0.0 + 1.62 + 3.645

assert np.isclose(z_t, expected), f"Got {z_t}, expected {expected}"
assert np.isclose(z_t, 6.265), f"Bootstrapped value mismatch: {z_t}"
```

This confirms the $n$-step bootstrapping formula: each future reward is discounted by the appropriate power of $\gamma$, and the final term bootstraps from the search value $\nu_{t+n}$ discounted by $\gamma^n$ [s:016].

## 6. Verification & Where It Breaks

**Verification:** In Go, MuZero slightly exceeded AlphaZero's performance despite using fewer residual blocks (16 vs. 20), suggesting the learned model caches computation in the search tree and uses each dynamics application to gain deeper positional understanding [s:021]. In Atari, MuZero achieved a new state of the art for both mean and median normalized score across 57 games, outperforming R2D2 in 42 of 57 games and SimPLe in all games [s:022]. The MuZero Reanalyze variant achieved 731% median normalized score with 200 million frames per game, compared to 192% (IMPALA), 231% (Rainbow), and 431% (LASER) [s:023]. Planning scalability in Go showed the learned model matched a perfect model even at 10× longer search times than training [s:025].

**Where it breaks:** In Atari, performance improvements from additional search time plateaued at around 100 simulations, much less marked than in Go, presumably due to greater model inaccuracy in visually complex domains [s:026]. The dynamics function is deterministic; extension to stochastic transitions is left for future work [s:014]. Imperfect information games such as Poker are not directly addressed by the method [s:019]. The model's hidden state has no semantic grounding to the true environment state, meaning it cannot be inspected or interpreted—it is purely optimized for prediction accuracy of policy, value, and reward [s:014].
