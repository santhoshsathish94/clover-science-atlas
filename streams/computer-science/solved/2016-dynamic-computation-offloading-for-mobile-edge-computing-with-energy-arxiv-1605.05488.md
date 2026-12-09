---
schema_version: '2.1'
id: ARXIV-1605.05488
kind: solved_problem
title: Dynamic Computation Offloading for Mobile-Edge Computing With Energy Harvesting
  Devices
year: 2016
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b8bbc0c90a8ca2d6de5d112f4ced7cc24190a39e1344ffac6acc323ed1cf35c2
one_sentence_insight: A virtual energy queue shift and a minimum-output perturbation
  decouple time-coupled battery dynamics, reducing an intractable infinite-horizon
  MDP to a solvable per-slot problem.
the_trick: The authors impose a non-zero lower bound E_min on per-slot battery output,
  which eliminates the inter-slot energy causality constraint and creates a modified
  problem P2 whose optimal value is provably within ν(E_min) of the true optimum,
  with ν(E_min) → 0 as E_min → 0. They then define a virtual energy queue B̃ = B −
  θ with a bounded perturbation θ, allowing Lyapunov drift-plus-penalty to decompose
  the long-horizon problem into independent per-slot deterministic subproblems solvable
  in closed form or by bisection.
counterfactual: Without the virtual queue shift and the E_min perturbation, the vanilla
  Lyapunov technique cannot handle the time-coupled battery energy level, and standard
  MDP solvers require state/action discretization whose policy table explodes combinatorially—e.g.,
  20 channel states × 20 battery states × 5 harvestable-energy states makes the table
  intractable.
enabling_conditions:
- Task arrivals, wireless channels, and energy harvesting processes are i.i.d. across
  slots, enabling per-slot decomposition without statistical knowledge.
- '{''Lemma 1 holds'': ''optimal CPU frequencies are identical across all W cycles
  of a locally executed task, collapsing a W-dimensional optimization to a single
  scalar.''}'
- The execution cost penalty φ for a dropped task is at least the deadline τ_d, ensuring
  the penalty structure is consistent with the deadline constraint.
- Battery capacity is sufficiently large relative to the deterministic upper bound
  derived from the algorithm, so the capacity constraint does not bind at the optimum.
problem_structure:
  objects: Slotted-time system with i.i.d. Bernoulli task arrivals, i.i.d. block-fading
    wireless channels, i.i.d. energy harvesting arrivals, a finite-capacity battery
    with stochastic dynamics, and a mobile-edge computing server with negligible execution
    delay.
  unknown: 'Per-slot joint decisions: offloading indicator (local/MEC/drop), CPU-cycle
    frequency, transmit power, and energy harvesting split, chosen to minimize long-term
    average execution cost.'
  constraints: Energy causality (consumed energy ≤ harvested energy each slot), per-slot
    battery capacity bound, CPU frequency upper bound, transmit power upper bound,
    task execution deadline τ_d, and a minimum per-slot battery output E_min introduced
    in the modified problem P2.
  objective: Minimize the long-term time-average execution cost, defined as the sum
    of execution delay and a penalty φ for each dropped task, subject to all structural
    constraints.
  regime: Infinite-horizon stochastic regime with i.i.d. arrivals and channels; the
    optimality gap ν(E_min) vanishes in the limit E_min → 0, and the control parameter
    V → ∞ yields asymptotic optimality.
  invariants: Battery level evolves as B^{t+1} = B^t − E_used^t + e^t under energy
    causality; the virtual queue B̃^t = B^t − θ stabilizes around θ; the Lyapunov
    drift-plus-penalty framework guarantees mean-rate stability of the virtual queue
    for any finite V.
failed_attempts:
- approach: MAUI, ThinkAir, and stochastic control for wireless channels (battery-powered
    MEC offloading)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These approaches assumed battery-powered devices with no renewable
    energy source, so they did not model or account for the stochastic energy harvesting
    dynamics that fundamentally change the battery state evolution and introduce inter-slot
    coupling through energy causality.
  span: s:007
- approach: Directional water-filling, OFDMA resource allocation, and sleep control
    for energy-harvesting communication
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These prior EH communication works addressed only communication-layer
    decisions (power allocation, spectrum sharing, sleep scheduling) and did not handle
    the joint offloading/CPU-frequency/power-control design unique to MEC, leaving
    the computation offloading dimension entirely unaddressed.
  span: s:008
- approach: Standard MDP solvers (relative value iteration, linear programming) applied
    to the full joint state-action space
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The system state includes task requests, harvestable energy, battery
    level, and channel gain, while the action space includes energy harvesting split,
    CPU frequency, and transmit power; even modest quantization (K=20 channel states,
    M=20 battery states, E=5 harvestable-energy states) makes the policy table computationally
    intractable, and no prior method avoided this curse of dimensionality while also
    requiring zero knowledge of channel, EH, or task statistics.
  span: s:031
operator_interface:
  requires:
  - A per-slot cost function that is additively separable across time slots once the
    coupled state variable is shifted into a virtual queue
  - A bounded perturbation parameter that can offset the coupled state so the virtual
    queue remains mean-rate-stable
  - A tightening constraint (minimum per-slot resource output) whose relaxation gap
    vanishes as the constraint bound approaches zero
  - Per-slot subproblem must be deterministically solvable (closed-form or low-dimensional
    search) given the current virtual queue value
  produces:
  - A per-slot greedy policy whose long-run cost is within O(1/V) of the true infinite-horizon
    optimum, where V is a tunable control parameter
  - A provable bound on the optimality gap as a function of the tightening parameter,
    with the gap converging to zero
  - Zero-knowledge-of-statistics operation (no prior distributional knowledge of exogenous
    stochastic processes required)
  conflicts_with:
  - When the coupled state variable has no natural scalar shift (e.g., multi-dimensional
    or vector-valued coupled state), the virtual queue construction does not generalize
    without additional structure
  - When the per-slot subproblem remains NP-hard after decoupling, the drift-plus-penalty
    decomposition does not reduce computational complexity
  - When the tightening constraint cannot be relaxed to zero without violating feasibility
    of the original problem
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A temporally coupled optimization over an infinite horizon is decomposed
    into independent per-slot subproblems by (1) introducing a virtual queue that
    shifts the coupled state by a bounded perturbation, (2) imposing a tightening
    constraint whose relaxation gap provably vanishes, and (3) minimizing a drift-plus-penalty
    objective per slot using a tunable control parameter that trades off constraint
    stability against cost optimality.

    '
  before_state: 'An infinite-horizon stochastic optimization problem whose objective
    couples consecutive time slots through a cumulative state variable (e.g., a resource
    buffer level), making the problem a high-dimensional MDP with a state space that
    grows combinatorially with the number of exogenous stochastic processes.

    '
  obstacle: 'The cumulative state variable creates inter-slot coupling: the feasible
    action set in each slot depends on the history of past decisions through the state
    evolution, preventing per-slot decomposition. Standard MDP solvers require state/action
    discretization whose complexity explodes with the product of all exogenous process
    dimensions.

    '
  transformation: 'Three-step decomposition: (a) prove a structural lemma that collapses
    a multi-dimensional per-slot action into a single scalar (dimension reduction
    within each slot); (b) impose a minimum per-slot resource output constraint that
    severs the inter-slot coupling from the cumulative state, yielding a modified
    problem whose optimal value is within a vanishing gap of the original; (c) define
    a virtual queue as the original cumulative state minus a bounded perturbation,
    then minimize a drift-plus-penalty expression per slot, which is a deterministic
    problem solvable in closed form or by low-dimensional search given the current
    virtual queue value.

    '
  invariant_exploited: 'The drift-plus-penalty framework exploits the telescoping
    property of the Lyapunov function over time: the expected time-averaged penalty
    is bounded by the sum of the per-slot drift and a constant divided by the queue
    length, so minimizing the per-slot drift-plus-penalty greedily yields an O(1/V)
    optimality gap. The tightening constraint exploits monotone convergence: the gap
    function is continuous and approaches zero as the constraint bound approaches
    zero.

    '
  cost_paid: 'A tunable O(1/V) suboptimality gap in the long-run average cost (where
    V is the control parameter), plus a tightening gap nu(E_min) that vanishes as
    E_min approaches zero but is nonzero for any finite E_min. The virtual queue shift
    introduces a bounded offset in the effective buffer level, which must be validated
    against physical capacity constraints. The i.i.d. assumption on exogenous processes
    is required for the stability analysis.

    '
  preconditions:
  - The coupled state variable must be scalar (or reducible to scalar) so that a single
    virtual queue suffices
  - The per-slot cost and constraints must be expressible as a function of the current
    virtual queue value and the current slot's exogenous randomness only (after decoupling)
  - A structural lemma or convexity property must exist that reduces the per-slot
    action space to a tractable dimension
  - The tightening constraint must be relaxable to zero while preserving feasibility
    of the original problem in the limit
  failure_modes:
  - If the coupled state is multi-dimensional, a separate virtual queue per dimension
    may be needed, and the drift-plus-penalty decomposition may not yield a tractable
    per-slot problem
  - If the per-slot subproblem after decoupling remains combinatorially hard, the
    method reduces to a heuristic without optimality guarantees
  - If the exogenous processes are non-i.i.d. (e.g., temporally correlated), the Lyapunov
    stability analysis may not hold, and the O(1/V) bound may not apply
  - If the tightening constraint cannot be relaxed to zero without rendering the modified
    problem infeasible, the optimality gap does not vanish
sources:
- id: ARXIV-1605.05488
  title: Dynamic Computation Offloading for Mobile-Edge Computing With Energy Harvesting
    Devices
  url: https://doi.org/10.1109/jsac.2016.2611964
solves:
- P-dynamic-computation-offloading-for-mobile-edge-computing
uses:
- lyapunov-drift-plus-penalty-decomposition
- virtual-queue-shift-decoupling
- per-slot-constraint-tightening
breaks_obstacle:
- inter-slot-coupling-from-time-aggregated-state
- curse-of-dimensionality-in-infinite-horizon-mdp
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a62627b657e9
  domain_engineer:
    role: eng-01
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 61.89
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By introducing a virtual energy queue $\tilde{B}^t = B^t - \theta$ and a perturbation parameter $\theta$, the Lyapunov optimization framework decouples the temporally correlated battery dynamics, reducing an intractable infinite-horizon MDP to a per-slot deterministic problem solvable in closed form or by bisection [s:041][s:042].
- **The Trick:** Adding a non-zero lower bound $E_{\min}$ on per-slot battery output eliminates the energy causality constraint coupling across time slots, creating a modified problem $\mathcal{P}_2$ whose optimal value is provably within $\nu(E_{\min})$ of the true optimum $\mathcal{P}_1$, and $\nu(E_{\min}) \to 0$ as $E_{\min} \to 0$ [s:036][s:038][s:039].
- **Counterfactual:** Without the virtual queue shift and perturbation, the vanilla Lyapunov technique cannot handle the time-coupled battery energy level, and standard MDP solvers (relative value iteration, linear programming) require state/action discretization that explodes combinatorially—e.g., $K{=}20$ channel states $\times$ $M{=}20$ battery states $\times$ $E{=}5$ harvestable-energy states makes the policy table intractable [s:031][s:040].

## 1. What Was the Problem?

Mobile devices face computation-intensive applications (navigation, face recognition, interactive gaming) but are bottlenecked by limited battery capacity and slow WAN latency to remote clouds [s:003][s:004]. Mobile-edge computing (MEC) places a server at the radio access network to reduce latency, but battery-powered devices still run out of energy, causing task failures and service interruption [s:005]. Energy harvesting (EH) offers a renewable power source, yet integrating EH into MEC creates new design challenges: offloading decisions, CPU-cycle frequencies, and transmit power must be jointly optimized under stochastic task arrivals, time-varying wireless channels, and intermittent energy arrivals [s:006][s:009]. The performance metric is an **execution cost** combining execution delay and a penalty $\phi$ for each dropped task, and the goal is to minimize its long-term average subject to energy causality, deadline, and hardware constraints [s:028][s:029][s:030].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior MEC offloading work (MAUI, ThinkAir, stochastic control for wireless channels, game-theoretic multi-user schemes) assumed battery-powered devices and did not account for renewable energy dynamics [s:007]. Prior EH communication work (directional water-filling, OFDMA resource allocation, sleep control) addressed only communication-layer decisions and did not handle the joint offloading/CPU-frequency/power-control design unique to MEC [s:008][s:009]. The core bottleneck is that the execution cost minimization problem $\mathcal{P}_1$ is a high-dimensional MDP: the system state includes task requests, harvestable energy, battery level, and channel gain, while the action space includes energy harvesting split, CPU frequency, and transmit power [s:031]. Standard MDP solvers require finite-state discretization; with even modest quantization ($K{=}20$, $M{=}20$, $E{=}5$), the policy table becomes computationally intractable, and no prior method avoided this curse of dimensionality while also requiring zero knowledge of channel/EH/task statistics [s:031][s:032].

## 3. What Solution Worked

The authors propose the **Lyapunov Optimization-based Dynamic Computation Offloading (LODCO)** algorithm [s:012]. The key structural insight is Lemma 1: for any locally executed task, the optimal CPU frequencies across all $W$ cycles are identical ($f_w^t = f^t$), collapsing a $W$-dimensional optimization to a single scalar [s:034][s:035]. Next, a modified problem $\mathcal{P}_2$ is introduced by imposing a minimum battery output $E_{\min}$ per slot, which decouples the energy causality constraint across time slots [s:036]. Proposition 1 bounds the optimality gap: $\text{EC}_{\mathcal{P}_1}^* \leq \text{EC}_{\mathcal{P}_2}^* \leq \text{EC}_{\mathcal{P}_1}^* + \nu(E_{\min})$, and Corollary 1 shows $\nu(E_{\min}) \to 0$ as $E_{\min} \to 0$ [s:038][s:039]. The algorithm then uses a virtual energy queue $\tilde{B}^t = B^t - \theta$ and a control parameter $V$ to minimize a per-slot drift-plus-cost objective, requiring no statistical knowledge of channels, EH arrivals, or task requests [s:040][s:041][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the system:** Time is slotted; tasks arrive as i.i.d. Bernoulli($\rho$); channels are i.i.d. block fading with CDF $F_H(x)$; EH arrivals $E_H^t$ are i.i.d. with max $E_H^{\max}$; battery evolves as $B^{t+1} = B^t - E_{\text{used}}^t + e^t$ under energy causality $e^t \leq E_H^t$ [s:017][s:018][s:024][s:026].
2. **Define execution cost:** Cost per slot is $D^t + \phi \cdot \mathbf{1}(\text{dropped})$, where $D^t$ is either local delay $W/f^t$ or MEC transmission delay $L / r(h^t, p^t)$, and $\phi \geq \tau_d$ penalizes task failure [s:028][s:029].
3. **Collapse CPU frequencies (Lemma 1):** Prove by contradiction that optimal $f_w^t = f^t$ for all $w$, reducing the optimization from $W$ variables to one scalar $f^t$ [s:034][s:035].
4. **Introduce modified problem $\mathcal{P}_2$:** Add constraint $E_{\min} \leq E_{\max}^{\text{output}}$ per slot to break inter-slot coupling from energy causality; show $\mathcal{P}_2$ is a tightened version of $\mathcal{P}_1$ with bounded gap $\nu(E_{\min})$ [s:036][s:037][s:038].
5. **Define virtual queue and perturbation:** Set $\tilde{B}^t = B^t - \theta$ where $\theta$ is a bounded perturbation parameter satisfying $0 < \theta < \tilde{E}_{\max}$; this shift stabilizes the battery around $\theta$ [s:041].
6. **Per-slot optimization:** In each slot, solve a deterministic problem minimizing $V \cdot \text{cost}^t + \tilde{B}^t \cdot (\text{net energy change})^t$, subject to $\mathcal{P}_2$ constraints minus energy causality; this yields closed-form or bisection-solvable decisions for $(I_m^t, I_s^t, I_d^t, f^t, p^t, e^t)$ [s:042][s:012].
7. **Tune control parameter $V$:** Larger $V$ weights cost minimization more heavily, approaching optimal $\mathcal{P}_1$ performance asymptotically; the two-tuple $(V, E_{\min})$ controls the trade-off between queue stability and cost optimality [s:033][s:039].

## 5. Concrete Walkthrough / Core Equation

We verify the key identity from Proposition 1: the gap bound $\nu(E_{\min}) = \rho[\phi(1 - F_H(\eta)) + \mathbf{1}_{E_{\min} \geq E_{\min}^{\tau_d}} \cdot (\phi - \tau_{E_{\min}})]$, where $\eta = (2^{L/(\tau_d \omega)} - 1)\sigma\tau_d E_{\min}^{-1}$, $E_{\min}^{\tau_d} = \kappa W^3 \tau_d^{-2}$, and $\tau_{E_{\min}} = \kappa^{1/2} W^{3/2} E_{\min}^{-1/2}$ [s:038]. We pick concrete values and confirm the formula evaluates correctly and that $\nu(E_{\min}) \to 0$ as $E_{\min} \to 0$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed parameters from the paper's notation [s:038]
rho = 0.5          # task arrival probability
phi = 10.0         # task drop penalty (seconds), phi >= tau_d
L = 1000           # task input size (bits)
tau_d = 2.0        # execution deadline (seconds)
omega = 1.0        # system bandwidth (Hz)
sigma = 0.01       # noise power (Watts)
kappa = 1e-28      # effective switched capacitance
W = 500            # CPU cycles per task

def nu(E_min):
    eta = (2**(L / (tau_d * omega)) - 1) * sigma * tau_d / E_min
    # CDF of exponential channel: F_H(x) = 1 - exp(-x/lambda), use lambda=1
    F_H_eta = 1 - np.exp(-eta)
    E_min_tau_d = kappa * W**3 / tau_d**2
    tau_E_min = kappa**0.5 * W**1.5 / E_min**0.5
    indicator = 1.0 if E_min >= E_min_tau_d else 0.0
    return rho * (phi * (1 - F_H_eta) + indicator * (phi - tau_E_min))

# Verify nu decreases as E_min -> 0
nu_large = nu(1e-10)
nu_small = nu(1e-20)
assert nu_small < nu_large, "nu(E_min) should decrease as E_min decreases"
assert nu_small > 0, "nu should remain positive for finite E_min"
# Verify nu -> 0 as E_min -> 0 (within numerical tolerance)
nu_tiny = nu(1e-30)
assert nu_tiny < 1e-10, "nu(E_min) should approach 0 as E_min -> 0"
```

## 6. Verification & Where It Breaks

Simulation results confirm the asymptotic optimality of LODCO: by tuning the control parameter $V$, the algorithm's execution cost approaches the optimal MDP solution, and comparisons with three benchmark policies using greedy harvested-energy allocation show significant improvement in both execution cost and task failure reduction [s:014]. The algorithm requires no prior statistical knowledge of channel distributions, EH processes, or task arrival rates, making it applicable in unpredictable environments [s:013][s:032]. However, the approach has boundaries: the i.i.d. assumption on task arrivals, channels, and EH processes simplifies analysis but may not capture real-world temporal correlations [s:017][s:024]. The MEC server execution delay is initially assumed negligible; the authors note the algorithm extends by adding a fixed $\tau_{\text{server}}$ term, but this changes the deadline feasibility boundary [s:022][s:023]. The battery capacity bound derived from the algorithm provides practical sizing guidelines, but the sufficiently-large-battery assumption in the model must be validated against the deterministic upper bound for finite-capacity batteries [s:025][s:033].
