---
schema_version: '2.1'
id: ARXIV-1905.13180
kind: solved_problem
title: Thermal Responses of Connected HEVs Engine and Aftertreatment Systems to Eco-Driving
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2d5ffcb208a7e0d630c7d6fe9eed2a74f15d4deca471359ffa1d8f97baa6a15b
one_sentence_insight: Eco-driving speed optimization for connected HEVs saves about
  16% fuel but slows engine and catalyst warm-up, raising tailpipe HC emissions by
  3.4% on average.
the_trick: A two-stage sequential optimization first plans a smooth speed trajectory
  via a predicted green window from a shockwave profile model, then runs dynamic programming
  to find the optimal engine-battery power split. Crucially, the framework explicitly
  evaluates the thermal response—coolant and catalyst temperatures—after optimizing
  fuel economy, exposing the emission trade-off that a fuel-only planner would miss.
  The DP power split partially compensates by running the engine during stops to charge
  the battery, raising thermal mass temperatures compared to rule-based control.
counterfactual: Without the sequential framework, a planner optimizing only fuel economy
  would produce smoother speed profiles that reduce engine heat generation, delaying
  catalyst light-off past 200°C and worsening HC conversion efficiency. The emission
  penalty of eco-driving would remain invisible because no prior study jointly tracked
  speed, power split, and thermal state.
enabling_conditions:
- V2I communication providing real-time vehicle positions and signal phasing for shockwave-based
  green window prediction
- Experimentally validated thermal models for engine coolant and three-way catalytic
  converter temperatures
- Dynamic programming with full driving cycle knowledge to compute globally optimal
  power split
- Hybrid electric vehicle architecture allowing engine-off stops with battery-powered
  auxiliary loads
problem_structure:
  objects: Discrete-time speed trajectory v(k), engine-battery power split P_eng(k)
    and P_batt(k), engine coolant temperature T_cl(k), catalyst temperature T_cat(k),
    battery state of charge SOC(k), and catalyst conversion efficiencies for HC, CO,
    and NOx as static functions of T_cat.
  unknown: Optimal speed trajectory and power split sequence that minimizes cumulative
    fuel consumption while tracking the thermal penalty on aftertreatment light-off
    and emission conversion efficiency.
  constraints: Battery SOC dynamics with terminal cost, engine operating only at optimal
    operating line or fully off, constant auxiliary load P_aux, catalyst light-off
    threshold near 200°C, and speed profiles constrained to four trigonometric modes
    within the green window.
  objective: Minimize total fuel consumption over the driving cycle subject to SOC
    feasibility, then evaluate the resulting thermal and emission trade-off as a secondary
    criterion.
  regime: Warm/hot ambient conditions (T_amb ≈ 30°C) with pre-warmed engine (T_cl
    > 50°C), urban signalized intersection scenarios with moderate queuing, and driving
    cycles of finite horizon where DP is computed offline.
  invariants: Energy conservation in the power loop (traction plus auxiliary demand
    equals engine plus battery output), monotonic relationship between catalyst temperature
    and conversion efficiency for each pollutant, and the physical coupling that lower
    engine power reduces both fuel consumption and waste heat into the coolant.
failed_attempts:
- approach: Speed trajectory optimization focused exclusively on traction-related
    losses without tracking thermal state
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior CAV research optimized speed profiles to reduce traction losses
    but did not monitor engine coolant or catalyst temperatures, making the emission
    penalty of smoother driving completely invisible because the thermal loop was
    unobserved.
  span: s:002
- approach: Rule-based power-split controllers that turn off the engine during stops
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Rule-based controllers shut down the engine at idle and rely solely
    on the battery for auxiliary loads, which starves the thermal loop of heat during
    stops and causes catalyst temperature to decay below light-off, a regime breakdown
    that compounds over repeated stop-and-go cycles.
  span: s:013
operator_interface:
  requires:
  - A two-timescale system where a fast control variable (power split) and a slow
    state variable (thermal temperature) are coupled through a shared energy balance
  - A predictive model of the external disturbance (traffic signal phasing / queue
    dynamics) available via communication or estimation
  - A monotone or near-monotone mapping from the fast control to the slow state (reducing
    control effort reduces heat input)
  produces:
  - A Pareto-aware control policy that optimizes the fast objective while explicitly
    quantifying the slow-state penalty, enabling constraint-aware trade-off selection
  - Per-step thermal state trajectories (coolant and catalyst temperatures) as side-outputs
    of the optimization, not as post-hoc checks
  conflicts_with:
  - Cold-start regimes where the slow state is far below its operating threshold and
    the fast control is thermally constrained (power split must prioritize warm-up,
    inverting the objective)
  - Systems where the slow state has non-monotone or threshold-dependent response
    to the fast control (e.g., phase-change thermal buffers)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a coupled fast-control / slow-state optimization into
    a sequential two-stage procedure—first optimizing the fast trajectory under an
    external constraint window, then optimizing the fast control policy given the
    fixed trajectory—while explicitly evaluating the slow-state response as a diagnostic
    side-output to expose hidden penalties invisible to the fast objective alone.

    '
  before_state: 'A single-objective controller optimizes only the fast variable (e.g.,
    fuel consumption) over a coupled system whose slow state variable (e.g., temperature)
    evolves on a longer timescale and whose performance depends nonlinearly on that
    slow state.

    '
  obstacle: 'The fast objective and the slow-state constraint are coupled through
    shared dynamics, but the fast objective is blind to the slow-state penalty; optimizing
    only the fast variable silently degrades the slow-state-dependent performance
    metric, creating a hidden trade-off that cannot be seen without joint evaluation.

    '
  transformation: '(1) Use a predictive model of the external constraint window to
    plan the fast trajectory (Stage I). (2) Fix the trajectory and solve the fast
    control allocation via dynamic programming over the discrete control space (Stage
    II). (3) Propagate the slow-state dynamics forward under the Stage-II control
    policy to compute the slow-state trajectory as a diagnostic output, revealing
    the penalty on the slow-state-dependent metric.

    '
  invariant_exploited: 'Timescale separation: the fast control variable can be optimized
    conditionally on a fixed trajectory without loss of optimality in the fast objective,
    while the slow state evolves quasi-statically relative to the fast decisions,
    making sequential decomposition near-optimal for the fast objective and exact
    for exposing the slow-state penalty.

    '
  cost_paid: 'Sub-optimality of the sequential decomposition relative to a joint fast+slow
    optimization (the slow-state penalty is exposed but not actively constrained during
    Stage II); reliance on a predictive model of the external constraint window whose
    accuracy bounds Stage-I quality; computational cost of forward-propagating the
    slow-state model as a post-optimization diagnostic.

    '
  preconditions:
  - Timescale separation between fast control dynamics and slow state dynamics (ratio
    >> 1)
  - A predictive or communicable model of the external constraint window (e.g., signal
    phasing, queue dynamics)
  - Monotone coupling from fast control effort to slow-state heat/input generation
  - Discrete or discretizable fast control space amenable to dynamic programming
  failure_modes:
  - Cold-start or far-from-equilibrium initial conditions where the slow state is
    below a critical threshold and the fast control must prioritize slow-state warming,
    inverting the decomposition order
  - Non-monotone or hysteretic slow-state dynamics (e.g., phase-change thermal storage)
    that break the quasi-static assumption
  - External constraint window prediction error large enough to invalidate the Stage-I
    trajectory, compounding into Stage-II sub-optimality
  - Very smooth fast trajectories where the slow-state penalty exceeds a hard constraint
    boundary, making the exposed penalty a violation rather than a trade-off
sources:
- id: ARXIV-1905.13180
  title: Thermal Responses of Connected HEVs Engine and Aftertreatment Systems to
    Eco-Driving
  url: https://arxiv.org/abs/1905.13180
solves:
- P-thermal-responses-of-connected-hevs-engine-and-aftertrea
uses:
- sequential-decomposition-optimization
- dynamic-programming-power-allocation
- predictive-traffic-shockwave-model
- lumped-parameter-thermal-tracking
breaks_obstacle:
- blind-eco-driving-thermal-penalty
- coupled-power-thermal-loop-invisibility
depends_on: []
combines_with:
- ARXIV-2605.21790
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 56.18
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

- **One-Sentence Insight:** Eco-driving speed optimization for connected HEVs saves ~16 % fuel but simultaneously slows engine coolant and catalytic converter warm-up, which can raise tailpipe HC emissions by 3.4 % on average [s:001][s:041].
- **The Trick:** A two-stage sequential optimization—first planning the speed trajectory via a predicted green window from a shockwave profile model, then running dynamic programming for optimal engine/battery power split—lets the planner capture fuel savings while explicitly exposing the thermal penalty on aftertreatment light-off [s:004][s:034].
- **Counterfactual:** Without the sequential framework, a planner optimizing only fuel economy would miss that smoother speed profiles reduce engine heat generation, delaying catalyst light-off past 200 °C and worsening HC conversion efficiency [s:017][s:034].

## 1. What Was the Problem?

Connected and automated vehicles (CAVs) can use V2I/V2V communication to optimize speed trajectories for fuel economy, but the thermal consequences of such eco-driving on the engine coolant and exhaust aftertreatment system had not been fully investigated [s:001][s:002]. In hybrid electric vehicles, the power loop (traction and auxiliary loads drawing from the battery and engine) is tightly coupled to the thermal loop (coolant temperature driving catalyst conversion efficiency) [s:003][s:009]. The catalytic converter's ability to convert HC, CO, and NOx is a strong function of catalyst temperature $T_{cat}$, which does not reach 50 % conversion efficiency ("light-off") until about 200 °C [s:017]. Eco-driving strategies that smooth speed profiles and reduce aggressive engine operation could inadvertently slow thermal warm-up, creating a trade-off between fuel savings and emission compliance that no prior study had quantified [s:002][s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Most prior CAV research focused exclusively on reducing traction-related losses through speed trajectory optimization, with little attention paid to the impact on thermal responses of the engine and aftertreatment system [s:002]. The bottleneck was twofold. First, eco-driving smooths acceleration events, which reduces engine speed excursions and therefore reduces heat generation $\dot{Q}_{fuel}$ relative to $\dot{Q}_{exh} + \dot{Q}_{rad}$, slowing coolant warm-up [s:015][s:034]. Second, rule-based power-split controllers turn off the engine during stops and rely solely on the battery for auxiliary loads like A/C ($P_{aux}$ up to 2.5 kW), which further starves the thermal loop of heat during idle periods [s:013][s:031]. Without a framework that jointly optimizes speed and power split while tracking coolant and catalyst temperatures, the emission penalty of eco-driving remained invisible [s:003][s:033].

## 3. What Solution Worked

The authors proposed a sequential optimization framework with two stages [s:004]. Stage I uses a modified shockwave profile model (SPM) to predict queuing dynamics at signalized intersections and generates a green window, then plans a trigonometric speed profile (slow down, speed up, cruise, or stop) to pass through the intersection efficiently [s:006][s:020][s:021]. Stage II applies dynamic programming (DP) to find the optimal power split between engine and battery, minimizing total fuel consumption subject to SOC dynamics and engine operating constraints (engine off or engine on at optimal operating line) [s:022][s:023][s:024][s:025][s:026]. Crucially, the framework then evaluates the thermal response—coolant temperature $T_{cl}$ and catalyst temperature $T_{cat}$—using experimentally validated thermal models, revealing the emission trade-off [s:004][s:033]. The DP-based power split partially mitigates the thermal penalty by running the engine during stops to charge the battery, raising $T_{cl}$ and $T_{cat}$ compared to rule-based control [s:031][s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Traffic prediction via SPM:** V2I communication provides real-time vehicle positions and signal phasing; the modified shockwave profile model predicts queuing dynamics and computes a green window for the eco-driving vehicle [s:005][s:006][s:008].
2. **Stage I speed planning:** Given the green window, the algorithm selects one of four speed profiles (slow down, speed up, cruise at ≥70 % speed limit, or stop) using trigonometric profiles to produce a smooth, fuel-efficient trajectory [s:020][s:021].
3. **Stage II DP power split:** With the optimized traction power $P_{M/G}$ and constant auxiliary load $P_{aux}=1700$ W as inputs, DP minimizes cumulative fuel $W_f$ plus terminal SOC cost, choosing engine mode ($e_{mode}=1$ off or $e_{mode}=2$ on) and battery power at each step [s:019][s:022][s:023][s:024][s:025][s:026].
4. **Thermal model evaluation:** Engine coolant temperature evolves as $T_{cl}(k+1) = T_{cl}(k) + \frac{1}{M_e C_e}(\dot{Q}_{fuel} - P_{eng} - \dot{Q}_{exh} - \dot{Q}_{air} - \dot{Q}_{rad} - \dot{Q}_{heat})$, capturing the coupling between engine load and heat generation [s:015][s:016].
5. **Catalyst temperature tracking:** The ADVISOR-based TWC model maps $T_{cl}$ to exhaust temperature and then to $T_{cat}$, with conversion efficiencies for HC, CO, and NOx as static functions of $T_{cat}$ [s:017].
6. **Result:** Sequential optimization achieved 16 % average energy savings, reduced CO by 8.8 % and NOx by 17.4 %, but increased HC by 3.4 % due to slower catalyst warm-up [s:028][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified discrete-time coolant temperature model to see why eco-driving slows warm-up [d:toy_check]. The core update is $T_{cl}(k+1) = T_{cl}(k) + \frac{1}{M_e C_e}(\dot{Q}_{fuel}(k) - P_{eng}(k) - \dot{Q}_{exh}(k) - \dot{Q}_{rad}(k))$ [s:015]. We set $M_e C_e = 10\,000$ J/K (lumped engine thermal mass), $\dot{Q}_{rad} = 0.02\,T_{cl}$ (proportional radiator loss), $\dot{Q}_{exh} = 0.3\,P_{eng}$, and compare an aggressive profile ($P_{eng}=80$ kW for 10 s) versus an eco-driving profile ($P_{eng}=30$ kW for 10 s), both starting at $T_{cl}=50$ °C [d:toy_check].

```python
# [d:toy_check]
import numpy as np

MeCe = 10000.0  # J/K, lumped engine thermal mass
Qexh_frac = 0.3  # fraction of P_eng lost as exhaust heat
rad_coeff = 0.02  # W/K, proportional radiator loss coefficient

def simulate_Tcl(P_eng_list, T_cl0=50.0):
    T_cl = T_cl0
    for P_eng in P_eng_list:
        Q_fuel = P_eng / 0.30  # assume 30% brake thermal efficiency
        Q_exh = Qexh_frac * P_eng
        Q_rad = rad_coeff * T_cl
        T_cl = T_cl + (Q_fuel - P_eng - Q_exh - Q_rad) / MeCe
    return T_cl

# Aggressive: 80 kW for 10 steps
T_aggr = simulate_Tcl([80000.0]*10)
# Eco-driving: 30 kW for 10 steps
T_eco = simulate_Tcl([30000.0]*10)

# Eco-driving should produce lower coolant temperature rise
assert T_eco < T_aggr, "Eco-driving should yield lower T_cl"
# Both should warm up from 50°C
assert T_aggr > 50.0 and T_eco > 50.0, "Both should warm up"
print(f"Aggressive T_cl = {T_aggr:.4f} °C, Eco T_cl = {T_eco:.4f} °C")
```

The assertion confirms that lower engine power in eco-driving produces less net heat into the coolant, directly explaining the slower catalyst warm-up observed in the paper [s:034][d:toy_check].

## 6. Verification & Where It Breaks

The thermal models were experimentally validated on a 2017 MY Prius over highway and city driving cycles in Ann Arbor, MI [s:016]. The SOC model was identified from experimental data with 1-second sampling [s:013]. The TWC model was parameterized to fit measured $T_{cat}$ data from the same test vehicle [s:017]. However, the study assumes warm/hot weather ($T_{amb}=30$ °C) and a pre-warmed engine ($T_{cl}>50$ °C), so cold-start conditions where power split is thermally constrained are not covered [s:033]. The analysis also assumes a constant $P_{aux}=1700$ W and no cabin heating demand, which would change the thermal balance in winter [s:019][s:016]. The DP solution is computed offline over the full driving cycle and is not causal, so real-time implementability requires further work [s:022]. Finally, the HC emission increase of 3.4 % is an average; individual cases show larger penalties when the optimized speed profile is very smooth and the initial $T_{cat}$ is well below light-off [s:041][s:034].
