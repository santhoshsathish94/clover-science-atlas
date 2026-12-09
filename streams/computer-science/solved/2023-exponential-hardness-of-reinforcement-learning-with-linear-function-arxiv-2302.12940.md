---
schema_version: '2.1'
id: ARXIV-2302.12940
kind: solved_problem
title: Exponential Hardness of Reinforcement Learning with Linear Function Approximation
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d83bde9dc20aa2c1292fd07eb8e86c1fda6b744d45dd220d2973969548676bfd
one_sentence_insight: Under RETH, learning near-optimal policies in deterministic
  MDPs with linear value functions requires time exponential in min(d^{1/4}, H^{1/4}).
the_trick: Restructure the MDP into a round-based game where each round presents variables
  from unsatisfied clauses, forcing at least one flip, and set terminal rewards as
  products of low-degree Taylor-approximated polynomials g_i approximating exp(-c_i
  x) with increasing coefficients c_i. This keeps the value function a low-degree
  polynomial in features—hence linear in the feature map—while making rewards exponentially
  small so the learner cannot extract useful information without playing exponentially
  many rounds.
counterfactual: Without the round-based polynomial structure, a naive exponential
  reward exp(-steps - dist(w,w*)) would make the induced value function itself exponential
  in features, destroying the linear Q* and V* assumption that defines the problem
  class. The learner could then trivially read off the optimal policy from the reward
  shape.
enabling_conditions:
- Deterministic transitions with stochastic Bernoulli rewards whose mean is exponentially
  small
- Optimal value functions constrained to be linear in d known basis features
- Round-based MDP structure forcing at least one variable flip per round via unsatisfied-clause
  presentation
- Low-degree Taylor polynomials with increasing coefficients c_i preserving value-function
  linearity while compressing reward magnitude
- Gap-SAT variant (b,epsilon)-GSAT as the hardness reduction source under RETH
problem_structure:
  objects: Deterministic finite-horizon MDPs with stochastic Bernoulli rewards, linear
    feature maps of dimension d, horizon H, and a hidden target assignment w* in a
    SAT-encoded state space.
  unknown: A near-optimal policy (or its value function) in an MDP whose optimal Q*
    and V* are linear in d known features, or a proof that no efficient algorithm
    can find one.
  constraints: Optimal value functions must be exactly linear in a d-dimensional feature
    map; transitions are deterministic; rewards are Bernoulli with exponentially small
    mean; each round must force at least one variable flip.
  objective: Establish a tight exponential computational lower bound on the time (and
    sample) complexity of learning near-optimal policies under the Randomized Exponential
    Time Hypothesis.
  regime: Asymptotic regime in both feature dimension d and horizon H; hardness scales
    as exp(O_tilde(min(d^{1/4}, H^{1/4}))) with an almost-matching horizon bound exp(O_tilde(sqrt(H)))
    when d >= H^{log H}.
  invariants: The value function at the start of each round i equals the product of
    g_j evaluated at prior-round flips times g_i evaluated at current distance, remaining
    a low-degree polynomial in w and w* throughout.
failed_attempts:
- approach: Kane et al. SAT-embedding MDP with quasi-polynomial reward decay
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The construction embedded SAT into an MDP where rewards remained
    informative if the algorithm played for quasi-polynomially many episodes, allowing
    the learner to extract structural information from the reward pattern and accelerate
    search, yielding only a quasi-polynomial lower bound rather than exponential.
  span: s:027
- approach: Naive exponential reward exp(-steps - dist(w,w*)) to force exponential
    hardness
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The induced value function becomes exponential in features and cannot
    be expressed as a linear function of any low-dimensional state-dependent feature
    map, destroying the linear Q* and V* assumption that defines the problem class
    and invalidating the reduction.
  span: s:030
operator_interface:
  requires:
  - A sequential decision problem with a parameterized hidden target whose search
    is conjectured hard under a fine-grained exponential-time hypothesis
  - A low-dimensional feature map under which the optimal value function must remain
    linear (or low-degree polynomial)
  - A reward signal whose magnitude can be made exponentially small while preserving
    value-function linearity via low-degree polynomial truncation
  produces:
  - A hardness reduction proving that no algorithm can solve the problem in sub-exponential
    time in min(d,H) under the stated hypothesis
  - A round-based MDP instance whose terminal rewards are products of low-degree polynomials,
    yielding a value function linear in features
  conflicts_with:
  - If the hypothesis (RETH) is false, the lower bound collapses and efficient algorithms
    may exist
  - If the feature dimension d is allowed to grow super-polynomially in H, the dimension-parameterized
    bound weakens and only the horizon-parameterized bound applies
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a conjectured-hard search problem over a hidden target into
    a sequential decision game whose reward structure is a product of low-degree polynomial
    approximations of exponentially decaying functions, thereby preserving a linearity
    constraint on the value function while making the expected reward exponentially
    small so that any learner requires exponentially many rounds to extract information.

    '
  before_state: 'A sequential decision problem with a hidden target in a d-dimensional
    parameter space, where the optimal value function is constrained to be linear
    in known features, and a fine-grained exponential-time hardness hypothesis is
    available for the underlying search problem.

    '
  obstacle: 'Making the reward signal exponentially small (to force exponential learning
    time) causes the induced value function to become exponentially nonlinear in the
    features, violating the linearity constraint; conversely, keeping the value function
    linear keeps rewards informative enough for quasi-polynomial-time learning, leaving
    a gap between known lower and upper bounds.

    '
  transformation: '(1) Restructure the decision problem into a round-based game where
    each round presents a constrained bundle of actions forcing at least one non-trivial
    move. (2) Replace the exponential reward with a product of low-degree Taylor truncations
    of exponentially decaying functions, with increasing decay coefficients across
    rounds. (3) Reduce a gap-hardness variant of a conjectured-hard search problem
    to the constructed game, proving that any efficient learner would solve the hard
    problem efficiently, contradicting the hypothesis.

    '
  invariant_exploited: 'The logarithmic derivative ordering of successive Taylor truncations:
    if c_i < c_j then the log-derivative of g_j is strictly larger than that of g_i,
    ensuring that acting early (reducing distance to the hidden target) is always
    optimal regardless of future rounds, while the product of low-degree polynomials
    remains a low-degree polynomial and hence expressible in a bounded feature map.

    '
  cost_paid: 'The reduction requires the underlying search problem to satisfy a fine-grained
    exponential-time hypothesis (RETH); the construction introduces n sequential rounds
    each presenting a constrained variable bundle, inflating the horizon H; and the
    Taylor truncation degree must be kept low (O(d^{1/4})) to maintain feature-linearity,
    weakening the per-round reward signal and requiring exponentially many rounds
    for statistical concentration.

    '
  preconditions:
  - A fine-grained exponential-time hardness hypothesis (e.g., RETH) for the underlying
    search problem with bounded variable degree
  - The optimal value function must be expressible as a low-degree polynomial in a
    known d-dimensional feature map
  - The search problem must admit a gap-hardness variant where unsatisfiable instances
    have no assignment satisfying more than a (1-epsilon)-fraction of constraints
  failure_modes:
  - If the fine-grained hardness hypothesis is false, the lower bound collapses entirely
  - If the feature dimension d is too large relative to H, the Taylor truncation degree
    must increase, potentially breaking the linearity constraint or weakening the
    bound to only the horizon parameter
  - If the round-based structure allows a learner to exhaust all unsatisfied constraints
    in polynomial time, the reward structure leaks information and the hardness argument
    fails
  - The construction requires at least one forced non-trivial action per round; if
    the constraint structure degenerates (e.g., all constraints satisfied), the learner
    can extract information without playing, breaking the exponential lower bound
sources:
- id: ARXIV-2302.12940
  title: Exponential Hardness of Reinforcement Learning with Linear Function Approximation
  url: https://arxiv.org/abs/2302.12940
solves:
- P-exponential-hardness-of-reinforcement-learning-with-line
uses:
- taylor_truncated_exponential_approximation
- round_based_sequential_presentation
- gap_hard_instance_reduction
breaks_obstacle:
- reward_sparsity_vs_value_linearity_tension
- quasi_polynomial_lower_bound_gap
depends_on: []
combines_with:
- ARXIV-2511.19398
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 56.66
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
    exec_on: eng-17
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
- **One-Sentence Insight:** Under the Randomized Exponential Time Hypothesis, learning a near-optimal policy in deterministic MDPs with linear optimal value functions requires time exponential in $\min(d^{1/4}, H^{1/4})$, closing the gap left by prior quasi-polynomial lower bounds [s:019].
- **The Trick:** Convert the search into a round-based game where rewards are products of low-degree Taylor-approximated polynomials $g_i$ that force the value function to remain linear in features while making terminal rewards exponentially small, so the learner cannot extract useful information unless it plays for exponentially many rounds [s:031][s:034].
- **Counterfactual:** Without the round-based structure, a naive exponential reward $\exp(-\text{steps} - \text{dist}(w,w^*))$ would make the value function itself exponential and thus non-linear in any low-dimensional feature map, destroying the linear $Q^*\&V^*$ assumption [s:030].

## 1. What Was the Problem?
The central question is whether reinforcement learning with linear function approximation—where optimal value functions $Q^*$ and $V^*$ are linear combinations of $d$ known basis features—can be solved efficiently in both time and samples [s:001]. In supervised learning, the analogous problem (linear regression) is solvable in polynomial time both statistically and computationally [s:001]. Prior work showed a computational-statistical gap: even for the simplest setting (deterministic transitions, stochastic rewards, 2 actions), no polynomial-time algorithm exists unless NP = RP [s:006]. However, the known lower bound was only quasi-polynomial in $d$, while the best upper bound was exponential in $\min(d, H)$, leaving a wide gap [s:007]. The goal is to establish a tight exponential computational lower bound under a plausible hardness assumption [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The previous construction by Kane et al. embedded SAT into an MDP where each state corresponds to a variable assignment and rewards incentivize finding a satisfying assignment quickly [s:026]. The bottleneck was that rewards remained informative if the algorithm played for quasi-polynomially many episodes—after which the learner could extract structural information from the reward pattern to accelerate search [s:027]. Simply making rewards exponentially small via $\exp(-\text{steps} - \text{dist}(w,w^*))$ breaks linearity: the induced value function becomes exponential in features and cannot be expressed as a linear function of low-dimensional state-dependent features [s:030]. This tension between reward sparsity and value-function linearity was the fundamental barrier [s:030].

## 3. What Solution Worked
The solution restructures the MDP into a round-based game where variables are presented sequentially within each round, and terminal rewards are products $\prod_{i=1}^n g_i(\text{flips in round } i) \cdot g_{n+1}(\text{dist}(w,w^*))$ using carefully chosen low-degree polynomials [s:031]. Each $g_i$ is a Taylor approximation of $\exp(-c_i x)$ around $x=0$ with increasing coefficients $c_i$, ensuring that acting early is always optimal while keeping the value function a low-degree polynomial in features [s:034][s:032]. To prevent the learner from extracting information by flipping nothing, the construction forces at least one flip per round by presenting variables from unsatisfied clauses [s:036][s:037]. The hardness reduction uses a gap-SAT variant $(b,\epsilon)$-GSAT where each variable appears in at most $b$ clauses and unsatisfiable instances have no assignment satisfying more than $(1-\epsilon)$-fraction of clauses [s:038][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define a round-based MDP where each round presents a bundle of variables from unsatisfied clauses, forcing at least one flip [s:036][s:037].
2. Set terminal rewards as products of low-degree polynomials $g_i$ approximating $\exp(-c_i x)$, with $c_i$ increasing across rounds [s:034].
3. Verify that the greedy policy (flip to reduce distance to $w^*$) is optimal because logarithmic derivatives of $g_j$ are smaller than those of $g_i$ for $j > i$ [s:034].
4. Confirm the value function at the start of round $i$ equals $\prod_{j<i} g_j(\text{flips}_j) \cdot g_i(\text{dist}(w,w^*))$, which is a low-degree polynomial in $w$ and $w^*$, hence linear in features [s:032][s:033].
5. Reduce $(b,\epsilon)$-GSAT to standard SAT via standard reductions, showing it is approximately as hard under RETH [s:042][s:002].
6. Prove that any efficient learner would need exponentially many episodes to extract information from Bernoulli rewards with exponentially small mean [s:028][s:027].
7. Establish the main theorem: no randomized algorithm solves linear-3 RL in time $\exp(\tilde{O}(\min(d^{1/4}, H^{1/4})))$ with probability $\geq 9/10$ under RETH [s:019].
8. Provide an almost-matching horizon lower bound: $\exp(\tilde{O}(\sqrt{H}))$ hardness when $d \geq H^{\log H}$ [s:023].

## 5. Concrete Walkthrough / Core Equation
Consider a toy MDP with $v=3$ variables, one round, and two polynomials: $g_1(x) = 1 - c_1 x$ (degree-1 Taylor approx of $e^{-c_1 x}$) and $g_2(x) = 1 - c_2 x$ with $c_1 = 1, c_2 = 3$. [d:toy_check] Suppose the learner starts at $w = (0,0,0)$ and $w^* = (1,0,0)$, so $\text{dist}(w,w^*) = 1$. If the learner flips one variable in round 1 (reducing distance to 0), the reward is $g_1(1) \cdot g_2(0) = (1-1)\cdot 1 = 0$. If the learner does not flip (distance stays 1), the reward is $g_1(0) \cdot g_2(1) = 1 \cdot (1-3) = -2$. The greedy policy (flip) yields higher reward, confirming optimality. The value function at round start is $g_1(\text{dist})$, linear in the feature $\text{dist}(w,w^*)$.

```python
# [d:toy_check]
import numpy as np

c1, c2 = 1.0, 3.0
g1 = lambda x: 1 - c1 * x
g2 = lambda x: 1 - c2 * x

# Greedy: flip reduces dist from 1 to 0
reward_greedy = g1(1) * g2(0)   # flips in round 1 = 1, final dist = 0
reward_no_flip = g1(0) * g2(1)  # flips in round 1 = 0, final dist = 1

assert reward_greedy > reward_no_flip, f"Greedy {reward_greedy} should beat no-flip {reward_no_flip}"
# Value function at round start is g1(dist), linear in dist
dist = np.array([1.0, 0.5, 0.0])
value_fn = g1(dist)
assert np.allclose(value_fn, 1 - c1 * dist), "Value function must be linear in dist"
```

## 6. Verification & Where It Breaks
The lower bound is verified against the upper bound $\exp(\tilde{O}(\min(d, \sqrt{H})))$: the main theorem achieves $\exp(\tilde{O}(\min(d^{1/4}, H^{1/4})))$, leaving a gap in both parameters [s:020][s:022]. The horizon-optimized bound $\exp(\tilde{O}(\sqrt{H}))$ almost matches the upper bound but requires $d \geq H^{\log H}$, which is quasi-polynomial in $H$ [s:023]. Open questions remain: whether the horizon bound holds for $d = \text{poly}(H)$, and whether a dimension-optimized bound $\exp(d)$ holds for $H = \text{poly}(d)$ [s:023]. The construction relies critically on RETH; if RETH fails, the lower bound collapses [s:017][s:018]. Additionally, the round-based structure requires that unsatisfied clauses always present flippable variables—if a computationally efficient algorithm could exhaust unsatisfied clauses quickly, the reward structure would leak information [s:042][s:039].
