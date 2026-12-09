---
schema_version: '2.1'
id: ARXIV-1102.1256
kind: solved_problem
title: Stochastic Optimal Multi-Modes Switching with a Viscosity Solution Approach
year: 2011
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d67b81e09c3c9e0c554ab67a055b82e9a0e8701191e9d90f03d0af8a60f4efaf
one_sentence_insight: The value functions for optimal multi-mode switching form the
  unique viscosity solution to a coupled system of variational PDE inequalities with
  inter-connected obstacles.
the_trick: The proof couples a probabilistic Verification Theorem—expressed via Snell
  envelopes of backward stochastic differential equations—with a PDE viscosity solution
  framework, bridging the two worlds through the Markovian structure of the underlying
  state process. This allows each mode's obstacle to depend on other modes' value
  functions while still establishing uniqueness via dynamic programming and polynomial-growth
  estimates.
counterfactual: Without the viscosity solution approach, the inter-connected obstacle
  system cannot be handled by classical PDE comparison principles, and uniqueness
  of the value function vector would remain unproven. The fixed-point coupling between
  modes prevents direct application of standard viscosity comparison theorems.
enabling_conditions:
- Switching costs are non-negative (g_ij >= 0) rather than strictly positive, with
  round-trip cost condition g_ij + g_ji > alpha > 0 to prevent infinite oscillation.
- The state process X_t is a Markov diffusion with Lipschitz coefficients, enabling
  the probabilistic-to-PDE bridge.
- Running profits and switching costs satisfy a polynomial growth condition |v_i(t,x)|
  <= C(1 + |x|^gamma).
problem_structure:
  objects: A finite-horizon stochastic control problem with m discrete modes, a Markov
    diffusion state process X_t, mode-dependent running profit functions psi_i(t,x),
    and pairwise switching cost functions g_ij(t,x) >= 0.
  unknown: The vector of value functions (v^1, ..., v^m), each giving the maximal
    expected profit starting in mode i at state (t,x), and the optimal switching strategy
    (stopping times and mode choices).
  constraints: Switching costs are non-negative but may be zero; round-trip costs
    must satisfy g_ij + g_ji > alpha > 0; value functions must be continuous with
    polynomial growth; the active mode is piecewise constant on [0,T].
  objective: Maximize total expected profit over [0,T] by choosing optimal switching
    times and target modes, and prove the value function is the unique viscosity solution
    to the coupled PDE system.
  regime: Finite horizon [0,T], finite number of modes m, general Markov diffusion
    state with possibly degenerate diffusion coefficient, switching costs possibly
    zero (relaxed regime).
  invariants: The Snell envelope recursion for each mode's value process Y^i_t is
    preserved; the inter-connected obstacle structure v_i = max_{j != i}(-g_ij + v_j)
    is maintained; the terminal condition v_i(T,x) = 0 holds.
failed_attempts:
- approach: Djehiche et al. probabilistic solution requiring strictly positive switching
    costs
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The approach required switching costs to be strictly positive (g_ij
    > alpha > 0), which rules out realistic scenarios where switching between certain
    modes is nearly free, and does not extend to the relaxed non-negative cost regime.
  span: s:008
- approach: El Asri and Hamadène PDE approach under strict positivity constraint
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The PDE approach operated under the same strict positivity constraint
    on switching costs, preventing it from handling the case where g_ij can be zero
    and the inter-connected obstacle system becomes a fixed-point coupling that blocks
    standard viscosity comparison theorems.
  span: s:008
- approach: Hamadène and Zhang backward SDEs with oblique reflections
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: While this approach relaxed the condition to g_ij >= 0, in the general
    case the optimal strategy may not exist, meaning the problem is ill-posed without
    additional structure such as the round-trip cost condition or viscosity uniqueness
    framework.
  span: s:009
operator_interface:
  requires:
  - A finite set of m modes with pairwise switching costs g_ij >= 0 satisfying round-trip
    positivity g_ij + g_ji > alpha > 0
  - Underlying state process X_t is a Markov diffusion with Lipschitz coefficients
  - Running profit psi_i and switching costs g_ij satisfy polynomial growth condition
  produces:
  - A unique continuous viscosity solution (v^1,...,v^m) to a system of m variational
    PDE inequalities with interconnected obstacles
  - An optimal admissible switching strategy (tau*, xi*) achieving the supremum of
    expected profit with finitely many switches
  conflicts_with:
  - Round-trip switching cost condition g_ij + g_ji > alpha violated (allows infinite
    oscillation at zero net cost)
  - Coefficients of the diffusion fail Lipschitz continuity
  - Running profit or switching costs grow faster than polynomially
operator_card:
  operator_class: fixed_point_or_contraction
  abstract_form: 'A system of m mutually coupled obstacle problems is shown to admit
    a unique viscosity solution by proving that the vector of value functions is the
    fixed point of a coupled Snell-envelope operator, then transferring uniqueness
    from the probabilistic dynamic programming principle to the PDE viscosity framework.

    '
  before_state: 'm interdependent decision problems, each with its own value function,
    coupled through obstacle conditions where each obstacle depends on all other modes''
    value functions; switching costs may be zero, permitting infinitely many transitions
    in finite time.

    '
  obstacle: 'The inter-connected obstacle structure (each mode''s obstacle is a function
    of all other modes'' values) prevents direct application of standard PDE comparison
    principles, and without strict cost separation the optimal strategy may not exist
    or may require infinitely many switches.

    '
  transformation: '(1) Characterize each mode''s value function via a Snell envelope
    recursion (probabilistic fixed point over stopping times). (2) Bridge to PDE via
    the Markov property, yielding a system of m variational inequalities with interconnected
    obstacles. (3) Prove uniqueness of the viscosity solution in the class of continuous
    polynomial-growth functions using the dynamic programming principle, establishing
    the coupled system as a well-posed fixed point.

    '
  invariant_exploited: 'The Markov structure of the underlying state process provides
    the algebraic bridge between the probabilistic Snell-envelope fixed point and
    the PDE viscosity solution, allowing the dynamic programming principle to enforce
    uniqueness where classical comparison theorems fail due to inter-mode coupling.

    '
  cost_paid: 'Requires polynomial growth bounds on all profit and cost functions,
    Lipschitz continuity of diffusion coefficients, and the round-trip cost condition
    g_ij + g_ji > alpha > 0 to prevent degenerate infinite oscillation; uniqueness
    is established only in the restricted class of continuous functions with polynomial
    growth.

    '
  preconditions:
  - Finite number of modes m with pairwise switching costs satisfying g_ij >= 0 and
    round-trip positivity g_ij + g_ji > alpha > 0
  - Underlying state process is a Markov diffusion with Lipschitz drift and diffusion
    coefficients
  - Running profit and switching costs satisfy polynomial growth conditions
  failure_modes:
  - Round-trip cost condition violated, allowing zero-cost oscillation between two
    modes and rendering the optimal strategy ill-posed (infinitely many switches in
    finite time)
  - Diffusion coefficients not Lipschitz, breaking the Markov-to-PDE bridge and viscosity
    uniqueness argument
  - Super-polynomial growth of profit or cost functions, placing the value function
    outside the uniqueness class
sources:
- id: ARXIV-1102.1256
  title: Stochastic Optimal Multi-Modes Switching with a Viscosity Solution Approach
  url: https://arxiv.org/abs/1102.1256
solves:
- P-stochastic-optimal-multi-modes-switching-with-a-viscosit
uses:
- snell_envelope_dynamic_programming
- viscosity_solution_uniqueness
- markovian_bridge_probabilistic_to_pde
breaks_obstacle:
- interconnected_obstacle_system_without_strict_cost_separation
- nonexistence_of_optimal_strategy_under_zero_switching_cost
depends_on: []
combines_with:
- ARXIV-2604.17457
- W1991113069
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 51.34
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The vector of value functions for the optimal multi-modes switching problem is the unique viscosity solution to a system of $m$ variational partial differential inequalities with inter-connected obstacles, where each obstacle depends on the value functions of all other modes [s:002].
- **The Trick:** The proof couples a probabilistic Verification Theorem—expressed via Snell envelopes—with a PDE viscosity solution framework, bridging the two worlds through the Markovian structure of the underlying state process [s:011].
- **Counterfactual:** Without the viscosity solution approach, the inter-connected obstacle system (where each mode’s obstacle depends on other modes’ values) cannot be handled by classical PDE methods, and uniqueness would remain unproven [s:017].

## 1. What Was the Problem?

A power plant operates in $m$ discrete production modes (e.g., lower, middle, intensive), earning instantaneous profit $\psi_i(t,X_t)\,dt$ in mode $i$, where $X_t$ is a stochastic price process [s:004]. Switching from mode $i$ to mode $j$ incurs a cost $g_{ij}(t,X_t) \geq 0$, which may depend on the current market state [s:004]. The manager must decide both *when* to switch (stopping times $\tau_n$) and *to which mode* (random variable $\xi_n$), forming an admissible strategy $(\delta, \xi)$ [s:028]. The objective is to maximize total expected profit over a finite horizon $[0,T]$, where $u_t$ tracks the active mode at each time [s:029]. The key difficulty is that switching costs are only assumed non-negative ($g_{ij} \geq 0$), not strictly bounded away from zero, which allows the possibility of infinitely many switches in finite time [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Djehiche et al. solved the multi-modes switching problem probabilistically but required switching costs to be *strictly* positive ($g_{ij} > \alpha > 0$), which rules out realistic scenarios where switching between certain modes is nearly free [s:008]. The PDE approach of El Asri and Hamadène also operated under this strict positivity constraint [s:008]. Hamadène and Zhang relaxed the condition to $g_{ij} \geq 0$ using backward SDEs with oblique reflections, but in the general case the optimal strategy may not exist—meaning the problem is ill-posed without additional structure [s:009]. The core bottleneck is that when $g_{ij}$ can be zero, the inter-connected obstacle system (each mode’s obstacle depends on other modes’ value functions) creates a fixed-point coupling that prevents direct application of standard viscosity comparison theorems [s:017].

## 3. What Solution Worked

The paper proves existence of an optimal strategy under the relaxed condition $g_{ij} \geq 0$ by combining two tools [s:010]. First, a probabilistic Verification Theorem characterizes the value function $Y^i_t$ via a system of Snell envelope equations: each $Y^i_t$ equals the essential supremum over stopping times of the running profit plus the best switching option net of costs [s:032]. Second, when the state $X_t$ is a Markov diffusion, the paper shows that $(v^1,\dots,v^m)$—the deterministic counterparts of $Y^i$—satisfy a system of $m$ variational PDE inequalities with inter-connected obstacles [s:011]:

$$\min\!\Big\{v_i - \max_{j\neq i}\{-g_{ij}+v_j\},\; -\partial_t v_i - \mathcal{A}v_i - \psi_i\Big\} = 0, \quad v_i(T,x)=0$$

The paper then proves uniqueness of the viscosity solution in the class of continuous functions with polynomial growth [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the strategy space.** An admissible strategy is a pair $(\delta,\xi)$ of non-decreasing stopping times and mode choices, with the active mode $u_t$ piecewise constant on $[0,T]$ [s:028].
2. **Establish the Verification Theorem.** Assume $m$ processes $Y^i$ satisfy the Snell envelope recursion [s:032]. Then $Y^1_0$ equals the supremum of $J(\delta,u)$ over all admissible strategies [s:033].
3. **Construct the optimal strategy.** Define stopping times $\tau^*_n$ as the first time the current mode’s value equals the best switching option net of costs [s:034]. The mode at each switch is chosen to maximize $-g_{ij}+Y^j$ [s:035].
4. **Prove finiteness under integrability.** If the expected total switching cost is finite, or if $g_{ij}$ is constant, the optimal strategy involves finitely many switches [s:037].
5. **Connect to PDEs via Markov structure.** When $X_t$ solves an SDE with coefficients $b,\sigma$, the value functions $v^i(t,x) = Y^i_t$ satisfy the system of variational PDE inequalities [s:016].
6. **Prove viscosity uniqueness.** Using the dynamic programming principle and estimates on the optimal strategy, the paper shows the viscosity solution is unique among continuous functions of polynomial growth [s:012].

## 5. Concrete Walkthrough / Core Equation

Consider a toy system with $m=2$ modes, no running profit ($\psi_i=0$), constant switching costs $g_{12}=c_1>0$ and $g_{21}=c_2>0$, and no diffusion ($\mathcal{A}=0$) [d:toy_check]. The PDE system reduces to:

$$\min\!\big\{v_i - (-g_{ij}+v_j),\; -\partial_t v_i\big\} = 0, \quad v_i(T)=0$$

Since $\partial_t v_i \leq 0$ and $v_i(T)=0$, the value functions are non-increasing in $t$ [d:toy_check]. The obstacle condition gives $v_1 = \max(0, -c_1+v_2)$ and $v_2 = \max(0, -c_2+v_1)$ [d:toy_check]. At any time $t$, the fixed point is $v_1=v_2=0$ (never switch, since switching costs exceed any gain), which verifies the PDE system has the trivial solution when costs are strictly positive and profits are zero [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two-mode system, constant costs, no profit, no diffusion
c1, c2 = 1.0, 2.0  # g_{12}, g_{21} > 0
# Fixed point: v1 = max(0, -c1 + v2), v2 = max(0, -c2 + v1)
v1, v2 = 0.0, 0.0
for _ in range(100):
    v1_new = max(0.0, -c1 + v2)
    v2_new = max(0.0, -c2 + v1)
    if abs(v1_new - v1) < 1e-12 and abs(v2_new - v2) < 1e-12:
        break
    v1, v2 = v1_new, v2_new

# Both should converge to 0 (no profitable switching)
assert v1 == 0.0 and v2 == 0.0, f"Expected (0,0), got ({v1},{v2})"
```

## 6. Verification & Where It Breaks

The solution is verified through three pillars: (1) the Verification Theorem confirms $Y^1_0$ is the true supremum of expected profit [s:033]; (2) the constructed strategy $(\delta^*,u^*)$ achieves this supremum with finite expected switching cost [s:037]; (3) uniqueness of the viscosity solution is established in the class of continuous functions with polynomial growth condition $|v_i(t,x)| \leq C(1+|x|^\gamma)$ [s:014]. The approach breaks down if the polynomial growth condition on $\psi_i$ and $g_{ij}$ is violated, or if the diffusion coefficient $\sigma$ fails to be Lipschitz [s:014]. Additionally, the condition $g_{ij}+g_{ji}>\alpha>0$ (switching back and forth is not free) is essential to prevent infinite oscillation between two modes at zero net cost [s:015]. Without this round-trip cost condition, the optimal strategy may require infinitely many switches in finite time, rendering the problem ill-posed [s:009].
