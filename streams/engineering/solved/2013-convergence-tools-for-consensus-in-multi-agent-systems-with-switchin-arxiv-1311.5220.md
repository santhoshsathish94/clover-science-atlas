---
schema_version: '2.1'
id: ARXIV-1311.5220
kind: solved_problem
title: Convergence Tools for Consensus in Multi-Agent Systems with Switching Topologies
year: 2013
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2180b35a154d819b9434cb176783bea39807e61b38212e3cc1d29932c412bbc4
one_sentence_insight: Two complementary Lyapunov-type theorems—one built on a scalar
  max-function of individual agent states, the other on a pairwise max-function—guarantee
  asymptotic consensus under switching topologies without requiring convexity of the
  dynamics.
the_trick: 'Instead of imposing a convexity condition on each agent''s dynamics, the
  authors construct two classes of Lyapunov-like functions: the first aggregates individual
  agent states via a scalar max-function f_{V,m}(x) = max_j V(x_j), and the second
  aggregates pairwise disagreements via f_{W,m,m}(x) = max_{(i,j)} W(x_i, x_j). The
  upper Dini derivative of these max-functions reduces to the maximum of time-derivatives
  over only the agents (or pairs) achieving the maximum, which transforms the consensus
  problem into showing that the worst-case agent''s value is decreasing—a far weaker
  requirement than global convexity.'
counterfactual: Without these two function classes, one would be forced to rely on
  convexity assumptions (inward-pointing condition relative to the convex hull of
  neighbor states), which fail when the control law involves nonlinear scaling of
  agent states rather than just pairwise differences. The prior framework cannot certify
  consensus in such cases, leaving a gap in the theory of distributed control under
  switching topologies.
enabling_conditions:
- Each agent dynamics function is Lipschitz in state uniformly in time on a compact
  region, ensuring existence and uniqueness of solutions.
- The switching signal satisfies a dwell-time lower bound tau_D > 0 to prevent chattering,
  and optionally an upper bound tau_U to ensure sufficient topology mixing.
- The interconnection topology is uniformly strongly connected (first theorem) or
  uniformly quasi-strongly connected (second theorem) over bounded time windows.
- Agent states remain in a compact set D for the first theorem's strong attractiveness
  guarantee.
problem_structure:
  objects: n agents with continuous-time states x_i(t) in R^m, a finite set of Lipschitz
    dynamics functions F indexed by a piecewise right-continuous switching signal
    sigma(t), and associated directed interconnection graphs G_k for each topology.
  unknown: A Lyapunov-like certificate (scalar or pairwise max-function) whose Dini
    derivative is negative outside the consensus set, proving asymptotic convergence
    of all agent states to a common value.
  constraints: Switching signal must satisfy dwell-time lower bound tau_D > 0 (and
    optionally upper bound tau_U). Topology must be uniformly strongly or quasi-strongly
    connected over bounded windows. Each dynamics function must be Lipschitz in x
    uniformly in t on a compact set.
  objective: Prove asymptotic consensus (all agent states converge to the same value)
    or uniform asymptotic stability of the consensus manifold under switching topologies
    without convexity assumptions on the dynamics.
  regime: Continuous-time, finite-agent, finite-dimensional state space with time-varying
    switching topologies; the regime is asymptotic (t -> infinity) under dwell-time-constrained
    switching.
  invariants: 'The average of agent states is preserved under the linear consensus
    dynamics (sum-preserving Laplacian structure). The consensus set A = {(c, c, ...,
    c) : c in R^m} is invariant once reached. The max-function f_{V,m} or f_{W,m,m}
    is non-increasing along trajectories when the Lyapunov conditions hold.'
failed_attempts:
- approach: Convexity-based consensus proofs requiring inward-pointing condition relative
    to the convex hull of neighbor states
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The convexity condition holds only for linear or convex-type dynamics
    where the right-hand side is inward-pointing relative to the convex hull of neighbors;
    it breaks down when the control law involves nonlinear scaling of agent states
    rather than just pairwise differences, making it impossible to certify consensus
    in those cases.
  span: s:008
- approach: Graph-Laplacian methods restricted to linear agent dynamics
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Much of the earlier work focused on linear dynamics and graph-Laplacian
    spectral methods, which do not extend to the broad class of nonlinear agent dynamics
    considered here, leaving a gap in the theoretical toolkit for nonlinear consensus
    under switching topologies.
  span: s:007
operator_interface:
  requires:
  - A finite set of agents with states in a common metric space
  - A switching signal with a positive dwell-time lower bound
  - Uniform (quasi-)strong connectivity of the interconnection topology over bounded
    time windows
  - Each mode's dynamics function is Lipschitz in state uniformly in time on a compact
    region
  produces:
  - Asymptotic convergence of all agent states to a common value (consensus manifold)
  - A Lyapunov-type certificate (max-aggregate function) whose Dini derivative is
    negative outside the consensus set
  conflicts_with:
  - Topologies that switch faster than the dwell-time lower bound (chattering destabilizes)
  - Topologies that are never connected over any bounded window (no information flow)
  - Agent dynamics that are not Lipschitz on the relevant compact set (existence/uniqueness
    fails)
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'Construct two classes of max-aggregate Lyapunov functions—one over
    individual agent scalar

    potentials, one over pairwise disagreement functions—whose upper Dini derivatives
    reduce to

    the maximum derivative among the active (max-achieving) agents or pairs, thereby
    certifying

    contraction toward the consensus manifold under switching interconnection topologies
    without

    requiring convexity of the dynamics.

    '
  before_state: 'A collection of n agents with states in R^m, coupled through a directed
    interconnection

    topology that switches over time among a finite set of modes, each mode satisfying
    only

    uniform (quasi-)strong connectivity over bounded windows with a dwell-time lower
    bound.

    '
  obstacle: 'Prior consensus guarantees relied on a convexity (inward-pointing) condition
    on the dynamics

    relative to the convex hull of neighbor states, which fails when the control law
    involves

    nonlinear scaling of agent states rather than pairwise differences; graph-Laplacian
    spectral

    methods are restricted to linear dynamics and do not extend to general nonlinear
    agent

    dynamics under switching topologies.

    '
  transformation: '(1) Define a scalar potential V on the state space and form the
    max-aggregate

    f_{V,m}(x) = max_j V(x_j), or a pairwise disagreement function W and form

    f_{W,m,m}(x) = max_{(i,j)} W(x_i, x_j). (2) Compute the upper Dini derivative
    of the

    max-aggregate, which equals the maximum of the time-derivatives over the set of
    agents (or

    pairs) achieving the maximum. (3) Show this derivative is negative whenever the
    consensus

    set has not been reached, using the uniform connectivity condition to ensure that
    every

    agent (or a root-reaching chain) eventually receives information. (4) Conclude
    via Lyapunov''s

    second method that the max-aggregate decreases to zero, i.e., all agents converge
    to a common

    state.

    '
  invariant_exploited: 'The max-function identity: the upper Dini derivative of a
    pointwise maximum of finitely many

    differentiable functions equals the maximum of their derivatives restricted to
    the active

    (max-achieving) index set. This reduces a high-dimensional consensus problem to
    tracking a

    single scalar that contracts, regardless of the dimension m of individual agent
    states.

    '
  cost_paid: 'Requires a dwell-time lower bound on switching (excluding arbitrarily
    fast chattering);

    requires uniform connectivity over bounded windows (excluding permanently disconnected

    topologies); requires Lipschitz continuity of each mode''s dynamics on a compact
    set;

    the first theorem additionally requires compactness of the agent-state domain.

    '
  preconditions:
  - Finite set of agents with states in a common finite-dimensional space
  - Switching signal with positive dwell-time lower bound tau_D > 0
  - Union interconnection graph is uniformly strongly connected (Theorem 1) or uniformly
    quasi-strongly connected (Theorem 2) over bounded time windows
  - Each mode's dynamics function is Lipschitz in state uniformly in time on a compact
    region
  failure_modes:
  - Switching faster than the dwell-time lower bound causes chattering and potential
    destabilization
  - Topology never connected over any bounded window prevents information propagation
    to all agents
  - Non-Lipschitz dynamics on the relevant compact set break existence/uniqueness
    of solutions
  - Without compactness of the state domain, the first theorem's strong attractiveness
    guarantee fails
  - Under only quasi-strong connectivity, the stronger attractiveness property is
    lost (only uniform asymptotic stability is guaranteed)
sources:
- id: ARXIV-1311.5220
  title: Convergence Tools for Consensus in Multi-Agent Systems with Switching Topologies
  url: https://arxiv.org/abs/1311.5220
solves:
- P-convergence-tools-for-consensus-in-multi-agent-systems-w
uses:
- max-function-aggregation-over-indexed-subsystem-states
- upper-dini-derivative-of-max-reduces-to-max-of-active-subset-derivatives
- dwell-time-constrained-switching-signal
- uniform-connectivity-over-bounded-time-windows
breaks_obstacle:
- convexity-assumption-on-dynamics-rhs
- graph-laplacian-method-restricted-to-linear-dynamics
- instantaneous-connectivity-requirement
depends_on: []
combines_with:
- W2107396783
- ARXIV-1906.00731
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 54.85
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
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Two complementary Lyapunov-type theorems—one built on a scalar function of individual agent states, the other on a pairwise-state function—guarantee asymptotic consensus in multi-agent systems whose interconnection topologies switch over time, without requiring convexity of the dynamics [s:003].
- **The Trick:** Instead of imposing a convexity condition on the right-hand side of each agent's dynamics, the authors construct two classes of Lyapunov-like functions: the first class uses $f_{V,m}(x) = \max_{j \in \mathcal{V}} V(x_j)$ to show strong attractiveness of the consensus set under uniform strong connectivity, while the second class uses $f_{W,m,m}(x) = \max_{(i,j)} W(x_i, x_j)$ to show uniform asymptotic stability under the weaker uniform quasi-strong connectivity condition [s:031][s:009].
- **Counterfactual:** Without these two function classes, one would be forced to rely on convexity assumptions (inward-pointing condition relative to the convex hull of neighbor states), which fail in cases such as nonlinear scaling of agent states in consensus control laws [s:011][s:008].

## 1. What Was the Problem?

The problem is to design a distributed control law for a system of $n$ agents, each with state $x_i(t) \in \mathbb{R}^m$, such that all agent states converge to the same value (consensus), even when the interconnection topology among agents switches over time [s:006]. The dynamics are continuous-time and can be nonlinear, described by $\dot{x} = f(t,x) = \tilde{f}_{\sigma(t)}(t - \gamma_\sigma(t), x)$, where $\sigma(t)$ is a piecewise right-continuous switching signal selecting among a finite set of functions $\mathcal{F}$ [s:020]. The switching signal must satisfy dwell-time constraints: a positive lower bound $\tau_D$ between consecutive switches, and optionally an upper bound $\tau_U$ [s:016][s:017]. The core challenge is to guarantee consensus under switching topologies without requiring the interconnection graph to be connected at every instant—only that it is uniformly (quasi-)strongly connected over bounded time windows [s:012][s:030].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on consensus for multi-agent systems largely relied on convexity assumptions: if the right-hand side of each agent's dynamics is inward-pointing relative to the convex hull of its own and its neighbors' states, then asymptotic consensus is guaranteed [s:008]. This approach, used in works by Lin, Moreau, and Shi, works well for linear or convex-type dynamics but breaks down when the control law involves nonlinear scaling of agent states rather than just pairwise differences [s:011]. For example, if the consensus control law scales the states themselves (not just the differences), the convexity condition no longer holds, and the prior framework cannot certify consensus [s:011]. Additionally, much of the earlier work focused on linear dynamics and graph-Laplacian methods, which do not extend to the broad class of nonlinear agent dynamics considered here [s:007]. The bottleneck was the lack of a Lyapunov-based tool flexible enough to handle both nonlinear dynamics and switching topologies under weaker connectivity assumptions.

## 3. What Solution Worked

The authors propose two theorems, both rooted in Lyapunov's second method, that complement each other [s:003]. The **first theorem** uses a scalar function $V: \mathbb{R}^m \to \mathbb{R}$ and constructs the aggregate function $f_{V,m}(x) = \max_{j \in \mathcal{V}} V(x_j)$, which captures the worst-case agent state [s:031]. Under the assumption that the interconnection topology is uniformly strongly connected and agents remain in a compact set, this theorem guarantees a strong form of attractiveness of the consensus set [s:003][s:010]. The **second theorem** uses a pairwise function $W: \mathbb{R}^m \times \mathbb{R}^m \to \mathbb{R}$ and constructs $f_{W,m,m}(x) = \max_{(i,j)} W(x_i, x_j)$, which captures the worst-case disagreement between any pair of agents [s:031]. Under the weaker assumption of uniform quasi-strong connectivity, this theorem guarantees uniform asymptotic stability of the consensus manifold [s:003][s:010]. The key mechanism is the use of the upper Dini derivative of these max-functions, which reduces to the maximum of the time-derivatives over the set of agents (or pairs) achieving the maximum [s:033][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the switching dynamics.** The system consists of $n$ agents with states $x_i(t) \in \mathbb{R}^m$, evolving as $\dot{x} = \tilde{f}_{\sigma(t)}(t - \gamma_\sigma(t), x)$, where $\sigma(t)$ selects among a finite set $\mathcal{F}$ of continuous-in-$t$, Lipschitz-in-$x$ functions, with dwell-time lower bound $\tau_D > 0$ and optionally upper bound $\tau_U$ [s:015][s:020].

2. **Define connectivity conditions.** Each function $\tilde{f}_k \in \mathcal{F}$ is associated with a directed graph $\mathcal{G}_k$. The topology is uniformly strongly connected if there exists $T^\sigma > 0$ such that the union graph $\mathcal{G}([t, t+T^\sigma))$ is strongly connected for all $t$; uniformly quasi-strongly connected relaxes this to requiring a rooted spanning tree [s:030][s:027].

3. **Construct the Lyapunov-like functions.** For the first theorem, define $f_{V,m}(x) = \max_{j \in \mathcal{V}} V(x_j)$ where $V: \mathbb{R}^m \to \mathbb{R}$ is continuously differentiable. For the second theorem, define $f_{W,m,m}(x) = \max_{(i,j)} W(x_i, x_j)$ where $W: \mathbb{R}^m \times \mathbb{R}^m \to \mathbb{R}$ is continuously differentiable [s:031].

4. **Compute the Dini derivative.** The upper Dini derivative of $f_{V,m}$ along trajectories equals $\max_{i \in \mathcal{I}_V(t,t)} \frac{d}{dt} V(x_i(t))$, i.e., the maximum derivative among the agents currently achieving the max [s:033][s:034]. This reduces the consensus problem to showing that the worst-case agent's $V$-value is decreasing.

5. **Apply Lyapunov's second method.** If the Dini derivative is negative whenever consensus has not been reached (i.e., outside the consensus set), then the max-value decreases, driving all agents toward consensus. The first theorem yields strong attractiveness under uniform strong connectivity; the second yields uniform asymptotic stability under uniform quasi-strong connectivity [s:003][s:010].

6. **Handle switching.** The dwell-time constraints ensure that no topology persists too briefly (avoiding chattering) and optionally that no topology persists too long (ensuring sufficient mixing). Lemma 2 shows that any switching signal with $\tau_U$ can be replaced by one with $\tau_U' = 2\tau_D$ without changing the dynamics, simplifying analysis [s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a toy system of $n=3$ agents in $\mathbb{R}^1$ with linear consensus dynamics $\dot{x}_i = \sum_{j \in \mathcal{N}_i} (x_j - x_i)$ under a fixed strongly connected topology. The consensus set is $\mathcal{A} = \{(c,c,c) : c \in \mathbb{R}\}$. We use $V(x) = x^2$ and compute $f_{V,m}(x) = \max_j x_j^2$. The Dini derivative at the agent achieving the max is $\frac{d}{dt} x_i^2 = 2 x_i \dot{x}_i$. If agent $i$ has the largest $|x_i|$, its dynamics pull it toward its neighbors, reducing $|x_i|$, hence $f_{V,m}$ decreases [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 3 agents, fixed topology: ring (strongly connected)
# Laplacian for ring graph on 3 nodes
L = np.array([[ 2, -1, -1],
              [-1,  2, -1],
              [-1, -1,  2]], dtype=float)

# Initial states
x0 = np.array([3.0, -1.0, 0.5])

# Simulate dx/dt = -L x using Euler method
dt = 0.01
T = 20.0
steps = int(T / dt)
x = x0.copy()

def f_V_m(x):
    """max_j V(x_j) with V(x) = x^2"""
    return np.max(x**2)

max_vals = []
for _ in range(steps):
    dxdt = -L @ x
    x = x + dt * dxdt
    max_vals.append(f_V_m(x))

# Verify: f_{V,m} is non-increasing (consensus drives max V down)
# Check that the max value at the end is strictly less than at the start
assert max_vals[-1] < max_vals[0], "f_{V,m} should decrease toward consensus"

# Verify consensus: all agents converge to the same value
assert np.allclose(x, x.mean(), atol=1e-3), "All agents should reach consensus"

# Verify the average is preserved (consensus value = average of initial states)
assert np.isclose(x.mean(), x0.mean(), atol=1e-6), "Average should be preserved"

print("Toy check passed: consensus achieved, f_{V,m} decreased, average preserved.")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The first theorem requires **uniform strong connectivity** and that agents remain in a **compact set** $\mathcal{D}$; if the topology is only quasi-strongly connected (a rooted spanning tree but not fully connected), the first theorem's strong attractiveness guarantee does not apply, and one must fall back on the second theorem [s:003][s:030]. The second theorem requires the weaker uniform quasi-strong connectivity but yields only **uniform asymptotic stability** of the consensus set, not the stronger attractiveness property [s:010]. Both theorems require dwell-time lower bounds $\tau_D > 0$ to prevent chattering; without this, the switching could destabilize the system [s:016]. The framework also requires that each function $\tilde{f}_k$ is Lipschitz in $x$ uniformly in $t$ on a compact region containing the origin, ensuring existence and uniqueness of solutions [s:015]. The convexity-based approaches from prior work can be recovered as a special case by combining both theorems, but the new framework strictly extends applicability to cases like nonlinear state scaling where convexity fails [s:009][s:011].
