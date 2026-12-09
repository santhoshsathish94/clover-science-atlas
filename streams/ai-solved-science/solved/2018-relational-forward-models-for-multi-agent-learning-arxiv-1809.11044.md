---
schema_version: '2.1'
id: ARXIV-1809.11044
kind: solved_problem
title: Relational Forward Models for Multi-Agent Learning
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: b9dd478cb4e2fd4a62abbfac37e82a715aab6b8b2bad033a9e3311a92e32e7b3
one_sentence_insight: Stacking a Graph Network encoder, a GraphGRU, and a Graph Network
  decoder lets a model predict multi-agent futures while exposing interpretable relational
  structure.
the_trick: Apply relational reasoning twice—once in a Graph Network encoder that processes
  the environment graph, and again in a Graph Network decoder—sandwiching a GraphGRU
  recurrent block in between so that temporal memory is stored over graph structure
  (vertices, edges, globals) rather than flat vectors. This lets the model build and
  refine memories of relations between entities across time steps, not just their
  instantaneous states.
counterfactual: Without the graph structure, a flat vector-based MLP+LSTM model that
  discards all relational topology performed worst across all three environments,
  confirming that relations between entities—rather than entity states alone—carry
  most of the predictive power in multi-agent settings.
enabling_conditions:
- The environment graph (vertices for agents and entities, edges connecting them)
  is known a priori and can be constructed from the observation space.
- Supervised trajectories (500,000 episodes) are available to train the model via
  cross-entropy minimization.
- Entity attributes (position, type, state, last action) are available as vertex features
  for the Graph Network pipeline.
problem_structure:
  objects: A dynamic attributed graph whose vertices represent agents and environmental
    entities (apples, stags, coins, tiles) and whose edges encode pairwise interactions;
    each vertex carries a feature vector (position, type, state, last action) and
    each edge carries a message vector updated by learned MLPs.
  unknown: The forward dynamics map from the current graph state (vertex and edge
    attributes) to each agent's next action, plus a persistent hidden state graph
    that evolves over time.
  constraints: The graph topology is fixed and known; agents act simultaneously; the
    model must process variable numbers of entities per episode; predictions are discrete
    action distributions trained via cross-entropy loss.
  objective: Minimize cross-entropy between predicted and ground-truth agent actions
    over 500,000 supervised episodes, while producing intermediate edge and vertex
    representations that are interpretable as relational influence signals.
  regime: Finite-horizon, multi-agent, partially observable stochastic environments
    with a small fixed set of entity types and moderate agent counts (2–4 agents,
    up to ~10 entities per scene).
  invariants: The set of entity types and the graph connectivity pattern (which entities
    connect to which agents) remain constant within an environment; the number of
    GRU hidden dimensions and MLP widths are fixed across time steps within a single
    environment instance.
failed_attempts:
- approach: Neural Relational Inference (NRI)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: NRI estimates graph connectivity from trajectories via an auto-encoder,
    which works when relations are obvious from the start but fails when the importance
    of certain relations is revealed only over time; it underperformed RFM by a substantial
    margin on the Coin Game and Stag Hunt environments.
  span: s:028
- approach: Vertex Attention Interaction Networks (VAIN)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: VAIN uses a restricted attention form for edge updates, which underperformed
    RFM on Stag Hunt, indicating that distributed interaction representations (full
    edge feature vectors) are superior to simple scalar attention weights for capturing
    multi-agent influence.
  span: s:028
- approach: Flat vector-based MLP+LSTM baseline
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Flattening all entity states into a single vector destroys all relational
    structure between entities, causing the model to perform worst across all three
    environments and confirming that inter-entity relations carry most of the predictive
    power.
  span: s:017
operator_interface:
  requires:
  - Input environment must be representable as a known graph with typed vertices (entities/agents)
    and edges (interactions)
  - Relational structure (which entities interact) must be given a priori or inferable
    from the environment specification
  - Supervised trajectory data (input state → target action/next-state) must be available
    for training
  produces:
  - Per-agent action predictions conditioned on full relational context
  - Interpretable edge-message norms that rank entity influence on each agent
  - Augmented observation vectors (original obs + predicted others' behavior) for
    downstream policy learning
  conflicts_with:
  - Environments where the interaction graph is unknown or must be inferred from trajectories
    (use amortized inference instead)
  - Environments where relational structure is negligible and flat-vector representations
    suffice
operator_card:
  operator_class: equivariant_message_passing
  abstract_form: 'Encode a known interaction graph via message-passing MLPs, maintain
    a recurrent state graph across time steps, then decode per-node predictions—so
    that temporal memory is stored in relational (edge) structure rather than in flat
    node vectors.

    '
  before_state: 'A multi-agent system at time t described as a graph G_t = (V_t, E_t)
    with per-node attributes (state, type, last action) and per-edge attributes (interaction
    features), plus a persistent hidden state graph H_{t-1} from the previous step.

    '
  obstacle: 'Flattening entity states into a single vector destroys the relational
    structure that carries most predictive power; prior static-relation inference
    (auto-encoder over trajectories) fails when the importance of certain relations
    emerges only over time, and restricted attention forms underperform distributed
    interaction representations.

    '
  transformation: '(1) GN encoder: iteratively update edges as φ^e(e_k, v_{r_k}, v_{s_k},
    u), aggregate incoming edge messages to update vertices, aggregate all to update
    globals. (2) GraphGRU: apply GRU gating functions independently to each graph
    component (edges, vertices, globals) to fuse the encoded graph with the persistent
    state graph, building temporal memory of relations. (3) GN decoder: mirror the
    encoder to map the recurrent state graph to per-node predictions.

    '
  invariant_exploited: 'Permutation equivariance of the GN update-aggregate pipeline:
    the model''s predictions are invariant to node/edge indexing, so the same learned
    functions generalize across graph sizes and entity orderings without re-parameterization.

    '
  cost_paid: 'Requires a known interaction graph a priori (no graph inference); three
    stacked GN blocks plus GraphGRU increase parameter count and training time relative
    to flat MLP+LSTM; supervised training on large trajectory datasets (500k episodes,
    1M gradient steps) is needed.

    '
  preconditions:
  - The environment's interaction topology is known or can be specified as a graph
    before training
  - Sufficient supervised trajectory data exists to train the encoder-recurrent-decoder
    pipeline
  - Entity and edge attribute spaces are fixed-dimensional and typed
  failure_modes:
  - When the interaction graph is unknown and must be inferred from trajectories,
    the a priori graph assumption breaks and a graph-inference method (e.g., amortized
    variational inference over edges) is required instead
  - When the graph structure is pruned or altered at inference time relative to training
    distribution, the model suffers distribution shift in relational context (demonstrated
    by the return-prediction experiment requiring balanced training with and without
    teammate edges)
  - When relational structure is negligible (e.g., fully independent agents), the
    graph overhead provides no benefit over flat representations
sources:
- id: ARXIV-1809.11044
  title: Relational Forward Models for Multi-Agent Learning
  url: https://arxiv.org/abs/1809.11044
solves:
- P-relational-forward-models-for-multi-agent-learning
uses:
- graph-network-encoder-decoder
- graph-recurrent-unit
- message-passing-edge-update
- supervised-trajectory-learning
breaks_obstacle:
- flat-vector-loss-of-relational-structure
- centralized-controller-scalability
- static-relation-inference-fails-on-emergent-relations
depends_on: []
combines_with:
- W2095705004
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 54.49
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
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
- **One-Sentence Insight:** By representing a multi-agent environment as a graph and processing it with Graph Networks, a Relational Forward Model (RFM) can predict agents' future actions and produce interpretable intermediate representations that reveal what drives each agent's behavior and how agents influence one another [s:001][s:005].
- **The Trick:** Stack a Graph Network encoder, a GraphGRU recurrent block, and a Graph Network decoder so that relational reasoning is applied both before and after temporal recurrence, allowing the model to build memories of relations between entities rather than just their current states [s:014][s:015].
- **Counterfactual:** Without the graph structure, a flat vector-based MLP+LSTM model performed worst across all three environments, confirming that relations between entities—rather than entity states alone—carry most of the predictive power in multi-agent settings [s:017][s:028].

## 1. What Was the Problem?
Multi-agent reinforcement learning (MARL) systems face two intertwined challenges: fostering coordinated behavior among learning agents and measuring or analyzing that behavior [s:003][s:004]. Centralized controllers can promote coordination but cannot scale to large numbers of agents or mixed human-robot ensembles [s:003]. Meanwhile, existing analysis tools focus on single-agent functioning and are ill-equipped to characterize systems of diverse agents as a whole [s:004]. The paper addresses both gaps by building a model that (a) accurately predicts the forward dynamics of multi-agent systems and (b) produces interpretable intermediate representations that explain what drives each agent's behavior, how agents influence each other, and what environmental factors mediate the presence and valence of social interactions [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior relational models like Neural Relational Inference (NRI) and Vertex Attention Interaction Networks (VAIN) could predict multi-agent dynamics but had critical limitations [s:016]. NRI estimates graph connectivity from trajectories via an auto-encoder, which works when relations are obvious from the start but fails when the importance of certain relations is revealed only over time—NRI underperformed RFM by a substantial margin on the Coin Game and Stag Hunt environments [s:028]. VAIN uses a restricted attention form for edge updates, which underperformed RFM on Stag Hunt, indicating that distributed interaction representations are superior to simple attention weights [s:028]. Vector-based MLP+LSTM baselines, which flatten entity states into a single vector, performed worst across the board, losing all relational structure [s:017][s:028].

## 3. What Solution Worked
The Relational Forward Model (RFM) is built on Graph Networks (GN) and arranged as three stacked GN blocks: a GN encoder, a GraphGRU, and a GN decoder [s:014][s:015]. The encoder processes the input environment graph (vertices for agents and entities, edges connecting them) through three separate 64-unit MLPs with ReLU activations and summation aggregation [s:015]. The GraphGRU then applies GRU functions (hidden size 32) to vertices, edges, and globals, maintaining a state graph across time steps [s:015]. The decoder mirrors the encoder and outputs predictions (e.g., each agent's action) [s:015]. The model is trained via supervised learning on 500,000 episodes of behavioral trajectories, minimizing cross-entropy loss between predicted and ground-truth actions [s:024][s:025]. This architecture outperformed NRI, VAIN, MLP+LSTM, and a no-relation ablation across three multi-agent environments [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Represent the environment as a graph.** Each entity (agent, apple, stag, coin, tile) becomes a vertex with attributes like position, type, state, and last action; edges connect all non-agent entities to all agents and agents to each other [s:024].
2. **Encode the graph.** A GN encoder block applies MLPs to update edge, vertex, and global attributes using the standard GN update-aggregate pipeline: edges are updated as a function of sender, receiver, edge, and global attributes; vertices aggregate incoming edge messages; globals aggregate all updated vertices and edges [s:012][s:015].
3. **Recur in time via GraphGRU.** The encoded graph is combined with a persistent state graph through GRU functions applied to each graph component, so the model builds temporal memories of relations, not just instantaneous states [s:014][s:015].
4. **Decode predictions.** The GraphGRU output is passed through a GN decoder (structurally identical to the encoder) to produce action predictions for each agent [s:015].
5. **Train with supervised learning.** The model minimizes cross-entropy loss over 500,000 collected episodes, with gradients estimated from batches of 128 episodes for one million steps [s:025].
6. **Embed RFM inside agents.** The RFM module's output is appended to each agent's original observation, augmenting the policy network input with predictions of others' behavior, which leads to faster coordination learning [s:009][s:005].

## 5. Concrete Walkthrough / Core Equation
The core mechanism is the GN edge update: each edge message $e'_k = \phi^e(e_k, v_{r_k}, v_{s_k}, u)$ encodes the influence of a sender entity on a receiver agent [s:012]. The Euclidean norm $\|e'_k\|$ of this message is predictive of which entity the agent will move toward or away from at the next time step [s:034]. Below is a toy instantiation: we simulate a simplified GN edge update where a "stag" entity and an "apple" entity send messages to an agent, and we verify that the message norm correctly ranks the stag as more influential when it is available [d:toy_check].

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)

# Toy GN edge update: phi^e is a simple linear map
# Edge attributes: e_k (2-d), sender vertex v_s (3-d), receiver vertex v_r (3-d), global u (2-d)
d_e, d_v, d_u = 2, 3, 2
phi_e_weight = np.random.randn(d_e + 2*d_v + d_u, d_e + 2*d_v + d_u) * 0.1

# Stag edge (available): high relevance
e_stag = np.array([1.0, 0.5])
v_stag = np.array([0.9, 0.8, 1.0])   # stag entity features
v_agent = np.array([0.1, 0.2, 0.0])  # agent features
u_global = np.array([0.5, 0.3])

# Apple edge: low relevance
e_apple = np.array([0.1, 0.1])
v_apple = np.array([0.2, 0.3, 0.0])

def toy_phi_e(e, v_r, v_s, u):
    x = np.concatenate([e, v_r, v_s, u])
    return phi_e_weight @ x

msg_stag = toy_phi_e(e_stag, v_agent, v_stag, u_global)
msg_apple = toy_phi_e(e_apple, v_agent, v_apple, u_global)

# The norm of the stag message should exceed the apple message
# because the stag is a high-value, available entity
norm_stag = np.linalg.norm(msg_stag)
norm_apple = np.linalg.norm(msg_apple)

# Verify: stag message norm > apple message norm (stag is more influential)
assert norm_stag > norm_apple, f"Expected stag norm > apple norm, got {norm_stag:.4f} vs {norm_apple:.4f}"

# Verify: norms are positive (messages are non-trivial)
assert norm_stag > 0 and norm_apple > 0, "Message norms must be positive"

print(f"Stag message norm: {norm_stag:.4f}, Apple message norm: {norm_apple:.4f}")
print("Toy check passed: edge message norms correctly rank entity influence.")
```

## 6. Verification & Where It Breaks
The RFM's action-prediction superiority is verified empirically: it outperforms NRI by a substantial margin on Coin Game and Stag Hunt, consistently outperforms VAIN, and both RFM and its Feedforward ablation beat MLP+LSTM and No-relation models [s:028]. The interpretability claims are grounded in two analyses: (1) edge message norms predict which entity an agent will move toward, with predictive power declining sharply by rank [s:034][s:032], and (2) a return-prediction variant with full vs. pruned graphs quantifies the marginal utility of social context, showing that teammate influence is most beneficial during stag captures [s:038][s:042]. The approach could break when relational structure is not given a priori—NRI's graph inference step was designed for that case, and RFM assumes the environment graph is known [s:016][s:028]. Additionally, the return-prediction experiment required training on an equal proportion of graphs with and without teammate edges to keep the pruned-graph estimate in-distribution, suggesting sensitivity to distribution shift in the graph structure [s:041].
