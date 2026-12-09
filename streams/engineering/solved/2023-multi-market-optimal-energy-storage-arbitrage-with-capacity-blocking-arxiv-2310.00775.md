---
schema_version: '2.1'
id: ARXIV-2310.00775
kind: solved_problem
title: Multi-market Optimal Energy Storage Arbitrage with Capacity Blocking for Emergency
  Services
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: fda538acb8bf21f3a27249190e60480130f35473293a21a2f6679174dfcb8bc3
one_sentence_insight: A grid-scale battery arbitraging across two price-divergent
  markets becomes tractable by reformulating the non-convex "either-or" charging constraint
  into an exact MILP via disjunctive linearization.
the_trick: The mutual-exclusivity requirement — the battery must charge from one grid
  or the other, never both simultaneously — is encoded as the bilinear constraint
  x_a · x_b ≥ 0, which is non-convex and intractable in raw form. The authors replace
  it with an exact mixed-integer linear reformulation using disjunctive linearization,
  introducing binary variables that partition the feasible region into convex sub-domains,
  yielding a standard MILP solvable by off-the-shelf solvers.
counterfactual: Without the exact disjunctive reformulation, the conventional McCormick
  relaxation of the bilinear term produces a weak relaxation that permits simultaneous
  charging and discharging — physically meaningless solutions that destroy the arbitrage
  revenue estimate.
enabling_conditions:
- Two or more interconnected electricity markets with persistent price divergence
  (e.g., post-Brexit Belgium–UK).
- HVDC interconnector with known efficiency and rent parameters enabling exact price-adjustment
  formulas.
- Battery power and energy ratings large enough that interconnector capacity blocking
  for emergency services materially affects arbitrage revenue.
- Availability of standard MILP solvers capable of handling the binary variables introduced
  by disjunctive linearization.
problem_structure:
  objects: A grid-scale battery with state-of-charge dynamics, two (or more) interconnected
    electricity markets linked by HVDC interconnectors with known efficiency and toll
    charges, and binary decision variables encoding mutual-exclusivity of charging/discharging
    across grids.
  unknown: The optimal time-resolved charge/discharge schedule (energy change per
    time step per grid) that maximizes arbitrage revenue subject to physical, contractual,
    and interconnector constraints.
  constraints: Battery energy bounds [b_min, b_max], combined ramping limits on (x_a
    + x_b), separate charge/discharge efficiencies, interconnector capacity limits,
    interconnector efficiency and rent, and the non-convex mutual-exclusivity constraint
    x_a · x_b ≥ 0 enforced via disjunctive linearization.
  objective: Minimize total cost (equivalently maximize profit) over a convex piecewise
    linear cost function subject to linear constraints and binary variables, evaluated
    through revenue, operational cycles, payback period, and shelf life.
  regime: Finite-horizon deterministic optimization over historical or forecasted
    hourly price data (e.g., 2019–2020 ENTSO-E), with a fixed number of interconnector
    configurations and time steps.
  invariants: Battery energy conservation (b_i = b_{i-1} + x_i), power balance across
    grids, interconnector flow limits, and the physical impossibility of simultaneous
    charge and discharge across both grids at any time step.
failed_attempts:
- approach: McCormick relaxation of the bilinear complementarity constraint
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The McCormick envelope of the bilinear term x_a · x_b ≥ 0 produces
    a weak convex relaxation that admits simultaneous charging and discharging solutions,
    which are physically meaningless and destroy the arbitrage revenue estimate.
  span: s:041
- approach: Single-interconnector or decoupled-market formulations without unified
    MILP
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior works examined only single interconnector arbitrage (e.g.,
    the Anglo-French IFA) or explored decoupled markets without a unified MILP formulation
    that jointly handles interconnector capacity, efficiency losses, interconnector
    rent, and capacity blocking for emergency services.
  span: s:008
operator_interface:
  requires:
  - A decision variable decomposable into mutually exclusive sub-variables, each bounded
    within a shared aggregate constraint
  - A non-convex complementarity or either-or constraint expressible as a product
    of sub-variables (e.g., x_a · x_b ≥ 0)
  - Finite, bounded domains for each sub-variable so that big-M or disjunctive bounds
    can be set
  - A convex or piecewise-linear objective (or one that can be reformulated as such)
    over the decomposed variables
  produces:
  - An exact MILP whose continuous relaxation is tight (no spurious simultaneous activation
    of mutually exclusive sub-variables)
  - Binary-variable-augmented linear constraints that encode the original non-convex
    complementarity exactly
  - A tractable optimization problem solvable by standard MILP solvers with guaranteed
    global optimality
  conflicts_with:
  - Systems with a large number of mutually exclusive sub-variable pairs, where binary
    variable count scales prohibitively with time steps or terminal configurations
  - Problems where the objective is inherently non-convex and non-piecewise-linear,
    preventing clean MILP reformulation
  - Continuous or unbounded sub-variable domains where big-M constants cannot be set
    without destroying relaxation tightness
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a non-convex bilinear complementarity constraint over decomposed
    sub-variables with an exact mixed-integer linear reformulation via disjunctive
    linearization, reducing a bilinear program to a tractable MILP with guaranteed
    global optimality.

    '
  before_state: 'A decision variable is decomposed into two or more sub-variables,
    each associated with a distinct mode or channel, subject to a non-convex complementarity
    constraint (product of sub-variables ≥ 0) that enforces mutual exclusivity — at
    most one sub-variable may be active in any given direction at any time.

    '
  obstacle: 'The bilinear complementarity constraint is non-convex; standard convex
    relaxations (e.g., McCormick envelopes) produce a weak relaxation that admits
    physically meaningless simultaneous activation of all sub-variables, destroying
    solution feasibility and optimality guarantees.

    '
  transformation: 'Apply disjunctive linearization: introduce binary indicator variables
    for each sub-variable''s activation mode, then encode the complementarity as a
    set of linear constraints coupled to these binaries (big-M or convex-hull reformulation),
    yielding an exact MILP whose feasible set is the union of the original non-convex
    feasible regions.

    '
  invariant_exploited: 'The complementarity constraint defines a union of convex polyhedral
    regions (each sub-variable restricted to one sign); disjunctive programming exploits
    this disjunctive structure to represent the non-convex feasible set exactly as
    a mixed-integer linear set without loss or relaxation.

    '
  cost_paid: 'Introduction of binary variables whose count scales linearly with the
    number of decomposed sub-variable pairs and time steps; computational cost of
    branch-and-bound grows combinatorially in the worst case, though practical performance
    remains tractable for moderate problem sizes.

    '
  preconditions:
  - Sub-variables are bounded within finite intervals so that big-M constants or convex-hull
    vertices can be determined
  - The objective function is convex or can be reformulated as a convex piecewise-linear
    function over the decomposed variables
  - The number of mutually exclusive sub-variable pairs is moderate enough that the
    MILP solver can handle the resulting binary variable count within acceptable time
  failure_modes:
  - When the number of sub-variable pairs or time steps is very large, the binary
    variable count explodes and branch-and-bound becomes intractable
  - When sub-variable bounds are very loose or poorly chosen, big-M constants inflate
    the LP relaxation gap, degrading solver performance toward LP-bound weakness similar
    to McCormick relaxation
  - When the objective is non-convex and non-piecewise-linear, the MILP reformulation
    of the constraint alone does not yield a tractable overall problem
sources:
- id: ARXIV-2310.00775
  title: Multi-market Optimal Energy Storage Arbitrage with Capacity Blocking for
    Emergency Services
  url: https://arxiv.org/abs/2310.00775
solves:
- P-multi-market-optimal-energy-storage-arbitrage-with-capac
uses:
- disjunctive-linearization
- piecewise-linear-cost-reformulation
- interconnector-price-adjustment
breaks_obstacle:
- bilinear-complementarity-intractability
- weak-relaxation-simultaneous-activation
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 63.22
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-02
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A grid-scale battery sitting between two price-divergent markets can capture inter-regional arbitrage profit only if the nonlinear "either-or" constraint (charge from one grid *or* the other, never both) is exactly reformulated into a tractable MILP via disjunctive linearization, while simultaneously reserving capacity for emergency services [s:003][s:007].
- **The Trick:** The bilinear constraint $x_i^{\text{a}} \cdot x_i^{\text{b}} \geq 0$ — which enforces that the battery cannot charge and discharge simultaneously across two grids — is non-convex and intractable in its raw form; the authors replace it with an exact mixed-integer linear reformulation using disjunctive linearization, turning a bilinear program into a solvable MILP [s:041][s:042].
- **Counterfactual:** Without the exact MILP reformulation, conventional McCormick relaxation of the bilinear term produces a weak relaxation that permits simultaneous charging and discharging — physically meaningless solutions that destroy the arbitrage revenue estimate [s:041].

## 1. What Was the Problem?

Grid-scale batteries are increasingly deployed at the boundary of interconnected power markets, where AC and DC interconnectors link previously decoupled energy zones [s:006]. These batteries face a multi-objective challenge: they must simultaneously participate in energy arbitrage across two or more markets *and* reserve a portion of their capacity for emergency services mandated by bilateral contracts or grid codes [s:006][s:007]. Real-world examples include the Victorian Big Battery (300 MW, 450 MWh), which blocks 250 MW as a "virtual transmission line" during summer, and the Hornsdale Power Reserve (100 MW / 129 MWh), which provides backup power during grid outages [s:010][s:011]. The Moss Landing battery (400 MW, 1600 MWh) is bounded by a 10-year resource adequacy contract for 100 MW / 400 MWh [s:013]. The core problem is to build a computationally efficient optimization model that lets a battery operator simultaneously arbitrage across multiple markets while respecting interconnector capacity limits, storage efficiency, ramping constraints, and emergency-service capacity blocking [s:007][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is that a battery participating in two markets must decide, at every time step, whether to charge or discharge from grid A, grid B, or neither — but never both simultaneously [s:041]. This "either-or" requirement translates into the bilinear constraint $x_i^{\text{a}} \cdot x_i^{\text{b}} \geq 0$, which is non-convex and intractable in its raw form [s:041]. Conventional approaches for handling bilinear terms, such as McCormick relaxation, are unsuitable because the relaxation can be very weak and provides impractical simultaneous charging and discharging solutions for the battery [s:041]. Prior literature on multi-regional energy market participation for storage was also limited — earlier works examined single interconnector arbitrage (e.g., the Anglo-French IFA) or explored decoupled markets without a unified MILP formulation that jointly handles interconnector capacity, efficiency losses, interconnector rent, and capacity blocking for emergency services [s:008][s:016].

## 3. What Solution Worked

The authors formulate a Mixed-Integer Linear Programming (MILP) model that exactly reformulates the inter-regional energy arbitrage problem [s:003][s:016]. The model splits the battery's energy change into two components — $x_i^{\text{a}}$ for grid A and $x_i^{\text{b}}$ for grid B — subject to a combined ramping constraint $(x_i^{\text{a}} + x_i^{\text{b}}) \in [X_{\min}, X_{\max}]$ [s:041]. The bilinear complementarity constraint is handled via disjunctive linearization, yielding a convex piecewise linear cost function with linear constraints and binary variables [s:042]. The model incorporates interconnector efficiency $\eta_{\text{line}}$, interconnector rent $\zeta_i$, and adjusted buying/selling prices that account for line losses and toll charges [s:037][s:038]. Two capacity-limit selection models are proposed for storage owners providing emergency services, enabling assessment of how much capacity to block [s:004]. The framework evaluates revenue, operational cycles, payback period, shelf life, and computation times across realistic case studies involving Belgium–UK interconnections [s:004][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the battery state dynamics.** The battery energy level evolves as $b_i = b_{i-1} + x_i$, bounded by $[b_{\min}, b_{\max}]$, where $x_i = h\delta_i$ is the energy change per time step and $\delta_i \in [\delta_{\min}, \delta_{\max}]$ is the ramp rate [s:033].
2. **Model charging/discharging power with efficiency.** The power consumed is $f(x_i) = \frac{\max(0, x_i)}{h\eta_{\text{ch}}} - \frac{\eta_{\text{dis}}\max(0, -x_i)}{h}$, incorporating separate charge and discharge efficiencies, further modified by inverter efficiency $\eta_{\text{inv}}$ [s:033][s:035].
3. **Compute adjusted cross-border prices.** The buying price seen in grid A for charging from grid B is $\widetilde{P}_i^{\text{b,b}} = (P_i^{\text{b,b}} + \zeta_i) / \eta_{\text{line}}$, and the selling price is $\widetilde{P}_i^{\text{s,b}} = (P_i^{\text{s,b}} - \zeta_i)\eta_{\text{line}}$, both penalized by interconnector losses and rent [s:038].
4. **Split the decision into two grid-specific variables.** The battery's energy change is decomposed into $x_i^{\text{a}}$ (grid A) and $x_i^{\text{b}}$ (grid B), each within $[X_{\min}, X_{\max}]$, with the combined ramping constraint $(x_i^{\text{a}} + x_i^{\text{b}}) \in [X_{\min}, X_{\max}]$ [s:041].
5. **Enforce mutual exclusivity via disjunctive linearization.** The constraint $x_i^{\text{a}} \cdot x_i^{\text{b}} \geq 0$ — ensuring the battery never charges and discharges simultaneously — is exactly reformulated using disjunctive linearization into binary-variable MILP constraints, avoiding the weak McCormick relaxation [s:041][s:042].
6. **Solve the resulting MILP.** The final problem is a constrained minimization of a convex piecewise linear cost function with linear constraints and binary variables, solvable with standard MILP solvers [s:042].
7. **Assess capacity blocking for emergency services.** Two capacity-limit selection models determine how much battery capacity to reserve, evaluated through revenue, operational cycles, payback period, and shelf life metrics [s:004][s:016].

## 5. Concrete Walkthrough / Core Equation

Let us build a tiny deterministic example to verify the core price-adjustment and cost logic for inter-regional arbitrage. Suppose the battery is in grid A (Belgium) and considers charging from grid B (UK). We set: UK buying price $P^{\text{b,b}} = 50$ €/MWh, interconnector rent $\zeta = 5$ €/MWh, interconnector efficiency $\eta_{\text{line}} = 0.95$, charge efficiency $\eta_{\text{ch}}^* = 0.90$, and a charging power of 100 MW over $h = 1$ hour (so $x_i^{\text{b}} = +100$ MWh, positive = charging per the paper's convention). The adjusted buying price and cost should follow equations (3) and (10) from the paper [s:038][s:040].

```python
# [d:toy_check]
import numpy as np

# Parameters (constructed toy values, not from paper)
P_buy_B = 50.0        # UK buying price (EUR/MWh)
zeta = 5.0            # interconnector rent (EUR/MWh)
eta_line = 0.95       # interconnector efficiency
eta_ch_star = 0.90    # combined charge + inverter efficiency
h = 1.0               # 1-hour time step
x_b_charge = 100.0    # positive = charging per paper convention [s:033]

# Adjusted buying price seen in grid A for charging from grid B [s:038]
P_tilde_buy_B = (P_buy_B + zeta) / eta_line
assert np.isclose(P_tilde_buy_B, 55.0 / 0.95), f"Got {P_tilde_buy_B}"

# Cost of charging from grid B [s:040]
# C_b = P_tilde_buy_B * max(0, x_b) / eta_ch_star
C_b_charge = P_tilde_buy_B * (max(0.0, x_b_charge) / eta_ch_star)
assert np.isclose(C_b_charge, (55.0 / 0.95) * 100.0 / 0.90), f"Got {C_b_charge}"

# Now discharging to grid A at selling price
P_sell_A = 80.0  # Belgium selling price
eta_dis_star = 0.90
x_b_discharge = -100.0  # negative = discharging
# C_b for discharging to grid A: -P_sell_A * x_b * eta_dis_star
C_b_discharge_A = -P_sell_A * x_b_discharge * eta_dis_star
assert np.isclose(C_b_discharge_A, 7200.0), f"Got {C_b_discharge_A}"

# Profit = revenue from discharging in A minus cost of charging from B
profit = C_b_discharge_A - C_b_charge
assert profit > 0, "Arbitrage should be profitable: buy low in UK, sell high in Belgium"
print(f"Adjusted buy price from B: {P_tilde_buy_B:.4f} EUR/MWh")
print(f"Charge cost: {C_b_charge:.4f} EUR")
print(f"Discharge revenue: {C_b_discharge_A:.4f} EUR")
print(f"Profit: {profit:.4f} EUR")
```

The adjusted buying price rises above the raw UK price due to rent and line losses, while selling at a higher price in grid A yields positive profit after efficiency losses — confirming the arbitrage logic encoded in equations (3)–(4) and (10) [s:038][s:040].

## 6. Verification & Where It Breaks

The model was validated on two realistic case studies: (1) the existing 1 GW NEMO Link HVDC interconnector between Belgium and the UK, and (2) the planned 3.5 GW Princess Elisabeth Energy Island (PEEI) Hybrid Offshore Asset with Nautilus HVDC (1.4 GW) and HVAC (2.1 GW) connections [s:017][s:021]. Historical ENTSO-E data from 2019–2020 was used for market prices, demand, and realized flows, with the 2020 Brexit departure providing a natural experiment for price decoupling [s:022]. Performance was assessed via revenue, operational cycles, payback period, shelf life, and computation times [s:004]. The model assumes the battery and interconnector are owned by different entities, consistent with EU regulation 2019/943 [s:015]. Key limitations include: the assumption of full flow-based market coupling by 2030 (which may not materialize) [s:030], the idealized offshore wind bidding strategy at 95% of market price [s:027], and the reliance on historical price data that may not capture future market dynamics post-Brexit or post-PEEI commissioning [s:022][s:030]. The disjunctive linearization is exact but introduces binary variables whose computational cost scales with the number of time steps and interconnector configurations, which could become a bottleneck for very large-scale or multi-terminal systems [s:042].
