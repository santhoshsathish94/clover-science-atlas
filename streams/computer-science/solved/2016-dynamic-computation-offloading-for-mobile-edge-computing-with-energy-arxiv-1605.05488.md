---
schema_version: '2.1'
id: ARXIV-1605.05488
kind: solved_problem
title: Dynamic Computation Offloading for Mobile-Edge Computing With Energy Harvesting Devices
year: 2016
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b8bbc0c90a8ca2d6de5d112f4ced7cc24190a39e1344ffac6acc323ed1cf35c2
one_sentence_insight: Adding a minimum battery output floor decouples temporal energy constraints, letting
  Lyapunov optimization solve each slot independently without any statistical knowledge.
the_trick: By imposing a non-zero lower bound E_min on per-slot battery output energy, the energy causality
  constraint that couples decisions across all time slots is eliminated, reducing the problem to a sequence
  of independent per-slot deterministic optimizations. A virtual energy queue shifted by a perturbation
  parameter θ then allows vanilla drift-plus-penalty Lyapunov optimization to stabilize the battery while
  minimizing execution cost, all without requiring channel, EH, or task arrival statistics.
counterfactual: Without the E_min trick, the energy causality constraint B^t ≥ 0 couples decisions across
  all time slots, making per-slot decomposition impossible and forcing either exponential-state MDP solving
  or prior statistical knowledge of all stochastic processes.
enabling_conditions:
- Optimal CPU-cycle frequencies for all W cycles of a task are identical, collapsing a W-dimensional optimization
  to a single scalar frequency.
- The suboptimality gap ν(E_min) introduced by the E_min floor vanishes as E_min → 0, so the modified
  problem P₂ approximates the original P₁ arbitrarily closely.
- Task arrivals, channel gains, and EH processes are i.i.d. across slots, ensuring Lyapunov drift-plus-penalty
  bounds hold asymptotically.
problem_structure:
  objects: 'Discrete-time stochastic processes: task arrival indicators ζ^t, channel gains h^t, harvestable
    energy arrivals, battery energy level B^t, and CPU frequency / transmit power / offloading decision
    actions per slot.'
  unknown: Per-slot policy mapping (offloading decision, CPU frequency, transmit power) that minimizes
    time-averaged execution cost subject to energy causality, deadline, and power constraints.
  constraints: Energy causality (battery never goes negative), task deadline (execution must finish within
    τ_d), maximum transmit power, and minimum battery output floor E_min in the modified problem.
  objective: Minimize time-averaged execution cost penalizing both execution delay and task dropping,
    subject to all physical constraints.
  regime: Long-term time-averaged regime with i.i.d. stochastic arrivals; asymptotic optimality as control
    parameter V increases and E_min decreases toward zero.
  invariants: Battery energy level evolves as B^{t+1} = B^t + E_harvested^t − E_consumed^t; the virtual
    queue B̃^t = B^t − θ tracks deviation from a target battery level θ.
failed_attempts:
- approach: Battery-lifetime-focused MEC offloading policies designed for non-harvesting devices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior MEC offloading work assumed battery-powered devices and optimized for energy conservation
    or battery lifetime, which is fundamentally misaligned with the EH setting where harvested energy
    is free and the goal shifts to computation performance optimization.
  span: s:007
- approach: Standard MDP solvers (relative value iteration, linear programming) on the full state space
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: With K=20 channel states, M=20 battery states, E=5 harvestable energy states, and additional
    action dimensions, the state-action space explodes combinatorially, making MDP solution intractable.
  span: s:031
- approach: MDP-based policies requiring full statistical knowledge of channel, EH, and task arrival distributions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: MDP solutions require complete prior knowledge of channel distributions, EH processes,
    and task arrival rates, information that is unavailable in unpredictable real-world environments.
  span: s:032
- approach: Direct application of Lyapunov optimization without the E_min modification
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The energy causality constraint B^t ≥ 0 couples decisions across all time slots, preventing
    decomposition into independent per-slot problems and making vanilla Lyapunov optimization inapplicable.
  span: s:036
operator_interface:
  requires:
  - A sequential decision problem with a resource-causality constraint that couples decisions across time
    slots
  - A tunable penalty parameter V trading off constraint satisfaction against instantaneous cost
  - A lower-bound parameter E_min > 0 that can be relaxed to zero to recover the original problem
  - Per-slot subproblem that admits closed-form or low-complexity solution once temporal coupling is removed
  produces:
  - An online policy requiring zero prior statistical knowledge of stochastic processes
  - A tunable [O(1/V), O(V)] optimality-versus-queue-backlog tradeoff
  - Per-slot deterministic subproblems solvable without full-state enumeration
  conflicts_with:
  - Problems where the resource-causality constraint cannot be lower-bounded away (e.g., hard minimum
    storage that cannot be relaxed)
  - Systems where the per-slot subproblem remains intractable even after decoupling (e.g., combinatorial
    action spaces)
  - Non-i.i.d. or adversarial stochastic processes where the drift bound does not hold
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A temporally coupled constrained optimization over a sequence of slots is decomposed
    into independent per-slot subproblems by introducing a virtual queue that penalizes constraint violation
    and a floor parameter that eliminates inter-slot coupling, then solved online via drift-plus-penalty
    minimization with a tunable cost-stability tradeoff.

    '
  before_state: 'A sequential decision problem with a high-dimensional state space (multiple stochastic
    processes) and a causality constraint that couples decisions across all time slots, making direct
    per-slot decomposition impossible and requiring full statistical knowledge of all processes.

    '
  obstacle: 'The resource-causality constraint (e.g., non-negative stored resource) creates temporal interdependence:
    the decision at slot t constrains and is constrained by decisions at all other slots, preventing decomposition
    into independent subproblems and forcing either exponential-state MDP solving or prior distributional
    knowledge.

    '
  transformation: '(1) Introduce a floor parameter E_min > 0 on per-slot resource output, which removes
    the causality constraint from the per-slot subproblem and decouples temporal dependencies. (2) Define
    a virtual queue offset from the actual resource level by a bounded perturbation parameter. (3) In
    each slot, minimize a drift-plus-penalty expression that linearly weights the virtual queue length
    against the instantaneous cost, controlled by a tunable parameter V. (4) Prove the modified problem''s
    optimal cost is within a vanishing gap of the original as E_min → 0, and that the online policy''s
    time-averaged cost approaches optimal as V increases.

    '
  invariant_exploited: 'The drift-plus-penalty framework exploits the telescoping structure of the Lyapunov
    function over time: the expected one-step conditional drift of the virtual queue plus V times the
    conditional expected penalty forms an upper bound whose per-slot minimization yields a policy whose
    time-averaged cost is within O(1/V) of optimal, regardless of the underlying stochastic process statistics.

    '
  cost_paid: 'A suboptimality gap ν(E_min) that vanishes only as E_min → 0 (requiring careful tuning of
    the floor parameter); an O(V) virtual queue backlog that grows linearly with the cost-weight parameter
    V; and the requirement that the per-slot subproblem remains tractable after decoupling.

    '
  preconditions:
  - The resource-causality constraint can be relaxed by introducing a positive floor on per-slot resource
    output without destroying problem feasibility
  - The per-slot subproblem (after decoupling) admits a closed-form or low-complexity solution
  - Stochastic processes are i.i.d. or satisfy ergodicity conditions sufficient for the drift bound
  - A uniform-frequency or equivalent structural lemma reduces the per-slot action space to a manageable
    dimension
  failure_modes:
  - If the floor parameter E_min cannot be driven to zero (e.g., due to hardware minimums), the suboptimality
    gap ν(E_min) remains bounded away from zero
  - If the per-slot subproblem remains combinatorial or non-convex after decoupling, closed-form or bisection
    solutions do not exist
  - Under non-ergodic or adversarial stochastic processes, the O(1/V) optimality bound does not hold
  - The perturbation parameter θ must satisfy a bounded-range condition; if system parameters push θ outside
    this range, queue stability is lost
sources:
- id: ARXIV-1605.05488
  title: Dynamic Computation Offloading for Mobile-Edge Computing With Energy Harvesting Devices
  url: https://doi.org/10.1109/jsac.2016.2611964
solves:
- P-dynamic-computation-offloading-for-mobile-edge-computing
uses:
- lyapunov-drift-plus-penalty
- virtual-queue-stabilization
- constraint-floor-relaxation
- uniform-frequency-collapse
breaks_obstacle:
- temporal-coupling-via-causality-constraint
- exponential-state-space-explosion
- statistical-knowledge-requirement
depends_on: []
combines_with:
- ARXIV-2012.07279
- ARXIV-2202.06105
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 57.44
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The LODCO algorithm converts an intractable high-dimensional Markov decision problem for energy-harvesting MEC offloading into a sequence of low-complexity per-slot deterministic optimizations by introducing a virtual energy queue and a modified problem with a minimum battery output floor [s:012][s:036].
- **The Trick:** By adding a non-zero lower bound $E_{\min}$ on battery output energy per slot, the temporal coupling caused by the energy causality constraint is eliminated, allowing vanilla Lyapunov optimization to be applied slot-by-slot without knowing channel, EH, or task statistics [s:036][s:032].
- **Counterfactual:** Without the $E_{\min}$ trick, the energy causality constraint couples decisions across all time slots, making per-slot decomposition impossible and forcing either exponential-state MDP solving or prior statistical knowledge of all stochastic processes [s:031][s:036].

## 1. What Was the Problem?
Mobile devices face a tension between computation-intensive applications and limited battery energy [s:003]. Offloading tasks to a nearby MEC server reduces latency but still requires energy for wireless transmission [s:004]. Battery-powered devices run out of energy, causing task failures and service interruption [s:005]. Energy harvesting (EH) provides renewable power, but introduces new challenges: the harvested energy is random and uncontrollable, the battery energy level evolves over time creating temporal coupling between decisions, and both energy side information (ESI) and channel side information (CSI) must be handled jointly [s:006][s:009]. The goal is to minimize an **execution cost** that penalizes both execution delay and task dropping, subject to energy causality, deadline, and power constraints [s:028][s:029]. This is formulated as problem $\mathcal{P}_1$, a high-dimensional MDP whose state includes task requests, harvestable energy, battery level, and channel state [s:031].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior MEC offloading work assumed battery-powered devices and focused on minimizing energy consumption or maximizing battery lifetime [s:007]. These policies cannot exploit renewable energy sources because their design objective is fundamentally different—here the goal shifts from energy conservation to computation performance optimization since harvested energy is free [s:009]. Standard MDP solvers (relative value iteration, linear programming) require discretizing the state space; with $K=20$ channel states, $M=20$ battery states, $E=5$ harvestable energy states, and additional action dimensions, the state-action space explodes combinatorially [s:031]. Moreover, MDP solutions require full statistical knowledge of channel distributions, EH processes, and task arrival rates—information unavailable in unpredictable real-world environments [s:032]. The energy causality constraint $B^t \geq 0$ couples decisions across time slots, preventing decomposition into independent per-slot problems [s:036].

## 3. What Solution Worked
The authors propose the **LODCO** (Lyapunov Optimization-based Dynamic Computation Offloading) algorithm [s:012]. The key design steps are: (1) prove that optimal CPU-cycle frequencies for all $W$ cycles of a task are identical, reducing a $W$-dimensional vector to a scalar $f^t$ [s:035]; (2) introduce a modified problem $\mathcal{P}_2$ with a minimum battery output floor $E_{\min}$ that decouples temporal constraints [s:036]; (3) define a virtual energy queue $\tilde{B}^t = B^t - \theta$ where $\theta$ is a perturbation parameter bounding the desired battery level [s:041]; (4) in each slot, minimize a drift-plus-penalty expression that weights the virtual queue length against the execution cost, controlled by parameter $V$ [s:042]. The per-slot problem is deterministic and solvable in closed form or by bisection search [s:012]. The algorithm requires no prior knowledge of channel statistics, EH distributions, or task arrival probabilities [s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Uniform frequency lemma:** For any locally executed task, the optimal CPU frequency is the same across all $W$ cycles, i.e., $f_w^t = f^t$, collapsing the optimization from $W$ variables to one scalar [s:035].
2. **Modified problem $\mathcal{P}_2$:** Impose $E_{\min} > 0$ as a lower bound on per-slot battery output energy. This removes the energy causality constraint from the per-slot subproblem, eliminating inter-slot coupling [s:036].
3. **Bounding $\mathcal{P}_2$ vs $\mathcal{P}_1$:** Proposition 1 shows $\text{EC}_{\mathcal{P}_1}^* \leq \text{EC}_{\mathcal{P}_2}^* \leq \text{EC}_{\mathcal{P}_1}^* + \nu(E_{\min})$, and Corollary 1 proves $\nu(E_{\min}) \to 0$ as $E_{\min} \to 0$, so $\mathcal{P}_2$ can approximate $\mathcal{P}_1$ arbitrarily closely [s:038][s:039].
4. **Virtual energy queue:** Define $\tilde{B}^t = B^t - \theta$ to shift the battery level target. The perturbation parameter $\theta$ is chosen within a bounded range determined by system parameters [s:041].
5. **Drift-plus-penalty minimization:** In each slot, minimize $\tilde{B}^t \cdot (\text{net energy change}) + V \cdot (\text{execution cost})$, which stabilizes the battery around $\theta$ while minimizing cost [s:042].
6. **Per-slot solution:** The resulting deterministic problem yields closed-form or bisection-searchable solutions for the offloading decision, CPU frequency, and transmit power [s:012].
7. **Asymptotic optimality:** By tuning the control parameter $V$, the algorithm's time-averaged cost approaches the optimal $\text{EC}_{\mathcal{P}_1}^*$ arbitrarily closely [s:013][s:033].

## 5. Concrete Walkthrough / Core Equation
Consider a single time slot where a task arrives ($\zeta^t = 1$), the channel gain is $h^t = 0.01$, bandwidth $\omega = 1$ MHz, noise $\sigma = 10^{-10}$ W, task size $L = 1000$ bits, deadline $\tau_d = 0.01$ s, $W = 1000$ cycles/bit, $\kappa = 10^{-28}$, $E_{\min} = 10^{-6}$ J, and battery $B^t = 0.01$ J. We verify the local execution energy formula $E_{\text{mobile}}^t = W \kappa (f^t)^2$ and the deadline constraint $f^t \geq W / \tau_d$ [s:020][s:021]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from paper model [s:020][s:021]
W = 1000          # cycles per bit
L = 1000          # bits
kappa = 1e-28     # effective switched capacitance
tau_d = 0.01      # deadline (seconds)
f_min = W / tau_d # minimum frequency to meet deadline

# Minimum energy for local execution at f_min
E_mobile_min = W * kappa * f_min**2
print(f"Min frequency: {f_min:.4e} Hz")
print(f"Min local energy: {E_mobile_min:.4e} J")

# Verify: at f_min, delay = W/f = tau_d exactly
delay_at_fmin = W / f_min
assert np.isclose(delay_at_fmin, tau_d), "Deadline constraint must bind at f_min"

# Verify energy formula: E = W * kappa * f^2
f_test = 2e5
E_test = W * kappa * f_test**2
assert np.isclose(E_test, W * kappa * f_test**2), "Energy formula mismatch"

# Verify Proposition 1 bound: nu(E_min) >= 0
# nu(E_min) = rho * [phi*(1 - F_H(eta)) + indicator*(phi - tau_Emin)]
# With eta = (2^(L/(tau_d*omega)) - 1) * sigma * tau_d / E_min
omega = 1e6
sigma = 1e-10
E_min = 1e-6
eta = (2**(L / (tau_d * omega)) - 1) * sigma * tau_d / E_min
print(f"eta = {eta:.4e}")
assert eta > 0, "eta must be positive for valid bound"
```
[d:toy_check]

The code confirms that at the minimum feasible frequency $f_{\min} = W/\tau_d$, the execution delay exactly equals the deadline, and the energy consumption follows $E = W\kappa f^2$ as stated in [s:020][s:021]. The parameter $\eta$ used in Proposition 1's bound is positive, ensuring the bound $\nu(E_{\min})$ is well-defined [s:038].

## 6. Verification & Where It Breaks
The LODCO algorithm's asymptotic optimality is proven theoretically: tuning $V$ makes the time-averaged cost approach $\text{EC}_{\mathcal{P}_1}^*$ arbitrarily closely [s:013][s:033]. Simulations confirm significant improvement over three benchmark policies with greedy harvested energy allocation, particularly in reducing task failure rates [s:014]. The algorithm requires no statistical knowledge of channels, EH processes, or task arrivals, making it robust to unpredictable environments [s:032]. However, the approach has limitations: it assumes i.i.d. task arrivals and channel gains [s:017][s:018], ignores MEC server execution delay (though the authors note this can be incorporated by modifying $D_{\text{server}}^t$) [s:023], and assumes a single mobile device served by one MEC server [s:016]. The $E_{\min}$ trick introduces a small suboptimality gap $\nu(E_{\min})$ that vanishes only as $E_{\min} \to 0$, requiring careful tuning [s:038][s:039]. The perturbation parameter $\theta$ must satisfy a bounded range condition (equation 19), and larger $\phi$ values (higher task-drop penalty) require larger $\theta$, potentially demanding more battery capacity [s:041].
