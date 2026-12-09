---
schema_version: '2.1'
id: ARXIV-1805.08296
kind: solved_problem
title: Data-Efficient Hierarchical Reinforcement Learning
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 832a0cb6ed37731f2fd3121ebe51f8b2b9dee9998ce444ec0782f2a2ca51d6b6
one_sentence_insight: HIRO makes hierarchical RL sample-efficient and general by using
  raw state vectors as goals and re-labeling past high-level actions to match the
  current lower-level controller.
the_trick: The higher-level policy outputs goals as raw relative changes in the state
  vector, so the lower-level policy receives a meaningful intrinsic reward immediately
  without any learned embedding. When the lower-level policy updates, stored high-level
  transitions are re-labeled by selecting the candidate goal that maximizes the log-probability
  of the observed low-level action sequence under the current controller, thereby
  correcting for non-stationarity.
counterfactual: Without the off-policy correction, the higher-level policy faces a
  non-stationary problem where past transitions no longer reflect the current lower-level
  controller's behavior for the same goal, causing off-policy training to fail on
  complex tasks.
enabling_conditions:
- Raw state observations are available and meaningful as goal representations without
  learned embeddings.
- The lower-level behavior policy is stochastic (e.g., Gaussian noise), enabling log-probability
  computation for re-labeling.
- Both levels use off-policy RL (TD3), which requires the correction to handle non-stationarity.
- The goal transition function h(s_t, g_t, s_{t+1}) = s_t + g_t - s_{t+1} is fixed
  and computable from observed states.
problem_structure:
  objects: 'Two-level policy hierarchy: a higher-level policy producing goals g_t
    in raw state space R^{d_s} every c steps, and a lower-level policy producing primitive
    actions a_t conditioned on goals and current state. Transitions are tuples (s_t,
    g_t, a_t, r_t, s_{t+1}).'
  unknown: A jointly optimal higher-level goal-selection policy and lower-level goal-conditioned
    action policy that together maximize extrinsic reward in complex multi-phase tasks.
  constraints: The lower-level policy is non-stationary from the higher-level policy's
    perspective because it updates concurrently. Off-policy replay buffers store stale
    transitions whose goals may no longer produce the same low-level behavior. The
    goal space is the raw state space with no hand-designed structure.
  objective: Maximize cumulative extrinsic reward over episodes while learning semantically
    distinct low-level behaviors and maintaining sample efficiency through off-policy
    training.
  regime: Finite-sample regime (a few million environment interactions) in high-dimensional
    continuous state spaces with sparse extrinsic rewards requiring multi-step sequential
    reasoning.
  invariants: The goal transition function h(s_t, g_t, s_{t+1}) = s_t + g_t - s_{t+1}
    is fixed and deterministic. The intrinsic reward -||s_t + g_t - s_{t+1}||_2 is
    always well-defined regardless of higher-level policy quality.
failed_attempts:
- approach: Learned embedding-space goals (e.g., FeUdal Networks)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Representing goals in a learned embedding space rather than raw state
    observations meant the lower-level policy could not receive meaningful intrinsic
    reward signals until the embedding was learned, creating a chicken-and-egg bootstrapping
    problem.
  span: s:009
- approach: Hand-crafted auxiliary or diversity-encouraging rewards
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Many prior HRL approaches required manually designed auxiliary rewards
    based on domain knowledge or diversity-encouraging rewards like mutual information,
    which are not generally available across tasks and destroy generality.
  span: s:034
- approach: On-policy HRL training (ignoring or avoiding non-stationarity)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior work either ignored the non-stationarity caused by the lower-level
    policy changing underneath the higher-level policy, or restricted itself to on-policy
    training, which is substantially less sample-efficient than off-policy methods
    and cannot leverage replay buffers.
  span: s:036
- approach: Pre-training over collections of diverse tasks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Some methods relied on pre-training over collections of diverse tasks
    to learn useful low-level primitives, but such task collections are not generally
    available and the approach does not generalize to arbitrary new environments.
  span: s:035
operator_interface:
  requires:
  - A two-level controller hierarchy where a higher-level policy emits setpoints (goals)
    in the same representation as the lower-level policy's observation space
  - A stochastic lower-level behavior policy whose action log-probabilities are computable
    for arbitrary goal-conditioned inputs
  - A replay buffer storing temporally extended transitions with the original high-level
    actions and observed low-level action sequences
  produces:
  - A stationary higher-level training signal where each stored transition is re-labeled
    to reflect the current lower-level policy's behavior, enabling valid off-policy
    TD learning
  - An intrinsic reward function defined over raw state-space goals that is meaningful
    from the start of training without any learned embedding
  conflicts_with:
  - Deterministic lower-level policies (log-probability undefined, so re-labeling
    cannot be computed)
  - Goal spaces that are learned embeddings rather than raw state-space vectors (the
    re-labeling objective requires evaluating the lower-level policy at candidate
    goals in the same space as the original goals)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A two-level hierarchical controller is made trainable off-policy
    by (1) expressing high-level setpoints in the same raw representation as the low-level
    observation space so that intrinsic reward is immediately well-defined, and (2)
    re-labeling stored high-level transitions to maximize the likelihood of the observed
    low-level action sequence under the current low-level policy, thereby eliminating
    the non-stationarity that otherwise invalidates past experience.

    '
  before_state: 'A hierarchical controller where a higher-level policy emits abstract
    setpoints in a learned embedding space, and a lower-level policy maps setpoints
    to actions. The lower-level policy is non-stationary from the higher-level policy''s
    perspective: as it updates, the same setpoint produces different low-level behavior,
    so transitions collected under a past lower-level controller become stale and
    misleading for off-policy training of the higher-level policy.

    '
  obstacle: 'Two coupled obstructions: (a) the learned embedding space provides no
    meaningful reward signal to the lower-level policy until the embedding itself
    is learned, creating a chicken-and-egg cold start; (b) the lower-level policy''s
    continuous drift makes the higher-level policy''s training distribution non-stationary,
    invalidating off-policy replay and forcing expensive on-policy training.

    '
  transformation: '(1) Replace the learned goal embedding with raw state-space setpoints,
    so the intrinsic reward −‖s_t + g_t − s_{t+1}‖ is always computable from the first
    training step. (2) For each stored higher-level transition, re-label the original
    setpoint g_t to a candidate setpoint g̃_t that maximizes log μ^{lo}(a_{t:t+c−1}
    | s_{t:t+c−1}, g̃_t) under the current lower-level policy, approximated by sampling
    a small set of candidates (e.g., 10) from a Gaussian centered at the observed
    state displacement plus the original and actual displacements. This re-labeling
    makes each stored transition consistent with the current lower-level controller,
    restoring stationarity for off-policy TD learning at the higher level.

    '
  invariant_exploited: 'The additive goal transition function h(s_t, g_t, s_{t+1})
    = s_t + g_t − s_{t+1} preserves a consistent absolute target in raw state space
    regardless of intermediate state changes, so the higher-level policy''s setpoint
    remains semantically stable across the c-step sub-episode. The log-likelihood
    of the observed action sequence under the current policy serves as a tractable
    proxy for setpoint consistency, exploiting the fact that the lower-level policy
    is a stochastic function of (state, goal) whose log-probability is differentiable
    or at least evaluable.

    '
  cost_paid: 'The re-labeling is an approximation: only a small number of candidate
    goals (e.g., 10) are evaluated rather than exhaustively searching the goal space,
    so the corrected transition may still be suboptimal if the true maximizing goal
    lies outside the sampled set. The lower-level policy must remain stochastic (e.g.,
    Gaussian exploration noise) for log-probabilities to be defined. The fixed c-step
    temporal abstraction introduces a granularity hyperparameter that trades higher-level
    decision frequency against lower-level tracking fidelity.

    '
  preconditions:
  - The goal space must be the same vector space as the state space (or a fixed linear
    function thereof), so that setpoints are interpretable without a learned decoder
  - The lower-level behavior policy must be stochastic with computable log-probabilities
    for arbitrary goal-conditioned inputs
  - A replay buffer must store temporally extended transitions including the full
    sequence of low-level actions over each c-step interval
  failure_modes:
  - If the lower-level policy is deterministic, the log-probability for re-labeling
    is undefined and the off-policy correction cannot be computed
  - If the goal space is a learned embedding, the re-labeling objective requires evaluating
    the lower-level policy at candidate goals in the embedding space, which may not
    be well-defined or may shift as the embedding changes
  - If the candidate sampling for re-labeling is too narrow (e.g., very small Gaussian
    variance), the correction may fail to find a goal consistent with the current
    policy, leaving residual non-stationarity
  - If the temporal abstraction interval c is too large, the higher-level policy makes
    decisions too infrequently to adapt to rapidly changing environments; if too small,
    the temporal abstraction provides no benefit over flat RL
sources:
- id: ARXIV-1805.08296
  title: Data-Efficient Hierarchical Reinforcement Learning
  url: https://arxiv.org/abs/1805.08296
solves:
- P-data-efficient-hierarchical-reinforcement-learning
uses:
- off-policy-td3-critic
- intrinsic-reward-goal-conditioning
- temporal-abstraction-option-framework
breaks_obstacle:
- non-stationarity-of-lower-level-controller-under-off-policy-training
- goal-embedding-chicken-and-egg-cold-start
depends_on: []
combines_with:
- W2912934387
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 57.23
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** HIRO makes hierarchical reinforcement learning both general and sample-efficient by using raw state observations as goals for the lower-level policy and introducing an off-policy correction that re-labels past high-level actions to match the current lower-level controller. [s:001] [s:002]
- **The Trick:** When the lower-level policy changes, old high-level transitions become stale because the same goal would produce different low-level actions under the new controller; HIRO fixes this by re-labeling each stored high-level action $\tilde{g}_t$ to maximize the probability that the current lower-level policy would have produced the same observed action sequence $a_{t:t+c-1}$. [s:030] [s:031]
- **Counterfactual:** Without this off-policy correction, the higher-level policy faces a non-stationary problem—past transitions no longer reflect what the current lower-level controller would do with the same goal—making off-policy training fail on complex tasks. [s:010] [s:036]

## 1. What Was the Problem?
Deep RL had made progress on atomic continuous control tasks like locomotion and simple manipulation, but these behaviors rarely involve complex multi-level reasoning such as combining locomotion with object interaction and discrete decision-making. [s:003] Hierarchical RL (HRL) promises to address this by training multiple layers of policies at successively higher levels of temporal and behavioral abstraction, but a large gap existed between the basic HRL definition and its ability to actually solve complex environments. [s:004] Three core questions needed answers: how to train the lower-level policy to produce semantically distinct behavior, how to define high-level actions, and how to train multiple policies without inordinate experience collection. [s:005] Existing HRL methods lacked generality—requiring manual task-specific design—and relied on expensive on-policy training that could not benefit from advances in off-policy model-free RL, which had drastically reduced sample complexity requirements. [s:005] The paper targets tasks like navigating a maze, pushing a block aside, or using a block as a bridge—behaviors requiring complex sequences of directional movement and object interaction that are unsolvable by existing non-HRL methods. [s:007] [s:041] [s:042]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior goal-setting HRL methods (such as FeUdal Networks) represented goals and computed rewards in a learned embedding space rather than using raw state observations, which meant the lower-level policy could not begin receiving meaningful intrinsic reward signals until the embedding was learned. [s:009] [s:037] Many prior HRL approaches required hand-crafted auxiliary rewards based on domain knowledge or diversity-encouraging rewards like mutual information, or relied on pre-training over collections of diverse tasks—none of which are generally available. [s:034] [s:035] The critical bottleneck for off-policy HRL was non-stationarity: because the lower-level policy changes underneath the higher-level policy, a sample collected under a past lower-level controller for a given high-level action may not yield the same low-level behavior under the current controller, invalidating that experience for training the higher-level policy. [s:010] [s:036] Prior work either ignored this non-stationarity or restricted itself to on-policy training, which is substantially less sample-efficient than off-policy methods. [s:036]

## 3. What Solution Worked
HIRO (HIerarchical Reinforcement learning with Off-policy correction) introduces two key design choices. [s:017] First, for generality, the higher-level policy outputs goals $g_t \in \mathbb{R}^{d_s}$ that are raw state-space vectors representing desired relative changes in observations, and the lower-level policy is rewarded for producing actions that bring the next state close to $s_t + g_t$ via the intrinsic reward $r(s_t, g_t, a_t, s_{t+1}) = -\|s_t + g_t - s_{t+1}\|_2$. [s:024] This avoids any learned goal embedding or hand-designed goal space. [s:009] [s:026] Second, for efficiency, both levels are trained off-policy using TD3. [s:014] [s:017] The off-policy correction re-labels each stored high-level transition with a goal $\tilde{g}_t$ chosen from a set of candidates to maximize $\log \mu^{lo}(a_{t:t+c-1} | s_{t:t+c-1}, \tilde{g}_{t:t+c-1})$, approximated by evaluating the log-probability for 10 candidate goals and selecting the maximum. [s:030] [s:031] The higher-level policy samples a new goal every $c$ steps, providing temporal abstraction, while intermediate goals are computed by the fixed transition function $h(s_t, g_t, s_{t+1}) = s_t + g_t - s_{t+1}$. [s:021] [s:024]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Raw-state goals eliminate learned embeddings.** The higher-level policy outputs goals as relative changes in the raw state vector, so the lower-level policy receives a meaningful intrinsic reward immediately—before any higher-level supervision signal exists—because the reward $-\|s_t + g_t - s_{t+1}\|_2$ is always well-defined. [s:024] [s:026]
2. **Lower-level training is standard goal-conditioned RL.** The goal $g_t$ is simply appended as an extra input to the lower-level Q-function and policy, and the lower-level policy is trained with TD3 on transitions $(s_t, g_t, a_t, r_t, s_{t+1}, g_{t+1})$. [s:019] [s:025]
3. **Higher-level training uses temporally extended transitions.** Every $c$ steps, the higher-level policy stores $(s_t, g_t, \sum R_{t:t+c-1}, s_{t+c})$ and trains with off-policy TD learning on the environment's extrinsic reward. [s:022] [s:028]
4. **Off-policy correction fixes non-stationarity.** Each stored high-level transition is re-labeled: the original goal $g_t$ is replaced by $\tilde{g}_t$ that maximizes the probability of the observed low-level action sequence under the current lower-level policy, computed over 10 candidate goals sampled from a Gaussian centered at $s_{t+c} - s_t$ plus the original goal and the actual state difference. [s:030] [s:031]
5. **Temporal abstraction via fixed goal transition.** Intermediate goals between high-level decisions are computed by $h(s_t, g_t, s_{t+1}) = s_t + g_t - s_{t+1}$, maintaining a consistent absolute goal regardless of state changes. [s:024]
6. **Result: sample-efficient, general HRL.** HIRO learns complex behaviors (pushing objects, using blocks as bridges) from only a few million samples—equivalent to a few days of real-time interaction—and substantially outperforms prior HRL methods. [s:002]

## 5. Concrete Walkthrough / Core Equation
Consider a toy scenario with a 2D state space ($d_s = 2$) and a lower-level policy that is a deterministic linear map plus Gaussian noise. [d:toy_check] Suppose at time $t$ the state is $s_t = [0, 0]$, the original high-level goal was $g_t = [1, 0]$, and the lower-level policy produced action $a_t = [0.9, 0.1]$ (close to $\mu^{lo}(s_t, g_t)$). [d:toy_check] Now the lower-level policy has been updated, and we want to find which candidate goal $\tilde{g}_t$ would make the current policy most likely to produce $a_t$. [d:toy_check] The log-probability is proportional to $-\frac{1}{2}\|a_t - \mu^{lo}(s_t, \tilde{g}_t)\|_2^2$, so we pick the $\tilde{g}_t$ that minimizes $\|a_t - \mu^{lo}(s_t, \tilde{g}_t)\|_2^2$. [s:031] We also verify the goal transition function: if $s_{t+1} = [0.5, 0.1]$, then $h(s_t, g_t, s_{t+1}) = s_t + g_t - s_{t+1} = [0.5, -0.1]$, meaning the remaining goal offset is updated correctly. [s:024]

```python
# [d:toy_check]
import numpy as np

# Toy lower-level policy: linear map from goal to action
# mu_lo(s, g) = s + g (identity-like mapping for simplicity)
def mu_lo(s, g):
    return s + g

# Toy scenario
s_t = np.array([0.0, 0.0])
g_t_original = np.array([1.0, 0.0])
a_observed = np.array([0.9, 0.1])  # action taken in the past

# Candidate goals (as in HIRO: sample around s_{t+c} - s_t, plus original and actual diff)
s_t_plus_1 = np.array([0.5, 0.1])
candidates = [g_t_original, s_t_plus_1 - s_t]
rng = np.random.RandomState(42)
for _ in range(8):
    candidates.append(s_t_plus_1 - s_t + rng.randn(2) * 0.1)

# Off-policy correction: pick g_tilde maximizing log-prob of a_observed
# log-prob proportional to -0.5 * ||a_observed - mu_lo(s_t, g_tilde)||^2
best_g_tilde = None
best_log_prob = -np.inf
for g_cand in candidates:
    action_pred = mu_lo(s_t, g_cand)
    log_prob = -0.5 * np.sum((a_observed - action_pred) ** 2)
    if log_prob > best_log_prob:
        best_log_prob = log_prob
        best_g_tilde = g_cand

# Verify: the best candidate should be close to a_observed (since mu_lo = s + g)
# a_observed = [0.9, 0.1], s_t = [0,0], so ideal g = [0.9, 0.1]
assert np.allclose(best_g_tilde, np.array([0.9, 0.1]), atol=0.15), \
    f"Best re-labeled goal {best_g_tilde} should approximate [0.9, 0.1]"

# Verify goal transition function: h(s_t, g_t, s_{t+1}) = s_t + g_t - s_{t+1}
g_next = s_t + g_t_original - s_t_plus_1
assert np.allclose(g_next, np.array([0.5, -0.1])), \
    f"Goal transition h should give [0.5, -0.1], got {g_next}"

print("All assertions passed.")
```

## 6. Verification & Where It Breaks
HIRO was validated on four environments: Ant Gather (standard navigation with bombs), Ant Maze (a widened $\supset$-shaped corridor), Ant Push (must push a block aside to reach a target), and Ant Fall (must push a block into a chasm to cross). [s:039] [s:040] [s:041] [s:042] In all tasks, HIRO learned successful policies from only a few million samples, while existing non-HRL methods could not solve these tasks at all. [s:002] [s:011] Ablations showed that using raw state observations as goals substantially outperformed learned embedding-space goals (as in FeUdal Networks), and that the off-policy correction was crucial—without it, off-policy HRL training failed on complex tasks. [s:026] [s:036] The method's generality comes from requiring no manual design of goal spaces, primitives, or controllable dimensions. [s:024] However, the off-policy correction is explicitly an approximation: it samples only 10 candidate goals rather than exhaustively searching the goal space, and the paper acknowledges alternative corrections exist. [s:031] [s:032] The approach also assumes the lower-level behavior policy is stochastic (e.g., DDPG with Gaussian noise), which is necessary for computing the log-probability used in the correction. [s:016] [s:031]
