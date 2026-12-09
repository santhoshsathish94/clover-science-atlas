---
schema_version: '2.1'
id: W2024989408
kind: solved_problem
title: Evaluation of Lithium-Ion Battery Equivalent Circuit Models for State of Charge
  Estimation by an Experimental Approach
year: 2011
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 3391d7a5b13bac7f895b25713e51ea1c68785a8bd0d1a17328ecac42dde38a49
one_sentence_insight: Splitting a single RC polarization branch into two distinct
  RC pairs—one for fast electrochemical and one for slow concentration polarization—cuts
  maximum voltage error to 0.2183 V and SoC error to 0.0309.
the_trick: Instead of lumping all internal polarization into one parallel RC network,
  the DP model assigns separate resistance-capacitance pairs (R_pa, C_pa) for electrochemical
  polarization and (R_pc, C_pc) for concentration polarization, each with its own
  time constant. This lets the model resolve two physically distinct transient voltage
  responses that a single RC pair cannot separate, dramatically improving both voltage
  fidelity and real-time SoC estimation accuracy.
counterfactual: Without the second RC pair, the Thevenin model's maximum voltage error
  rises to 0.2967 V and its maximum SoC error to 0.0500, because a single time constant
  cannot capture both fast and slow polarization dynamics simultaneously. The simpler
  Rint model, which omits polarization entirely, reaches 1.6229 V maximum voltage
  error, confirming that ignoring polarization dynamics degrades both voltage tracking
  and state estimation.
enabling_conditions:
- HPPC test data at 0.1 SoC intervals provides sufficient excitation to identify two
  distinct time constants via genetic algorithm optimization.
- A fixed 20 °C operating temperature isolates the polarization dynamics from temperature-dependent
  parameter drift.
- The Robust Extended Kalman Filter can consume the DP model's three-state discretized
  form (U_pa, U_pc, SoC) for real-time estimation without divergence.
problem_structure:
  objects: A lithium-ion battery module (LiMn2O4) whose terminal voltage is modeled
    as a lumped-parameter electrical network of voltage sources, resistors, and capacitors
    representing ohmic drop and polarization dynamics.
  unknown: The state-of-charge (SoC) trajectory as a function of time, estimated from
    measured terminal voltage and known load current.
  constraints: The model must remain in discrete-time state-space form suitable for
    real-time filtering; parameters are identified at fixed temperature (20 °C) from
    HPPC pulse tests; the OCV-SoC relationship is treated as a known nonlinear map.
  objective: Minimize the maximum and mean voltage prediction error across dynamic
    load profiles, and minimize the maximum and variance of SoC estimation error under
    the REKF.
  regime: Dynamic discharge profiles (DST, FUDS) at moderate C-rates on a single battery
    module at constant ambient temperature; parameters identified at discrete SoC
    grid points from 0.1 to 1.0.
  invariants: The open-circuit voltage as a function of SoC is treated as invariant;
    the total terminal voltage equation U_L = U_oc - U_pa - U_pc - I_L * R_o conserves
    Kirchhoff's voltage law; each RC pair's steady-state polarization voltage converges
    to R * I_L.
failed_attempts:
- approach: Rint model (open-circuit voltage source plus single ohmic resistance)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Rint model completely ignores polarization dynamics, producing
    a maximum terminal voltage error of 1.6229 V (2.8176% error rate) because it cannot
    represent any transient voltage response beyond the instantaneous ohmic drop.
  span: s:019
- approach: RC model (two capacitors and three resistors, designed by SAFT Battery
    Company)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The RC model achieves a maximum error of 1.0785 V but its structure
    does not cleanly map to the physical polarization mechanisms, leaving it unable
    to accurately capture the distinct electrochemical and concentration polarization
    transients.
  span: s:019
- approach: Thevenin model (single parallel RC pair added to Rint)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Thevenin model lumps electrochemical and concentration polarization
    into a single time constant, which causes inaccurate simulation at the end of
    charge or discharge and yields a maximum voltage error of 0.2967 V—better than
    simpler models but still insufficient for precise SoC tracking.
  span: s:008
- approach: PNGV model (Thevenin plus a series capacitor C_PN to track OCV drift)
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The extra capacitor C_PN introduces a fluctuation in the battery
    model output, causing a larger maximum error of 0.5772 V than the simpler Thevenin
    model, because the additional state creates numerical instability without resolving
    the fundamental polarization separation problem.
  span: s:019
operator_interface:
  requires:
  - A system whose output response is a superposition of at least two distinct-rate
    transient modes driven by the same input
  - Each transient mode must be individually identifiable from input-output data (sufficient
    excitation to separate time constants)
  - A parameterized state-space or transfer-function representation admitting additive
    decomposition of the output into per-mode contributions
  produces:
  - A state-space model with one state variable per resolved transient mode, each
    governed by its own first-order linear dynamics with a distinct time constant
  - Improved output-tracking fidelity proportional to the ratio of the slowest to
    fastest unresolved time constants
  conflicts_with:
  - When all transient modes share nearly identical time constants (ratio < ~3), the
    decomposition is ill-conditioned and the extra states add noise without reducing
    error
  - When the system is driven by multiple unmeasured inputs that couple into the same
    output, the per-mode attribution becomes non-identifiable without additional sensors
    or constraints
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a single lumped dynamic response into two or more additive
    first-order subsystems, each assigned its own time constant, so that transient
    modes operating at different temporal scales are resolved independently rather
    than conflated into one effective rate.

    '
  before_state: 'A dynamic system whose output is modeled as a single lumped transient
    (one resistance-capacitance pair or one relaxation mode) superimposed on an instantaneous
    gain, unable to distinguish fast from slow internal processes.

    '
  obstacle: 'Two or more physically distinct relaxation processes with different time
    constants are lumped into a single effective time constant, causing systematic
    residual error at transitions where the faster and slower modes diverge in amplitude.

    '
  transformation: 'Replace the single lumped dynamic element with a parallel sum of
    N first-order subsystems, each with its own (R_i, C_i) pair and time constant
    tau_i = R_i * C_i, so the total output is the superposition of all resolved modes
    plus the instantaneous term. Parameters are identified by optimizing the set of
    time constants (e.g., via evolutionary search) and then solving for remaining
    amplitudes by linear regression.

    '
  invariant_exploited: 'Linear superposition of independent first-order responses:
    each mode evolves autonomously under its own exponential kernel exp(-t/tau_i)
    and contributes additively to the output, so resolving one mode does not perturb
    the others.

    '
  cost_paid: 'One additional state variable (and two additional parameters) per resolved
    mode; the parameter identification requires a global optimizer over the time-constant
    vector, which is more expensive than a single linear fit but remains tractable
    for N <= 3 modes.

    '
  preconditions:
  - The system must exhibit at least two distinguishable transient time constants
    in its impulse or step response
  - The input signal must contain frequency content spanning both time constants (persistent
    excitation) to enable identification
  - The modes must be approximately linear and additive over the operating range
  failure_modes:
  - If the two time constants are too close in magnitude, the optimization landscape
    becomes flat and the decomposition is non-identifiable
  - If the system is operated outside the temperature or loading range used for identification,
    the time constants drift and the decomposition loses accuracy
  - Adding more than two modes yields diminishing returns when higher-order modes
    have negligible amplitude relative to measurement noise
sources:
- id: W2024989408
  title: Evaluation of Lithium-Ion Battery Equivalent Circuit Models for State of
    Charge Estimation by an Experimental Approach
  url: https://doi.org/10.3390/en4040582
solves:
- P-evaluation-of-lithium-ion-battery-equivalent-circuit-mod
uses:
- dual-time-constant-polarization-decomposition
breaks_obstacle:
- single-time-constant-lumping-obscures-multi-rate-dynamics
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d6a5ea164a7c
  domain_engineer:
    role: eng-06
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.68
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Adding a second RC pair to the Thevenin equivalent circuit—separating electrochemical from concentration polarization—yields a Dual Polarization (DP) model whose maximum voltage error drops to 0.2183 V and whose maximum SoC estimation error drops to 0.0309, the best among five competing models [s:019][s:027].
- **The Trick:** Instead of lumping all polarization into one RC branch, the DP model assigns distinct resistances and capacitances ($R_{pa}, C_{pa}$ for electrochemical polarization and $R_{pc}, C_{pc}$ for concentration polarization), allowing the model to capture two physically different transient responses that a single RC pair cannot resolve [s:008][s:010].
- **Counterfactual:** Without the second RC pair, the Thevenin model's maximum voltage error is 0.2967 V and its maximum SoC error is 0.0500; the simpler Rint model (no polarization at all) reaches 1.6229 V maximum voltage error and 0.0462 maximum SoC error, confirming that ignoring polarization dynamics degrades both voltage fidelity and state estimation [s:019][s:027].

## 1. What Was the Problem?
Lithium-ion batteries power electric vehicles, but their nonlinear electrochemistry makes accurate real-time state-of-charge (SoC) estimation difficult [s:004]. Equivalent circuit models approximate the battery's terminal voltage as a function of load current, open-circuit voltage, and internal dynamics, but different model structures capture different levels of polarization detail [s:005]. The core challenge is finding a model complex enough to track fast voltage transients during dynamic load profiles yet simple enough to feed a real-time estimator like the Robust Extended Kalman Filter (REKF) without divergence [s:020]. The authors test five models—Rint, RC, Thevenin, PNGV, and a newly proposed DP model—on a $\text{LiMn}_2\text{O}_4$ battery module at 20 °C, using HPPC test data for parameter identification and FUDS cycles for SoC estimation validation [s:012][s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Rint model, consisting of only an open-circuit voltage source and a single ohmic resistance $R_o$, completely ignores polarization dynamics and produces a maximum terminal voltage error of 1.6229 V (2.8176% error rate) [s:019]. The RC model, designed by SAFT Battery Company with two capacitors and three resistors, achieves a maximum error of 1.0785 V but still underperforms because its structure does not cleanly map to the physical polarization mechanisms [s:005][s:019]. The Thevenin model adds one parallel RC pair to capture polarization, reducing maximum voltage error to 0.2967 V, but it lumps electrochemical and concentration polarization into a single time constant, which causes inaccurate simulation at the moments at the end of charge or discharge [s:008][s:019]. The PNGV model adds a capacitor $C_{PN}$ in series to track open-circuit voltage drift, but this extra element introduces a fluctuation in the battery model output and causes a bigger error (0.5772 V maximum) than the simpler Thevenin model [s:019]. The real bottleneck was that no existing single-RC-polarization model could simultaneously resolve both fast electrochemical and slower concentration polarization transients [s:008].

## 3. What Solution Worked
The authors propose the Dual Polarization (DP) model, which extends the Thevenin model by adding a second parallel RC network [s:008]. The DP model contains three parts: (1) an open-circuit voltage $U_{oc}$, (2) an ohmic resistance $R_o$ plus two polarization resistances $R_{pa}$ (electrochemical) and $R_{pc}$ (concentration), and (3) two effective capacitances $C_{pa}$ and $C_{pc}$ that characterize the transient response of each polarization type separately [s:010]. The terminal voltage equation is $U_L = U_{oc} - U_{pa} - U_{pc} - I_L R_o$, with each polarization voltage governed by its own first-order RC dynamics [s:010]. Model parameters are identified via a genetic algorithm that optimizes the two time constants $\tau_{pa}$ and $\tau_{pc}$ simultaneously, using HPPC test data at 0.1 SoC intervals on a $\text{LiMn}_2\text{O}_4$ module tested at 20 °C [s:012][s:015]. At SoC = 0.5, the identified DP parameters are $C_{pa} = 5630$ F, $R_{pa} = 0.00064$ Ω, $C_{pc} = 54277$ F, $R_{pc} = 0.00824$ Ω, $R_o = 0.02402$ Ω, $\tau_{pa} = 3.6$ s, and $\tau_{pc} = 44.7$ s, achieving $r^2 = 0.999$ [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Battery characterization:** HPPC tests are run at 0.1 SoC intervals from 1.0 to 0.1 with C/3 discharge segments and 2-hour rest periods for electrochemical and thermal equilibrium, using a Digatron EVT500-500 test bench at 20 °C [s:011][s:012].
2. **Parameter identification via genetic algorithm:** For the DP model, the genetic algorithm searches over $\chi = [\tau_{pa}, \tau_{pc}]^T$ to minimize the regression error in the discrete-time voltage equation, then fixes those time constants and solves for remaining parameters by linear regression [s:015].
3. **Dynamic stress test (DST) validation:** All five models are simulated against experimental DST data; the DP model achieves the smallest maximum voltage error of 0.2183 V, mean error of 0.0429 V, and variance of 0.0021 V², with a maximum error rate of 0.3790% [s:019].
4. **SoC estimation with REKF:** The DP model's continuous equations are discretized into state-space form with state vector $X = [U_{pa}, U_{pc}, \text{SoC}]^T$, and a Robust Extended Kalman Filter estimates SoC in real time using measured terminal voltage as the observation [s:021].
5. **SoC estimation results:** Over eleven consecutive FUDS cycles, the DP model achieves a maximum SoC error of 0.0309, mean error of 0.0047, variance of 0.00004, and terminal error of −0.005—the best across all five models [s:027].
6. **Initial-value sensitivity check:** With the DP model and REKF, starting from SoC₀ = 0.90 yields a maximum error of 0.0098 after 150 s; starting from SoC₀ = 0.50 yields a maximum error of 0.0352, showing graceful degradation with larger initial error [s:030].

## 5. Concrete Walkthrough / Core Equation
We verify the DP model's discrete-time polarization voltage update. The continuous equation for the electrochemical polarization voltage is $\dot{U}_{pa} = -\frac{1}{R_{pa}C_{pa}} U_{pa} + \frac{1}{C_{pa}} I_L$, which discretizes to $U_{pa}(k) = \exp(-\Delta t / \tau_{pa}) \cdot U_{pa}(k-1) + R_{pa}(1 - \exp(-\Delta t / \tau_{pa})) \cdot I_L(k-1)$, where $\tau_{pa} = R_{pa} C_{pa}$ [s:010][s:021]. We check that this discrete update is algebraically consistent: starting from zero initial polarization voltage and applying a constant current, the steady-state value must converge to $R_{pa} \cdot I_L$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# DP model electrochemical polarization parameters at SoC=0.5 [s:016]
R_pa = 0.00064       # Ohms
C_pa = 5630.0        # Farads
tau_pa = R_pa * C_pa # paper reports tau_pa = 3.6 s [s:016]
dt = 0.1             # 100 ms time step
I_L = 10.0           # 10 A constant discharge current

# Discrete update: U_pa(k) = exp(-dt/tau)*U_pa(k-1) + R_pa*(1-exp(-dt/tau))*I_L
alpha = np.exp(-dt / tau_pa)
U_pa = 0.0
for _ in range(5000):  # iterate to steady state
    U_pa = alpha * U_pa + R_pa * (1.0 - alpha) * I_L

# Steady-state check: U_pa should converge to R_pa * I_L
U_pa_ss = R_pa * I_L
assert abs(U_pa - U_pa_ss) < 1e-6, f"Steady-state mismatch: {U_pa} vs {U_pa_ss}"
# Verify tau_pa matches paper's reported value within rounding
assert abs(tau_pa - 3.6) < 0.05, f"tau_pa={tau_pa} does not match paper's 3.6 s"
```
The steady-state polarization voltage $U_{pa} = R_{pa} \cdot I_L$ is exactly the Ohm's-law drop across the polarization resistance, confirming the discrete update formula is self-consistent [d:toy_check].

## 6. Verification & Where It Breaks
The DP model's superiority is verified across two independent tests: dynamic stress test voltage tracking and FUDS-cycle SoC estimation with REKF [s:018][s:027]. In voltage tracking, the DP model's maximum error of 0.2183 V is lower than the Thevenin model's 0.2967 V and far lower than the Rint model's 1.6229 V [s:019]. In SoC estimation, the DP model's maximum error of 0.0309 and variance of 0.00004 are the smallest among all five models, with a terminal SoC error of only −0.005 [s:027]. However, the model's accuracy degrades with poor initial SoC estimates: starting from SoC₀ = 0.50 instead of 0.90 increases the maximum error from 0.0098 to 0.0352 and the terminal error from 0.0070 to 0.0156 [s:030]. The Rint model, lacking any polarization dynamics, accumulates SoC error over time and is unsuitable for long-duration estimation without timely re-initialization [s:028]. All experiments were conducted at a fixed 20 °C temperature, so temperature-dependent parameter variation remains untested in this work [s:011].
