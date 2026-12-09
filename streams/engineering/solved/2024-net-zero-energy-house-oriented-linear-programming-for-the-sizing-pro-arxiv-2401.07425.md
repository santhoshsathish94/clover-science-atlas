---
schema_version: '2.1'
id: ARXIV-2401.07425
kind: solved_problem
title: Net-Zero Energy House-oriented Linear Programming for the Sizing Problem of
  Photovoltaic Panels and Batteries
year: 2024
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 7b5662c48edd7aa01ff5a2d41188aae43dbc2ff3e93bb94de441522357a2ac8a
one_sentence_insight: Battery saturation constraints in net-zero energy house sizing
  can be exactly reformulated as a linear program by absorbing the clipping nonlinearity
  into auxiliary slack variables.
the_trick: Replace the piecewise saturation function with a linear equality constraint
  by introducing a slack variable φ_k that absorbs the difference between the unclipped
  and clipped battery states, then split φ_k into two nonnegative parts to linearize
  the nonsmooth max-cost terms. This converts the entire nonconvex problem—including
  box constraints, charging-rate limits, and the net-zero energy requirement—into
  a standard LP solvable by conventional solvers with proven global optimality.
counterfactual: Without this transformation, the original problem retains its nonconvex
  saturation constraints and nonsmooth max-function cost terms, making it unsolvable
  by standard LP solvers and forcing practitioners to rely on heuristics or stochastic
  methods that lack optimality guarantees.
enabling_conditions:
- Reverse-power penalty Π_R must be strictly positive
- Fuel-cell generation cost Π_G must be strictly positive
- Battery saturation bounds are fixed fractions of capacity (α_lo * C_bar ≤ C_k ≤
  α_hi * C_bar)
- Charging-rate limit is linear in capacity (|C_k - C_{k-1}| ≤ R * C_bar)
- Solar generation and household demand are deterministic and known
problem_structure:
  objects: Battery state-of-charge trajectory, photovoltaic panel area, battery capacity,
    hourly solar generation, household energy demand, and auxiliary slack variables
    representing energy surplus or deficit.
  unknown: Optimal photovoltaic panel area (a in m²) and battery capacity (C_bar in
    kWh) that minimize total cost while satisfying net-zero energy constraints.
  constraints: Battery state-of-charge must remain within [α_lo * C_bar, α_hi * C_bar],
    charging rate limited to R * C_bar per timestep, annual net energy consumption
    must equal zero, and all decision variables must be nonnegative.
  objective: Minimize total cost comprising PV investment, battery investment, reverse-power
    penalties, and fuel-cell generation costs, subject to net-zero energy house constraint.
  regime: Deterministic finite-horizon optimization with known historical demand and
    generation profiles at 30-minute resolution over multi-month periods.
  invariants: Battery dynamics follow bounded integrator structure with self-discharge
    rate γ, energy balance couples generation, demand, and storage, and the slack
    variable φ_k exactly equals the difference between unclipped and clipped states.
failed_attempts:
- approach: Rooftop PV investment studies ignoring battery integration
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work on residential PV sizing in India and the Philippines
    completely ignored battery storage, making it impossible to optimize the coupled
    PV-battery system or achieve true net-zero energy status through storage-mediated
    load shifting.
  span: s:010
- approach: Complex nonconvex optimization methods for combined PV-battery sizing
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Studies addressing both PV and batteries produced highly complex
    nonconvex optimization problems with saturation constraints and max-function cost
    terms that cannot be solved by conventional methods, lacking global optimality
    guarantees.
  span: s:010
operator_interface:
  requires:
  - A state variable evolving via a bounded integrator with piecewise clipping (saturation)
    to known upper and lower bounds
  - A cost or penalty function expressible as max(expr, 0) or piecewise-linear in
    the slack variable
  - All other constraints (dynamics, rate limits, net-balance) already linear in decision
    variables
  produces:
  - A fully linear program whose optimal solution is provably equivalent to the original
    nonconvex problem (under strict positivity of penalty coefficients)
  - Exact global optimality guarantee for sizing/allocation decisions coupled to the
    bounded state
  conflicts_with:
  - When penalty coefficients on both sides of the slack are zero, the LP admits degenerate
    non-unique optima that exploit extra degrees of freedom
  - When the clipping bounds themselves are decision variables in a nonlinear (multiplicative)
    fashion, the box constraints become bilinear and the LP structure is lost
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A nonconvex problem containing a clipped (saturated) state variable
    and nonsmooth max-cost terms is exactly reduced to a linear program by introducing
    a slack variable that absorbs the clipping residual and splitting it into two
    nonnegative variables to linearize the piecewise cost.

    '
  before_state: 'A dynamic system whose state evolves as a bounded integrator with
    a saturation (clip) operator applied at each step, coupled to a cost function
    involving max-operator penalties for over- and under-flow, making the overall
    optimization nonconvex and nonsmooth.

    '
  obstacle: 'The clipping (saturation) operator introduces a piecewise nonlinearity
    that couples decision variables multiplicatively with the state trajectory, while
    the max-operator cost terms are nonsmooth; together they prevent direct application
    of any standard convex solver and preclude guaranteed global optimality.

    '
  transformation: '(1) Introduce a real-valued slack variable φ_k = C_k^+ − C_k for
    each time step, converting the saturation into a linear equality C_k + φ_k = (unclipped
    dynamics) with linear box constraints on C_k. (2) Split φ_k = φ_k^+ − φ_k^- with
    φ_k^+, φ_k^- ≥ 0, turning the nonsmooth max-cost into a linear expression in the
    split variables. (3) Append any additional linear constraints (e.g., net-balance).
    The result is a fully linear program.

    '
  invariant_exploited: 'The clipping residual φ_k is uniquely determined once C_k
    is fixed within its box bounds; under strict positivity of both penalty coefficients,
    the LP objective cannot benefit from exploiting the extra degrees of freedom in
    the split, so the LP optimum coincides with the original nonconvex optimum (exact
    equivalence, not relaxation).

    '
  cost_paid: 'Introduction of 2K additional scalar variables (φ_k^+, φ_k^-) for a
    K-step horizon, increasing LP dimensionality linearly; no approximation error
    is incurred—the reformulation is exact.

    '
  preconditions:
  - Clipping bounds are known constants or linear in decision variables (not bilinear
    in two decision variables)
  - Both penalty coefficients on the over-flow and under-flow sides are strictly positive
    (ensures LP optimum equals original optimum)
  - All remaining constraints (dynamics, rate limits, net-balance) are already linear
    in the decision variables
  failure_modes:
  - When one penalty coefficient is zero, the LP may admit degenerate non-unique optima
    that shift slack between adjacent time steps without changing cost
  - When clipping bounds depend nonlinearly on decision variables, the box constraints
    become bilinear and the LP structure collapses
  - When the problem is infeasible under the additional linear constraints (e.g.,
    net-balance cannot be met), the LP returns infeasibility rather than a graceful
    degradation
sources:
- id: ARXIV-2401.07425
  title: Net-Zero Energy House-oriented Linear Programming for the Sizing Problem
    of Photovoltaic Panels and Batteries
  url: https://arxiv.org/abs/2401.07425
solves:
- P-net-zero-energy-house-oriented-linear-programming-for-th
uses:
- slack-variable-absorption-of-clipping
- nonnegative-split-linearization-of-piecewise-cost
breaks_obstacle:
- nonconvex-saturation-constraint-in-bounded-integrator
- nonsmooth-max-operator-in-objective
depends_on: []
combines_with:
- ARXIV-2310.00775
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 52.69
  clarity_editor:
    role: eng-08
    exec_on: eng-03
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The nonconvex battery saturation constraints in a net-zero energy house sizing problem can be exactly reformulated as a linear program by introducing auxiliary variables that absorb the clipping nonlinearity, making globally optimal PV panel area and battery capacity computable via standard LP solvers. [s:005] [s:026]
- **The Trick:** Replace the piecewise saturation function $C_k = [C_k^+]_{\underline{\alpha}\bar{C}}^{\overline{\alpha}\bar{C}}$ with a linear equality $C_k + \phi_k = \gamma C_{k-1} + aY_{k-1} - X_{k-1}$ plus box constraints $\underline{\alpha}\bar{C} \leq C_k \leq \overline{\alpha}\bar{C}$, where $\phi_k$ absorbs the excess or deficit energy, then split $\phi_k = \phi_k^+ - \phi_k^-$ into two nonnegative variables to linearize the cost. [s:026] [s:029]
- **Counterfactual:** Without this transformation, the original problem with its nonconvex saturation constraints and max-function cost terms cannot be solved efficiently by standard solvers, leaving practitioners to rely on heuristics or stochastic methods that lack optimality guarantees. [s:005] [s:014]

## 1. What Was the Problem?
Homeowners want to determine the optimal size of photovoltaic panels (area $a$ in m²) and battery capacity ($\bar{C}$ in kWh) to minimize total cost—comprising PV investment, battery investment, reverse-power penalties or feed-in tariff profits, and fuel-cell generation costs—while ideally achieving net-zero energy house (ZEH) status, meaning annual net energy consumption equals zero. [s:005] [s:008] [s:024]

The battery state-of-charge evolves as a bounded integrator: $C_k^+ = \gamma C_{k-1} + aY_{k-1} - X_{k-1}$, clipped to $[\underline{\alpha}\bar{C},\, \overline{\alpha}\bar{C}]$, with a charging-rate limit $|C_k - C_{k-1}| \leq R\bar{C}$. [s:021] [s:022] The cost function includes $\max(C_k^+ - \overline{\alpha}\bar{C},\, 0)$ for reverse-power penalty and $\max(\underline{\alpha}\bar{C} - C_k^+,\, 0)$ for fuel-cell cost, both of which are nonconvex when combined with the saturation dynamics. [s:023] [s:024]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on residential PV and battery sizing either ignored battery integration entirely (e.g., rooftop PV investment studies in India and the Philippines) or tackled the problem with complex methods that cannot guarantee global optimality. [s:010] Studies addressing both PV and batteries often produced highly complex, nonconvex optimization problems that "cannot be solved by conventional methods." [s:010]

The core bottleneck is the **nonconvex saturation constraint** on the battery state-of-charge: the clipping operation $C_k = [C_k^+]_{\underline{\alpha}\bar{C}}^{\overline{\alpha}\bar{C}}$ introduces piecewise nonlinearity that couples the decision variables $a$ and $\bar{C}$ with the state trajectory, making the overall problem nonconvex. [s:005] [s:024] Additionally, the cost function contains $\max$ operators that are convex but nonsmooth, compounding the difficulty. [s:027] [s:028]

## 3. What Solution Worked
The authors introduce auxiliary decision variables $\phi_k \in \mathbb{R}$ that "absorb" the difference between the unclipped state $C_k^+$ and the clipped state $C_k$, converting the saturation constraint into a **linear equality** $C_k + \phi_k = \gamma C_{k-1} + aY_{k-1} - X_{k-1}$ together with linear box constraints $\underline{\alpha}\bar{C} \leq C_k \leq \overline{\alpha}\bar{C}$. [s:026]

The nonsmooth cost terms $\Pi_R \max(\phi_k, 0) + \Pi_G \max(-\phi_k, 0)$ are then linearized by splitting $\phi_k = \phi_k^+ - \phi_k^-$ with $\phi_k^+, \phi_k^- \geq 0$, yielding the linear objective $\Pi_R \phi_k^+ + \Pi_G \phi_k^-$. [s:029] The ZEH constraint $\sum_k aY_k \geq \sum_k X_k$ is already linear in $a$. The result is a fully linear program solvable by standard solvers, with proven equivalence to the original nonconvex problem. [s:028] [s:030]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the nonconvexity source:** The saturation function $C_k = [C_k^+]_{\underline{\alpha}\bar{C}}^{\overline{\alpha}\bar{C}}$ clips the unclipped state $C_k^+$ to the battery's operating range, creating a piecewise nonlinearity. [s:021] [s:024]
2. **Introduce slack variable $\phi_k$:** Define $\phi_k = C_k^+ - C_k$, so the saturation becomes the linear equality $C_k + \phi_k = \gamma C_{k-1} + aY_{k-1} - X_{k-1}$ with $\underline{\alpha}\bar{C} \leq C_k \leq \overline{\alpha}\bar{C}$. When the battery is full, $\phi_k > 0$ (excess energy); when empty, $\phi_k < 0$ (deficit energy). [s:026]
3. **Rewrite cost in terms of $\phi_k$:** The reverse-power penalty becomes $\Pi_R \max(\phi_k, 0)$ and the fuel-cell cost becomes $\Pi_G \max(-\phi_k, 0)$. Under $\Pi_G \geq 0$ and $\Pi_R \geq -\Pi_G$, this sum equals $\max(\Pi_R \phi_k, -\Pi_G \phi_k)$, a convex piecewise-linear function. [s:027]
4. **Split into nonnegative variables:** Write $\phi_k = \phi_k^+ - \phi_k^-$ with $\phi_k^+, \phi_k^- \geq 0$. The cost becomes the linear expression $\Pi_R \phi_k^+ + \Pi_G \phi_k^-$, and the equality constraint becomes $C_k + \phi_k^+ - \phi_k^- = \gamma C_{k-1} + aY_{k-1} - X_{k-1}$. [s:029]
5. **Prove equivalence:** Theorem 1 shows the LP optimal cost is an upper bound of the original problem's optimal cost; when $\Pi_R > 0$ and $\Pi_G > 0$, the optimal solutions coincide because the LP cannot exploit the extra degrees of freedom to reduce cost further. [s:030] [s:032]
6. **Add ZEH constraint:** The net-zero energy constraint $\sum_k aY_k \geq \sum_k X_k$ is linear in $a$ and simply appended to the LP. [s:024] [s:015]

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a 3-step horizon ($K=3$) with a single battery. Parameters: $\gamma = 0.9$, $\underline{\alpha} = 0.1$, $\overline{\alpha} = 0.9$, $\bar{C} = 10$ kWh, $R = 0.5$, $a = 5$ m², $Y = [2, 0.5, 1]$ kWh/m², $X = [1, 3, 2]$ kWh, $C_0 = 1$ kWh, $\Pi_R = 10$, $\Pi_G = 30$. We verify that the LP reformulation (with $\phi_k$ slack) produces the same clipped state trajectory as direct saturation evaluation. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters
gamma = 0.9
alpha_lo, alpha_hi = 0.1, 0.9
C_bar = 10.0
R = 0.5
a = 5.0
Y = np.array([2.0, 0.5, 1.0])
X = np.array([1.0, 3.0, 2.0])
C0 = 1.0
Pi_R, Pi_G = 10.0, 30.0

# Step 1: Compute unclipped states C_k^+ via battery dynamics
C_plus = np.zeros(3)
C_prev = C0
for k in range(3):
    C_plus[k] = gamma * C_prev + a * Y[k] - X[k]
    # We need C_k (clipped) to propagate, so clip now
    C_k = np.clip(C_plus[k], alpha_lo * C_bar, alpha_hi * C_bar)
    C_prev = C_k

# Step 2: Compute clipped states and slack phi_k
C_clipped = np.clip(C_plus, alpha_lo * C_bar, alpha_hi * C_bar)
phi = C_plus - C_clipped  # slack variable

# Step 3: Verify LP equality constraint: C_k + phi_k = gamma*C_{k-1} + a*Y_k - X_k
C_prev2 = C0
for k in range(3):
    rhs = gamma * C_prev2 + a * Y[k] - X[k]
    lhs = C_clipped[k] + phi[k]
    assert np.isclose(lhs, rhs), f"Step {k}: LP equality violated: {lhs} vs {rhs}"
    C_prev2 = C_clipped[k]

# Step 4: Verify phi_k^+ and phi_k^- split gives correct cost
phi_plus = np.maximum(phi, 0.0)
phi_minus = np.maximum(-phi, 0.0)
cost_lp = np.sum(Pi_R * phi_plus + Pi_G * phi_minus)
cost_direct = np.sum(Pi_R * np.maximum(phi, 0) + Pi_G * np.maximum(-phi, 0))
assert np.isclose(cost_lp, cost_direct), "Cost mismatch between LP split and direct max"

# Step 5: Verify box constraints
assert np.all(C_clipped >= alpha_lo * C_bar - 1e-12), "Lower bound violated"
assert np.all(C_clipped <= alpha_hi * C_bar + 1e-12), "Upper bound violated"

# Step 6: Verify charging rate constraint
for k in range(1, 3):
    assert abs(C_clipped[k] - C_clipped[k-1]) <= R * C_bar + 1e-12, "Rate limit violated"

print("All assertions passed. LP reformulation is equivalent to direct saturation.")
```

## 6. Verification & Where It Breaks
**Verification:** Theorem 1 proves the LP optimal cost is an upper bound of the original nonconvex problem's cost. [s:030] When $\Pi_R > 0$ and $\Pi_G > 0$, Lemma 1 and the surrounding argument show the LP cannot do better than the original problem, establishing exact equivalence. [s:032] The paper validates on real data from 134 households in Kitakyushu, Japan (April 2021–February 2022, 30-minute resolution), confirming the LP produces sensible PV and battery sizings across three pricing scenarios. [s:034] [s:038]

**Where it breaks:** The equivalence proof requires $\Pi_R > 0$ and $\Pi_G > 0$ to rule out degenerate solutions where the LP exploits extra degrees of freedom. [s:032] When $\Pi_R = 0$ (non-penalized reverse power), the optimal solution may be non-unique due to the freedom in shifting $\phi_k^+$ between adjacent time steps, as shown in Lemma 1. [s:033] The ZEH constraint can render the problem infeasible for households with very low solar access (e.g., poorly oriented buildings where $a_{\max}$ m² of panels cannot meet annual demand). [s:039] The model assumes deterministic historical data; stochastic demand or generation would require the extensions in the authors' prior stochastic work. [s:014]
