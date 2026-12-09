---
schema_version: '2.1'
id: ARXIV-2012.07279
kind: solved_problem
title: 'A Reinforcement Learning Formulation of the Lyapunov Optimization: Application to Edge Computing
  Systems with Queue Stability'
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: cdaba6ff9d0898b7a95fff48df83ef8293dfa10a78c553e51654998e8ade8c49
one_sentence_insight: Encoding the queue-stability condition directly into the RL reward lets a model-free
  continuous-action agent replace per-step convex optimization while guaranteeing bounded queues.
the_trick: The queue-stability constraint (bounded time-average queue length) is mathematically linked
  to the RL objective of maximizing expected accumulated reward, so the drift-plus-penalty structure can
  be recast as a one-step-difference reward function. This lets a model-free SAC agent learn a policy
  that simultaneously minimizes cost and stabilizes queues without solving any optimization at execution
  time.
counterfactual: Without the stability-encoded reward, a naive RL agent optimizing only instantaneous cost
  would under-serve queues, causing unbounded queue growth and system collapse. The fallback to per-step
  DPP optimization becomes infeasible when the penalty function is non-convex or discontinuous.
enabling_conditions:
- System feasibility — average service rate must strictly exceed average arrival rate under some constant
  control policy
- State includes queue-plus-arrival (q_i + a_i) with one-step delay to ensure deterministic reward given
  state and action
- Continuous-action DRL algorithm (SAC) capable of learning high-granularity resource allocation without
  model knowledge
- Reward function derived from Lyapunov drift-plus-penalty structure cast in one-step-difference form
  compatible with discounted RL
problem_structure:
  objects: N task queues at an edge computing node, each with Poisson arrivals; continuous CPU allocation
    α_i(t) and bandwidth allocation β_i(t) per queue; cubic edge cost C_E(t) and linear cloud cost C_C(t);
    queue dynamics q_i(t+1) = [q_i(t) + a_i(t) − b_i(t)]⁺.
  unknown: A stationary policy π mapping queue-plus-arrival state to continuous resource allocation vectors
    (α, β) that minimizes time-averaged penalty cost while maintaining strong stability of all queues.
  constraints: Simplex constraints Σ α_i(t) ≤ 1 and Σ β_i(t) ≤ 1; non-negativity of queue lengths; causality
    enforced by one-step delay; system feasibility (service rate exceeds arrival rate).
  objective: Minimize the time-averaged expected penalty cost (edge CPU power plus cloud offloading cost)
    subject to strong stability of all N queues.
  regime: Finite N queues, continuous action space, single edge node serving multiple application types;
    no asymptotic regime — operates in steady-state stochastic system with Poisson arrivals.
  invariants: Total CPU allocation bounded by 1; total bandwidth bounded by 1; queue lengths remain non-negative;
    under feasibility, a stabilizing policy exists keeping time-average queue length bounded.
failed_attempts:
- approach: Drift-plus-penalty (DPP) algorithm from Lyapunov optimization
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: DPP requires solving a constrained optimization problem at every single time step, which
    becomes difficult or infeasible when the penalty function is non-convex, discontinuous, or otherwise
    complicated — as is the case with cubic CPU power cost across multiple cores.
  span: s:006
- approach: Prior RL works on edge computing using DQN with small discrete action sets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DQN with only 24 discrete actions severely limits the granularity of resource allocation
    decisions, making it impossible to finely tune continuous CPU and bandwidth splits across queues.
  span: s:015
operator_interface:
  requires:
  - A system with N queues whose dynamics are first-order difference equations driven by controllable
    departure rates
  - A feasibility condition that average service rate strictly exceeds average arrival rate under some
    constant control policy
  - A penalty (cost) function that may be non-convex or discontinuous in the control variables
  - A one-step-delayed observation of queue-plus-arrival state for causality
  produces:
  - A continuous-action policy that achieves near-optimal time-average penalty cost while guaranteeing
    strong stability of all queues
  - A model-free deployment mode requiring no per-step optimization at execution time
  conflicts_with:
  - Systems where the feasibility condition (average service rate exceeds average arrival rate) is violated,
    making stability impossible regardless of policy
  - Reward functions not carefully designed to encode the queue-stability condition, which can fail to
    stabilize queues
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A constrained sequential decision problem with a stability constraint on accumulated
    state variables is reduced to an unconstrained model-free reinforcement learning problem by encoding
    the stability condition into the reward function via a one-step-difference form derived from a drift-plus-penalty
    decomposition, then solving the resulting MDP with a continuous-action DRL algorithm.

    '
  before_state: 'A sequential decision problem over N coupled queues with simplex-constrained continuous
    actions, a non-convex or discontinuous penalty function, and a hard requirement that all queues remain
    strongly stable (bounded time-average length). The conventional solver requires per-step convex optimization
    of a drift-plus-penalty upper bound, which is infeasible when the penalty is non-convex.

    '
  obstacle: 'The per-step optimization of the drift-plus-penalty bound becomes intractable or infeasible
    when the penalty function is non-convex, discontinuous, or otherwise complex, and prior RL approaches
    are limited to small discrete action spaces that cannot express fine-grained continuous resource allocations.

    '
  transformation: '(1) Construct an MDP whose state includes queue-plus-arrival values (ensuring deterministic
    reward given state-action pair), whose action space is continuous, and whose reward function is derived
    from the drift-plus-penalty structure but cast as a one-step difference linking the queue-stability
    condition to the RL maximization objective. (2) Apply a model-free continuous-action DRL algorithm
    (SAC) to learn a policy that directly outputs continuous control actions without any per-step optimization
    at execution time.

    '
  invariant_exploited: 'The equivalence between the queue-stability condition (bounded expected time-average
    queue length) and the RL objective of maximizing expected accumulated reward, mediated by the Lyapunov
    drift-plus-penalty decomposition cast in one-step-difference form.

    '
  cost_paid: 'Offline training cost of the DRL agent through environment interaction (potentially substantial
    for complex systems); the learned policy is approximate rather than exact; the reward function must
    be carefully designed to encode stability, adding a design burden; the one-step-delay assumption for
    causality may not capture all real-time constraints.

    '
  preconditions:
  - System feasibility — average service rate strictly exceeds average arrival rate under some constant
    control policy
  - Queue dynamics are first-order difference equations with controllable departure rates
  - A one-step-delayed observation of queue-plus-arrival state is available for causality
  - The reward function is carefully designed to encode the queue-stability condition in one-step-difference
    form
  failure_modes:
  - If the system is infeasible (average arrival rate exceeds maximum service rate), no policy can maintain
    stability regardless of the learning algorithm
  - A poorly designed reward function that fails to properly encode the stability condition can lead to
    unbounded queue growth
  - Model-free learning may require substantial training time for high-dimensional or complex systems
  - The one-step-delay assumption may not capture all real-time constraints in practice
sources:
- id: ARXIV-2012.07279
  title: 'A Reinforcement Learning Formulation of the Lyapunov Optimization: Application to Edge Computing
    Systems with Queue Stability'
  url: https://arxiv.org/abs/2012.07279
solves:
- P-a-reinforcement-learning-formulation-of-the-lyapunov-opt
uses:
- lyapunov-drift-plus-penalty-framework
- soft-actor-critic-continuous-drl
- queue-stability-reward-encoding
breaks_obstacle:
- per-step-convex-optimization-infeasibility
- discrete-action-granularity-limitation
depends_on:
- id: ARXIV-1010.4820
  span: s:005
  reason: The drift-plus-penalty framework used as the baseline DPP algorithm is built on the Lyapunov
    drift inequality for stochastic network stability, which traces to the stochastic drift methodology
    established in that node.
combines_with:
- ARXIV-2311.17836
- ARXIV-2303.10243
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.58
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A carefully constructed MDP — with queue-plus-arrival state, continuous action space, and a reward function derived from the queue-stability condition — lets a model-free DRL agent (SAC) replace the per-step convex optimization of the drift-plus-penalty algorithm while still guaranteeing queue stability and near-optimal time-average cost. [s:004] [s:007] [s:008]
- **The Trick:** The key insight is that the queue-stability constraint (strong stability of all queues) can be encoded into the RL reward function by exploiting the relationship between the expected accumulated reward (the RL maximization goal) and the queue-stability condition, yielding a one-step-difference reward form suited to practical discounted RL. [s:008] [s:040]
- **Counterfactual:** Without this reward design, a naive RL agent optimizing only instantaneous cost would ignore queue buildup, leading to unbounded queue growth and system instability — the DPP algorithm's per-step optimization would be needed instead, which is infeasible for non-convex or discontinuous penalty functions. [s:006] [s:038]

## 1. What Was the Problem?
The paper addresses optimal resource allocation at an edge computing node that serves multiple application-type task queues. [s:017] The edge node must decide, at each time slot, how much CPU resource α_i(t) to allocate to each queue for local processing and how much bandwidth β_i(t) to use for offloading tasks to the cloud, subject to Σ α_i(t) ≤ 1 and Σ β_i(t) ≤ 1. [s:020] The objective is to minimize the time-averaged expected penalty cost — comprising edge CPU power consumption C_E(t) (cubic in clock frequency) and cloud offloading cost C_C(t) — while maintaining strong stability of all N queues. [s:035] [s:026] [s:027] Queue dynamics follow q_i(t+1) = [q_i(t) + a_i(t) − b_i(t)]⁺, where b_i(t) = α_i(t)f_E/w_i + β_i(t)B is the combined departure rate from local processing and cloud offloading. [s:021] The penalty function C_E(t) is a non-trivial cubic function of the allocated CPU frequency across N_E cores, making the per-step optimization non-convex in general. [s:026]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The conventional approach is the drift-plus-penalty (DPP) algorithm from Lyapunov optimization, which at each time step greedily minimizes the upper bound on the sum of the Lyapunov drift ΔL(t) and the penalty. [s:005] [s:036] [s:037] This requires solving a non-trivial optimization problem at every single time step, which becomes difficult or infeasible when the penalty function is complicated, non-convex, or discontinuous. [s:006] [s:038] The DPP algorithm is inherently instantaneous and greedy — it has no memory of past trajectories and must re-solve the optimization from scratch each slot. [s:038] Prior RL works on edge computing applied DQN with small discrete action sets (e.g., 24 actions total), which severely limits the granularity of resource allocation decisions. [s:015] No prior work addressed the resource allocation problem at the edge with queue stability as a formal constraint using continuous-action DRL. [s:010]

## 3. What Solution Worked
The authors propose a DRL-based approach to the Lyapunov optimization problem with three key contributions. [s:004] First, they construct a proper MDP by defining the state as the queue lengths including arrivals (q_i(t) + a_i(t)) and the action as the continuous resource allocation vectors (α(t), β(t)), ensuring a deterministic reward function that facilitates learning. [s:007] [s:041] [s:042] Second, they derive a class of reward functions that simultaneously enforce queue stability and penalty minimization, based on the relationship between the queue-stability condition and the expected accumulated reward, cast in a one-step-difference form compatible with practical discounted RL. [s:008] Third, they apply the Soft-Actor-Critic (SAC) algorithm — a continuous-action model-free DRL method — to learn the resource allocation policy. [s:009] [s:040] Once trained, the policy operates without any per-step optimization, handling general non-convex and discontinuous penalty functions. [s:004]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **System modeling:** The edge node has N task queues (one per application type), with Poisson arrivals a_i(t), CPU allocation α_i(t), and bandwidth allocation β_i(t) as control variables, subject to simplex constraints. [s:017] [s:020] Queue dynamics are q_i(t+1) = [q_i(t) + a_i(t) − (α_i(t)f_E/w_i + β_i(t)B)]⁺. [s:021]
2. **Cost modeling:** Edge cost C_E(t) is cubic in the per-core clock frequency (dynamic power P_D = κf³), and cloud cost C_C(t) depends on the offloaded workload. [s:026] [s:027] The total penalty C_E(t) + C_C(t) is generally non-convex in the control variables. [s:004]
3. **MDP construction:** The state is defined as (q_i(t) + a_i(t)) for all i, with a one-step delay for causality — the agent observes the current queue-plus-arrival and chooses actions that take effect in the next slot. [s:041] [s:042] This ensures the reward is deterministic given the state and action. [s:007]
4. **Reward design:** The reward function is derived from the Lyapunov drift-plus-penalty structure but cast as a one-step difference, linking the queue-stability condition (bounded time-average queue length) to the RL objective of maximizing accumulated reward. [s:008] [s:040]
5. **Learning:** SAC, a model-free continuous-action DRL algorithm, is used to learn the policy without knowledge of the state transition probability P. [s:009] [s:040] The trained policy directly outputs continuous α(t) and β(t) values without solving any optimization at execution time. [s:004]

## 5. Concrete Walkthrough / Core Equation
Consider a toy system with N=2 application types, f_E=10 cycles/s, w_1=w_2=1 cycle/bit, B=5 bits/s, and a simplified linear cost C(t) = α_1(t) + α_2(t) + β_1(t) + β_2(t). [d:toy_check] The queue dynamics are q_i(t+1) = [q_i(t) + a_i(t) − (α_i(t)·10 + β_i(t)·5)]⁺. [d:toy_check] The DPP algorithm would minimize ΔL(t) + V·C(t) at each step by solving a constrained optimization. [d:toy_check] The DRL approach instead learns a policy π(s) → (α, β) that maximizes discounted reward r(s,a) = −C(t) − V·max(0, q_i(t)+a_i(t) − b_i(t))², where the second term penalizes queue growth to enforce stability. [d:toy_check] We verify that a greedy "minimize cost only" policy causes queue explosion, while a stability-aware policy keeps queues bounded. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy setup: N=2 queues, f_E=10, w=1, B=5
f_E, B, w = 10, 5, 1
N = 2

# Deterministic constant arrivals (no randomness)
a = np.full(N, 3.0)  # 3 bits/s per queue

# Policy 1: Greedy cost-minimizer (under-serves queues -> instability)
q1 = np.zeros(N)
for t in range(200):
    alpha = np.array([0.05, 0.05])  # minimal CPU allocation
    beta = np.array([0.05, 0.05])   # minimal bandwidth
    b = alpha * f_E / w + beta * B  # departure = 0.05*10 + 0.05*5 = 0.75
    q1 = np.maximum(0, q1 + a - b)

# Policy 2: Stability-aware (allocate enough to drain queues)
q2 = np.zeros(N)
for t in range(200):
    # Proportional control with gain 0.1: departure = 0.1*(q+a)*f_E
    # At steady state: 0.1*(q+3)*10 = 3 => q = 0
    alpha = np.clip(0.1 * (q2 + a), 0, 0.5)
    beta = np.clip(1.0 - alpha.sum(), 0, 0.5) * np.ones(N) / N
    b = alpha * f_E / w + beta * B
    q2 = np.maximum(0, q2 + a - b)

# Greedy policy: departure=0.75 < arrival=3.0, so queues grow unbounded
assert np.mean(q1) > 10.0, f"Greedy queues should be large, got mean={np.mean(q1):.1f}"
# Stability-aware policy: gain 0.1 gives departure >= 3.0, queues stay near 0
assert np.mean(q2) < 1.0, f"Stability-aware queues should be near zero, got mean={np.mean(q2):.1f}"
print(f"Greedy mean queue: {np.mean(q1):.1f}, Stability-aware mean queue: {np.mean(q2):.1f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The paper validates the approach through numerical experiments on the edge computing system, demonstrating that the SAC-trained DRL policy successfully minimizes the time-averaged penalty cost while maintaining queue stability for all queues. [s:009] [s:004] The approach handles non-convex and discontinuous penalty functions that would break the DPP algorithm's per-step optimization. [s:004] However, the method relies on the reward function being carefully designed to encode the queue-stability condition — a poorly designed reward could fail to stabilize queues. [s:008] [s:040] The approach assumes the system is feasible (average service rate strictly exceeds average arrival rate for some constant control policy); if the system is infeasible, no policy can maintain stability regardless of the learning algorithm. [s:036] The one-step delay assumption for causality is necessary but may not capture all real-time constraints in practice. [s:041] The method is model-free, so it does not require knowledge of the state transition probability, but this also means it must learn the dynamics through interaction, which could require substantial training time for complex systems. [s:040]
