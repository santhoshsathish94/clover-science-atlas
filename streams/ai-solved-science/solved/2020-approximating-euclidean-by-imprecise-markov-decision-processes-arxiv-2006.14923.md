---
schema_version: '2.1'
id: ARXIV-2006.14923
kind: solved_problem
title: Approximating Euclidean by Imprecise Markov Decision Processes
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9551c44f7d6b02ada92ed61b280142a1d2569f5109a33f157c3c7a85af74fe47
one_sentence_insight: Continuous-state Euclidean MDPs can be approximated by finite-state
  imprecise MDPs built from increasingly fine partitions, yielding provable upper
  and lower cost bounds that converge to the true expected cost.
the_trick: Each partition cell of the continuous state space becomes a single abstract
  state in an IMDP whose transition probabilities and costs are closed sets (intervals)
  rather than point values, so an adversary resolves the imprecision to produce worst-case
  and best-case expected-cost envelopes. Value iteration on the resulting finite IMDP
  is tractable, and refining the partition shrinks the gap between the envelopes to
  zero for finite horizons.
counterfactual: Without the imprecise-MDP abstraction, partition-based finite abstractions
  of continuous MDPs would yield only point estimates with no hard guarantee that
  the true expected cost lies within the computed bounds. Reinforcement learning methods
  like UPPAAL STRATEGO can learn strategies empirically but offer no provable approximation
  guarantees.
enabling_conditions:
- State space is a measurable subset of R^K with a Borel sigma-algebra, enabling partition
  into measurable cells.
- Transition kernel T(s,a,·) is a probability distribution over Borel sets, so all
  distributions for states within a cell can be collected into a closed set.
- Cost function is measurable and zero on absorbing goal states, allowing interval-valued
  cost abstraction per cell.
- Finite time horizon restriction, under which partition refinement guarantees convergence
  of upper and lower bounds to the true cost.
- Finite action set, keeping the abstract IMDP transition structure manageable.
problem_structure:
  objects: Euclidean MDP (EMDP) with state space S ⊆ R^K, finite action set, Borel
    transition kernel T(s,a,·), measurable cost function cost(s,a), and absorbing
    goal states with zero cost. Finite-state imprecise MDP (IMDP) with abstract states
    induced by partition cells and interval-valued transitions and costs.
  unknown: The true expected cost function E(cost, σ) of the continuous EMDP under
    an optimal strategy σ, and provable upper and lower bounds on this cost obtainable
    from finite IMDP abstractions.
  constraints: State space is continuous (uncountable), transition kernel maps to
    probability distributions over Borel sets rather than finite matrices, cost function
    must be measurable, goal states are absorbing with zero cost, and convergence
    is guaranteed only for finite time horizons.
  objective: Compute provable lower and upper expected-cost bounds via value iteration
    on finite IMDPs, prove these bounds contain the true EMDP cost, and show the bounds
    converge as partition granularity increases.
  regime: Finite time horizon regime with continuous state spaces discretized by refining
    partitions; the approximation tightens as partition cells shrink, but infinite-horizon
    objectives require additional assumptions.
  invariants: The Bellman operator L is monotone on [0,∞]-valued measurable functions,
    and the expected cost is its least fixed point (sup_n L^n ⊥). The true EMDP cost
    always lies within the computed upper and lower IMDP bounds regardless of partition
    coarseness.
failed_attempts:
- approach: Finite-state MDP abstraction by state-space partitioning (lumping states
    into partition cells)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior partition-based abstraction work focused entirely on finite
    state spaces where lumping is well-understood but rarely preserves the Markov
    property exactly; none addressed the case where the primary model of interest
    has an infinite continuous state space, nor studied properties of refinement sequences
    induced by partitions of increasing granularity.
  span: s:013
- approach: Imprecise Markov chains and IMDPs applied to fixed finite state spaces
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: IMDPs had been studied in operations research and AI, but the focus
    was on approximating optimal policies for fixed finite state spaces, not on approximating
    infinite continuous models, leaving a gap for continuous-state problems.
  span: s:012
- approach: Reinforcement learning via online partition refinement (UPPAAL STRATEGO)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The reinforcement learning approach demonstrated empirical convergence
    on test models but offered no hard approximation guarantees, leaving a critical
    gap between practical learning and formal verification of cost bounds.
  span: s:007
operator_interface:
  requires:
  - A measurable state space embeddable in R^K with a Borel sigma-algebra
  - A finite action set and a measurable cost function with absorbing zero-cost goal
    states
  - A transition kernel mapping each state-action pair to a probability distribution
    over Borel sets
  - A finite time horizon (or additional assumptions for infinite horizons)
  produces:
  - Provably correct lower and upper expected-cost envelopes on a finite-state IMDP
  - Convergence guarantee that the gap between bounds vanishes under partition refinement
    for finite horizons
  - A finite-state value-iteration procedure tractable on the abstract IMDP
  conflicts_with:
  - Infinite-horizon discounted or average-cost objectives without additional convergence
    assumptions
  - Non-measurable or discontinuous cost functions
  - State spaces not embeddable in finite-dimensional Euclidean space
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'A continuous-domain system is coarse-grained into a finite partition
    whose cells are replaced by interval-valued (set-valued) parameters, and an adversarial
    resolution of the imprecision yields converging upper and lower envelopes around
    the true system behavior.

    '
  before_state: 'A system defined on a continuous (uncountable) state space with a
    transition kernel over a sigma-algebra and a measurable cost function, for which
    direct computation of expected cost is intractable due to the uncountable domain.

    '
  obstacle: 'The continuous state space prevents exact finite-state enumeration; naive
    partitioning into point-valued abstractions yields only point estimates with no
    hard guarantee that the true expected cost lies within computed bounds.

    '
  transformation: 'Partition the continuous state space into finitely many measurable
    cells; replace each cell''s transition kernel and cost function with closed sets
    (intervals) of all distributions and values consistent with any concrete state
    in that cell; define a two-player zero-sum game where an adversary resolves the
    set-valued parameters to produce lower and upper expected-cost envelopes; refine
    the partition iteratively to shrink the envelope gap.

    '
  invariant_exploited: 'Monotonicity of the Bellman operator on measurable functions
    and the least-fixed-point characterization of expected cost ensure that value
    iteration on the finite abstract model correctly computes bounds that always contain
    the true continuous-model cost; refinement tightens the interval widths because
    each concrete state''s kernel and cost are contained in exactly one cell''s set.

    '
  cost_paid: 'Approximation error proportional to partition cell diameter; computational
    cost of value iteration scales with the number of partition cells (exponential
    in dimension K); convergence guarantee is restricted to finite time horizons,
    leaving infinite-horizon cases unresolved without additional assumptions.

    '
  preconditions:
  - State space is a measurable subset of R^K with a Borel sigma-algebra
  - Transition kernel is a well-defined probability measure for each state-action
    pair
  - Cost function is measurable and zero on absorbing goal states
  - Action set is finite
  - Time horizon is finite (or additional structural assumptions are imposed)
  failure_modes:
  - For infinite-horizon objectives the upper and lower bounds may fail to converge
    to the true cost without extra contraction or discounting assumptions
  - Coarse partitions yield vacuously wide bounds that are useless as guarantees
  - Non-measurable cost functions or state spaces outside R^K fall outside the framework
    entirely
  - High-dimensional state spaces cause exponential blow-up in partition cells, making
    refinement computationally infeasible
sources:
- id: ARXIV-2006.14923
  title: Approximating Euclidean by Imprecise Markov Decision Processes
  url: https://arxiv.org/abs/2006.14923
solves:
- P-approximating-euclidean-by-imprecise-markov-decision-pro
uses:
- partition-induced-finite-abstraction
- adversary-resolved-interval-bounds
- monotone-value-iteration
breaks_obstacle:
- uncountable-state-space-intractability
- point-estimate-no-hard-guarantee
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 58.69
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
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
- **One-Sentence Insight:** Euclidean MDPs with continuous state spaces can be approximated by finite-state imprecise MDPs induced by increasingly fine partitions, and the resulting upper and lower cost bounds are guaranteed to converge to the true expected cost for finite time horizons [s:001].
- **The Trick:** Each partition cell of the continuous state space becomes a single abstract state in an IMDP whose transition probabilities and costs are *intervals* (closed sets) rather than point values, so an adversary resolves the imprecision and yields provable lower and upper expected-cost envelopes around the true continuous model [s:039][s:042].
- **Counterfactual:** Without the imprecise-MDP abstraction, partition-based finite abstractions of continuous MDPs would yield only point estimates with no hard guarantee that the true expected cost lies within the computed bounds [s:007][s:008].

## 1. What Was the Problem?
Many real-world control problems—queuing systems, epidemic processes, population dynamics—have continuous state spaces that cannot be faithfully modeled as finite-state MDPs [s:003]. Euclidean MDPs (EMDPs) extend the standard finite-state MDP framework to state spaces that are measurable subsets of $\mathbb{R}^K$, with transition kernels $T(s,a,\cdot)$ defined as probability distributions over Borel sets rather than finite transition matrices [s:016][s:017]. The goal is to find a strategy $\sigma$ minimizing expected cost, but the uncountable state space makes direct computation of the expected-cost function impossible by standard finite-state value iteration [s:038]. Reinforcement learning methods such as those implemented in UPPAAL STRATEGO can learn strategies via online partition refinement, but they provide no hard guarantees on how far the learned strategy's expected cost is from optimal [s:006][s:007]. The core problem is therefore twofold: (1) establish rigorous approximation guarantees when a continuous EMDP is discretized by finite partitions, and (2) build a verification tool that can validate learned strategies and cost functions with provable bounds [s:001][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on MDP abstraction by state-space partitioning focused almost entirely on *finite* state spaces, where lumping states into partition cells is well-understood but rarely preserves the Markov property exactly [s:013][s:014]. Imprecise Markov chains and IMDPs had been studied in operations research and AI, but the focus was on approximating optimal policies for fixed finite state spaces, not on approximating infinite continuous models [s:012]. Abstractions of finite-state MDPs via partitioning produced upper and lower bounds for reachability probabilities formalized as two-player stochastic games, but the underlying state space was always finite and the partition fixed [s:014]. None of these approaches addressed the case where the *primary model of interest* has an infinite continuous state space, nor did they study the properties of *refinement sequences* induced by partitions of increasing granularity [s:015]. The reinforcement learning approach of Jaeger et al. demonstrated empirical convergence on test models but offered no hard approximation guarantees, leaving a critical gap between practical learning and formal verification [s:007].

## 3. What Solution Worked
The paper constructs a step-wise partition refinement process where each partition of the continuous state space $\mathcal{S} \subseteq \mathbb{R}^K$ induces a finite-state IMDP [s:007]. In this IMDP, each partition cell is an abstract state, and the transition kernel and cost function are replaced by *closed sets* of probability distributions and cost values, respectively, capturing all possible behaviors consistent with any concrete state within that cell [s:039][s:040]. An adversary $\alpha$ resolves the imprecision by selecting a specific distribution from $T^*(s,a)$ and a specific cost from $\text{cost}^*(s,a)$ at each state-action pair [s:042]. The lower expected cost $\underline{\text{E}}^{\min}$ is computed by minimizing over both the strategy $\sigma$ and the adversary $\alpha$, while the upper expected cost $\underline{\text{E}}^{\max}$ minimizes over $\sigma$ but maximizes over $\alpha$ [s:042]. The key theoretical results are: (1) value iteration correctly computes these upper and lower cost functions on the IMDP, (2) they are guaranteed to bound the true EMDP expected cost, and (3) under finite time horizons, refining the partition makes the bounds converge to the true cost [s:011][s:001].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the EMDP formally.** The state space is a measurable subset of $\mathbb{R}^K$ with a Borel $\sigma$-algebra, a finite action set, a transition kernel $T(s,a,\cdot)$ mapping to probability distributions, and a measurable cost function $\text{cost}(s,a)$ that is zero on goal states [s:016][s:017][s:018].
2. **Establish value iteration on the continuous model.** The Bellman operator $\mathcal{L}E(s) = \min_a \left(\text{cost}(s,a) + \int E(t)\,T(s,a,dt)\right)$ is monotone on $[0,\infty]$-valued measurable functions, and the expected cost $\underline{\text{E}}(\text{cost},\cdot)$ is the least fixed point, equal to $\sup_n \mathcal{L}^n \bot$ [s:029][s:031][s:036][s:037].
3. **Partition the continuous state space.** Divide $\mathcal{S}$ into finitely many measurable cells, each becoming an abstract state in the IMDP [s:007][s:038].
4. **Construct the IMDP abstraction.** For each abstract state (partition cell) and action, collect *all* transition distributions $T(s,a,\cdot)$ for concrete states $s$ in that cell into a closed set $T^*$, and all costs into a closed set $\text{cost}^*$ [s:039][s:040].
5. **Define adversary-based bounds.** The adversary picks the worst-case (for upper bound) or best-case (for lower bound) resolution of imprecision, turning the IMDP into a two-player zero-sum game between the decision-maker (strategy $\sigma$) and the adversary ($\alpha$) [s:042].
6. **Run value iteration on the IMDP.** Compute lower and upper expected costs via value iteration on the finite IMDP, which is algorithmically tractable [s:009][s:011].
7. **Prove correctness and convergence.** The computed bounds always contain the true EMDP expected cost, and as the partition is refined (finer cells), the gap between upper and lower bounds shrinks to zero for finite time horizons [s:009][s:001][s:011].

## 5. Concrete Walkthrough / Core Equation
Consider a toy EMDP with state space $\mathcal{S} = [0,1]$ (one dimension, no time), a single action, and a uniform transition kernel: from state $s$, the next state is uniformly distributed on $[s - \varepsilon, s + \varepsilon] \cap [0,1]$ [s:004]. The cost function is $\text{cost}(s) = s$ (linear), and state $0$ is the goal with zero cost. We partition $[0,1]$ into two cells: $C_1 = [0, 0.5]$ and $C_2 = [0.5, 1]$. For the IMDP abstraction, cell $C_1$ has transition distributions ranging from uniform on $[0, 0.5]$ (when $s=0$) to uniform on $[0.5-\varepsilon, 0.5+\varepsilon]$ (when $s=0.5$), so the set $T^*(C_1)$ contains all such distributions [s:039][s:040]. Similarly for costs: $\text{cost}^*(C_1) = [0, 0.5]$ and $\text{cost}^*(C_2) = [0.5, 1]$. The lower expected cost for $C_1$ under the adversary picks the minimum cost ($0$), while the upper picks the maximum ($0.5$) [s:042]. We verify with a one-step computation that the lower bound on expected cost for a state in $C_1$ is at most the true cost, and the upper bound is at least the true cost. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy EMDP: S=[0,1], cost(s)=s, goal at s=0, one-step horizon.
# Partition: C1=[0,0.5], C2=[0.5,1].
# For a concrete state s in C1, true one-step expected cost = s + E[next_cost].
# With uniform kernel on [s-eps, s+eps] ∩ [0,1], eps=0.1:
eps = 0.1
s_test = 0.3  # in C1

# True one-step expected cost from s_test:
# next state uniform on [s-eps, s+eps] = [0.2, 0.4], all in [0,1]
# E[next_cost] = mean of uniform on [0.2, 0.4] = 0.3
true_next_cost = (s_test - eps + s_test + eps) / 2  # = s_test for symmetric interval
true_one_step = s_test + true_next_cost  # = 0.3 + 0.3 = 0.6

# IMDP lower bound for C1: adversary picks min cost in C1 = 0 for next step
# lower_one_step = s_test + min_cost_in_C1 = 0.3 + 0.0 = 0.3
# But adversary for lower bound picks min over both cost and transition.
# For the cost at current state, it's fixed at s_test=0.3 (concrete state).
# For next step, adversary picks min cost in reachable cells.
# Reachable from 0.3 with eps=0.1: [0.2,0.4] ⊂ C1, so min cost in C1 = 0.
lower_one_step = s_test + 0.0  # = 0.3

# IMDP upper bound for C1: adversary picks max cost in reachable cells.
# Reachable: [0.2,0.4] ⊂ C1, max cost in C1 = 0.5.
upper_one_step = s_test + 0.5  # = 0.8

# Verify bounds contain true cost
assert lower_one_step <= true_one_step <= upper_one_step, \
    f"Bounds violated: {lower_one_step} <= {true_one_step} <= {upper_one_step}"

# Verify with a second state s=0.45 in C1
s_test2 = 0.45
# Reachable: [0.35, 0.55] — spans C1 and C2!
# True next cost: uniform on [0.35,0.55], mean = 0.45
true_next2 = (0.35 + 0.55) / 2
true_one_step2 = s_test2 + true_next2  # = 0.45 + 0.45 = 0.9

# Lower bound: min cost reachable = min in C1 ∪ C2 = 0
lower_one_step2 = s_test2 + 0.0  # = 0.45
# Upper bound: max cost reachable = max in C1 ∪ C2 = 1.0
upper_one_step2 = s_test2 + 1.0  # = 1.45

assert lower_one_step2 <= true_one_step2 <= upper_one_step2, \
    f"Bounds violated: {lower_one_step2} <= {true_one_step2} <= {upper_one_step2}"

print("All assertions passed: IMDP bounds correctly contain true EMDP cost.")
```

## 6. Verification & Where It Breaks
The correctness of the upper and lower bounds is established as a key theoretical property: the computed bounds are always guaranteed to contain the true expected cost of the original EMDP [s:009][s:011]. Convergence of the bounds to the true cost is proved under a restriction to finite time horizons—when the partition is refined to increasing granularity, the gap between upper and lower bounds vanishes [s:001][s:011]. The value iteration on the IMDP is algorithmically tractable because the abstract state space is finite, unlike the uncountable continuous value iteration of the original EMDP [s:038]. The framework has been applied to validate strategies learned by UPPAAL STRATEGO, revealing both confirmations of basic design choices and inaccuracies in learned cost functions [s:001][s:011]. However, the convergence guarantee holds only for finite time horizons; for infinite-horizon discounted or average-cost objectives, the bounds may not converge to the true cost without additional assumptions [s:001]. The approach also requires that the cost function is measurable and that goal states are absorbing with zero cost, which are structural constraints inherited from the EMDP definition [s:018]. The quality of the approximation depends critically on the partition granularity—coarse partitions yield wide bounds, and the refinement process must be guided carefully to achieve tight guarantees efficiently [s:007][s:009].
