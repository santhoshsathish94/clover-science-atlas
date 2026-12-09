---
schema_version: '2.1'
id: ARXIV-1411.5564
kind: solved_problem
title: Climate Stability of Habitable Earth-like Planets
year: 2014
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: a7b412bf2bb8976910b876447ea25f4e1682d0fc2896563bc357719cb20bc2cc
one_sentence_insight: When rock weathering on a lifeless planet depends on atmospheric
  pCO2, the carbon-silicate thermostat breaks down at low insolation, forcing large-amplitude
  glacial cycles.
the_trick: Couple a zero-dimensional energy-balance radiative equation to a time-evolving
  pCO2 weathering-equilibrium equation, then search for simultaneous steady states
  where both are satisfied. When weathering depends on pCO2 (exponent β > 0), the
  cooling curves bend because low-temperature weathering inefficiency demands compensatingly
  high pCO2, and these bent curves can cease to intersect the heating curves entirely,
  eliminating all steady-state solutions.
counterfactual: If weathering were independent of pCO2 (β = 0), a unique stable climate-plus-weathering
  solution would exist at almost arbitrarily low insolation levels, and no cycling
  would occur. The thermostat never fails because pCO2 is only indirectly constrained
  by temperature.
enabling_conditions:
- Weathering rate must have a positive power-law dependence on atmospheric pCO2 (β
  > 0), as expected on lifeless planets lacking vascular plants
- Volcanic outgassing rate V must be finite and fixed, providing a steady CO2 source
  that weathering must balance
- Radiative equilibrium must be computed via radiative-convective models that capture
  albedo and OLR dependence on both temperature and pCO2
- The coupled system must be solved for simultaneous steady states (radiative and
  weathering equilibrium together), not independently
problem_structure:
  objects: A zero-dimensional energy-balance climate model (absorbed insolation vs.
    outgoing longwave radiation), a time-evolving atmospheric pCO2 reservoir, and
    a weathering rate law parameterized by a pCO2 power-law exponent β and temperature-dependent
    activation and runoff factors.
  unknown: Whether simultaneous steady-state solutions exist for surface temperature
    and pCO2 at a given stellar insolation, and if not, what dynamical behavior (cycling)
    replaces them.
  constraints: 'Radiative equilibrium requires absorbed shortwave to equal outgoing
    longwave. Weathering equilibrium requires volcanic outgassing V to equal weathering
    loss W(T_surf, pCO2). Both must hold simultaneously. The weathering law has a
    hard floor: W cannot exceed what temperature and pCO2 jointly permit.'
  objective: Identify the critical insolation thresholds beyond which no steady-state
    climate exists and the system is forced into large-amplitude glacial-interglacial
    cycling, and characterize the cycling period and warm-state fraction.
  regime: Earth-like terrestrial planets orbiting sun-like stars at distances from
    ~1.0 AU to beyond ~1.3 AU (outer habitable zone), with Earth-like volcanic outgassing
    rates and no land vascular plants.
  invariants: Volcanic outgassing rate V is constant over geological time. Total planetary
    energy budget closes (insolation in equals OLR out at equilibrium). The weathering
    law functional form (power-law in pCO2 with temperature modulation) is fixed by
    geology, not free to adjust.
failed_attempts:
- approach: Fixed-pCO2 steady-state climate models
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior models treated pCO2 as fixed at a present-day Earth value,
    which ignores the geological carbon cycle entirely and cannot reveal whether the
    thermostat self-regulates or fails at different insolation levels.
  span: s:008
- approach: Temperature-only weathering equilibrium (β = 0)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: With weathering depending only on temperature and not on pCO2, weathering
    equilibrium enforces a unique surface temperature set by balancing volcanic outgassing,
    and pCO2 is only indirectly constrained, missing the critical physics that pCO2-dependent
    weathering efficiency can fundamentally alter whether steady-state solutions exist
    at all.
  span: s:009
operator_interface:
  requires:
  - A slow-varying control variable (e.g., atmospheric composition) coupled to a fast-varying
    state variable (e.g., temperature) through a nonlinear feedback law
  - A power-law or monotone dependence parameter of the slow variable's removal rate
    on its own concentration (exponent beta > 0)
  - An external forcing parameter (e.g., insolation) that can be swept to locate bifurcation
    thresholds
  produces:
  - A critical threshold in the external forcing parameter beyond which no steady-state
    intersection exists
  - A characterization of the resulting limit-cycle (phase sequence, relative dwell
    times, amplitude)
  - A scaling law for how the required compensating magnitude of the slow variable
    grows as the feedback exponent decreases
  conflicts_with:
  - When the feedback exponent beta equals zero (removal rate independent of concentration),
    the cooling curves remain straight and a unique stable intersection persists at
    arbitrarily low forcing—no cycling emerges
  - When the external forcing is itself strongly time-varying on the same timescale
    as the slow variable, the quasi-static curve-intersection analysis breaks down
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'Couple a fast state variable to a slow control variable through
    a nonlinear feedback law whose gain depends on a power-law exponent; when the
    exponent is positive, the feedback gain collapses at low forcing, causing the
    homeostatic fixed point to vanish and the system to enter a relaxation oscillation.

    '
  before_state: 'A two-timescale dynamical system in which a fast variable (temperature-like)
    and a slow variable (composition-like) are coupled, with the slow variable''s
    removal rate depending on both the fast variable and a power of the slow variable
    itself (exponent beta).

    '
  obstacle: 'When beta > 0, the removal-rate curve bends in the (fast-variable, slow-variable)
    plane, and at sufficiently low external forcing the bent cooling curve no longer
    intersects the heating curve, eliminating all steady-state solutions and destroying
    the assumed homeostatic regulation.

    '
  transformation: 'Simultaneously solve the fast-variable equilibrium condition and
    the slow-variable rate-balance condition as coupled algebraic equations; sweep
    the external forcing to locate the critical value at which the two curves cease
    to intersect; integrate the full time-dependent system to confirm the emergence
    of a four-phase limit cycle (rapid collapse, slow buildup, rapid recovery, slow
    decay).

    '
  invariant_exploited: 'The timescale separation between the fast variable (relaxation
    time ~years) and the slow variable (evolution time ~10^7 years) guarantees that
    the fast variable adiabatically follows the slow variable''s quasi-static equilibrium,
    reducing the dynamics to a one-dimensional slow manifold with a well-defined phase
    portrait.

    '
  cost_paid: 'Requires radiative-transfer or equivalent forward-model computations
    to map the fast variable to the external forcing; the power-law exponent beta
    must be empirically or theoretically constrained; the analysis assumes Earth-like
    outgassing magnitude and does not self-consistently evolve the forcing.

    '
  preconditions:
  - Two-timescale separation (fast variable adjusts quasi-statically relative to slow
    variable)
  - Slow-variable removal rate has a positive power-law dependence on its own concentration
    (beta > 0)
  - External forcing can be treated as a slowly varying or fixed parameter during
    fast-variable relaxation
  failure_modes:
  - If beta = 0 (removal rate independent of concentration), the cooling curve remains
    linear and a unique stable fixed point exists at all forcing levels—no cycling
  - If the external forcing varies on the same timescale as the slow variable, the
    quasi-static intersection analysis is invalid
  - If the fast-variable model includes a strong nonlinear albedo-composition coupling
    at high concentrations, the heating curve geometry changes and the critical threshold
    shifts unpredictably
sources:
- id: ARXIV-1411.5564
  title: Climate Stability of Habitable Earth-like Planets
  url: https://arxiv.org/abs/1411.5564
solves:
- P-climate-stability-of-habitable-earth-like-planets
uses:
- coupled-radiative-weathering-equilibrium
- steady-state-curve-intersection-analysis
- time-dependent-dynamical-integration
breaks_obstacle:
- thermostat-failure-at-low-insolation
- fixed-parameter-steady-state-blindness
depends_on: []
combines_with:
- ARXIV-2106.05032
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 62.08
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-10
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When rock weathering on a lifeless planet depends on atmospheric $pCO_2$ (exponent $\beta > 0$), the carbon-silicate cycle thermostat breaks down at low insolation, forcing Earth-like planets into large-amplitude glacial–interglacial cycles instead of a stable warm climate [s:002][s:016].
- **The Trick:** Couple a zero-dimensional energy-balance radiative equation to a time-evolving $pCO_2$ weathering-equilibrium equation, then search for simultaneous steady states where both are satisfied; when weathering depends on $pCO_2$, the cooling curves bend and can cease to intersect the heating curves entirely [s:005][s:006][s:011].
- **Counterfactual:** If weathering were independent of $pCO_2$ ($\beta = 0$), a unique stable climate+weathering solution would exist at almost arbitrarily low insolation levels, and no cycling would occur [s:009][s:011].

## 1. What Was the Problem?
The carbon-silicate cycle was widely assumed to act as a reliable thermostat guaranteeing surface liquid water on all habitable-zone terrestrial planets [s:003]. This assumption rested on the idea that a frozen planet would accumulate $CO_2$ from volcanic outgassing until greenhouse warming triggered deglaciation, restoring weathering and closing the loop [s:003]. However, experimental data, theoretical arguments, and paleoclimate modeling all indicate that on planets lacking land vascular plants, the weathering rate increases with atmospheric $pCO_2$ [s:004]. This positive dependence limits how high $pCO_2$ can build up, potentially crippling the thermostat on weakly-insolated planets in the outer habitable zone [s:004]. The core problem was to quantify whether a stable warm climate could still exist under these conditions, and if not, what climate behavior would replace it [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior models treated $pCO_2$ as either fixed at a present-day Earth value or allowed to vary only through temperature-dependent weathering ($\beta = 0$) [s:008][s:009]. With fixed $pCO_2$, three steady-state solutions exist at 1 AU—warm, frozen, and an unstable intermediate—but this ignores the geological carbon cycle entirely [s:008]. With temperature-only weathering ($\beta = 0$), weathering equilibrium enforces a unique surface temperature set by balancing volcanic outgassing, and $pCO_2$ is only indirectly constrained [s:009]. Neither approach captures the critical physics: on lifeless planets, weathering efficiency depends on both $pCO_2$ and $T_{\rm surf}$, and this dual dependence can fundamentally alter whether steady-state solutions exist at all [s:004][s:010]. The bottleneck was the failure to couple radiative equilibrium and weathering equilibrium simultaneously with a $pCO_2$-dependent weathering law, which is precisely what enables the thermostat to fail [s:006][s:011].

## 3. What Solution Worked
The authors built a coupled system: a zero-dimensional energy-balance model (Equation 1) equating absorbed insolation to outgoing longwave radiation, and a time-evolution equation for $pCO_2$ (Equation 2) balancing volcanic outgassing $V$ against weathering $W(T_{\rm surf}, pCO_2)$ (Equation 3) [s:005][s:006]. The weathering law includes a $pCO_2$ power-law exponent $\beta$ and temperature-dependent activation and runoff factors [s:006]. Steady-state solutions require simultaneous intersection of heating and cooling curves [s:007]. When $\beta > 0$, the cooling curves bend because reduced weathering efficiency at low temperatures must be compensated by higher $pCO_2$ [s:010]. At sufficiently low insolation (beyond ~1.077 AU for $\beta = 0.5$, beyond ~1.25 AU for $\beta = 0.25$), no steady-state climate+weathering solution exists, and the planet is forced into a four-point cycling loop: rapid glaciation, slow $pCO_2$ buildup, rapid deglaciation, and gradual $pCO_2$ drawdown [s:011][s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define radiative equilibrium:** Absorbed insolation $S/4 \cdot [1 - \alpha(T_{\rm surf}, pCO_2)]$ must equal outgoing longwave radiation $OLR(T_{\rm surf}, pCO_2)$, with both $\alpha$ and $OLR$ derived from radiative-convective climate models [s:005].
2. **Evolve $pCO_2$ dynamically:** Rather than fixing $pCO_2$, evolve it via $d(pCO_2)/dt = V - W(T_{\rm surf}, pCO_2)$, where $V = 7$ bars/Gyr for Earth and $W$ follows a $pCO_2$- and temperature-dependent weathering law with exponent $\beta$ [s:006].
3. **Identify steady states:** Intersect heating (insolation) curves with cooling ($OLR$) curves constrained by weathering equilibrium ($d(pCO_2)/dt = 0$) [s:007].
4. **Discover curve bending:** With $\beta > 0$, cooling curves bend because low-temperature weathering inefficiency demands compensatingly high $pCO_2$, shifting the cooling curve geometry [s:010].
5. **Find critical insolation thresholds:** For $\beta = 0.5$, stable solutions vanish beyond 1.077 AU; for $\beta = 0.25$, beyond 1.25 AU [s:011].
6. **Characterize the cycling:** Beyond the threshold, the system cycles through four phases—marginal glaciation (A→B), $pCO_2$ buildup (B→C), deglaciation (C→D), and $pCO_2$ decay (D→A)—with most cycle time spent frozen [s:012][s:015].
7. **Confirm with time-dependent integration:** Explicit integrations of Equations (1)–(3) confirm that planets at sufficient insolation settle to steady state, while those at lower insolation undergo large-amplitude cycles [s:014].

## 5. Concrete Walkthrough / Core Equation
Consider a toy model where the weathering rate is $W = W_\oplus \cdot (pCO_2 / p_\oplus)^\beta$ (temperature factors set to unity for simplicity) [d:toy_check]. Volcanic outgassing $V = V_\oplus$. At steady state, $V = W$, so $pCO_2^{\rm eq} = p_\oplus \cdot (V / W_\oplus)^{1/\beta}$. If $V = W_\oplus$, then $pCO_2^{\rm eq} = p_\oplus$ regardless of $\beta$. But if weathering is less efficient at low temperature (reducing effective $W$ by a factor $f < 1$), then $pCO_2^{\rm eq} = p_\oplus \cdot (1/f)^{1/\beta}$. For $\beta = 0.5$ and $f = 0.5$, we need $pCO_2^{\rm eq} = p_\oplus \cdot 4$, a fourfold buildup. For $\beta = 0.25$, we need $pCO_2^{\rm eq} = p_\oplus \cdot 16$. This demonstrates why lower $\beta$ demands exponentially larger $pCO_2$ to compensate for weathering inefficiency, bending the cooling curves and eventually eliminating steady-state intersections at low insolation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

p_earth = 330e-6  # bars, pre-industrial pCO2
V = 1.0           # normalized volcanic outgassing rate (V = W_earth)
W_earth = 1.0     # normalized weathering rate at Earth conditions

# Weathering efficiency factor at low temperature (reduced by factor f)
f = 0.5

# Steady-state pCO2 for different beta values: W = W_earth * (pCO2/p_earth)^beta * f = V
# => pCO2_eq = p_earth * (V / (W_earth * f))^(1/beta)
for beta in [0.25, 0.5, 1.0]:
    pCO2_eq = p_earth * (V / (W_earth * f))**(1.0 / beta)
    ratio = pCO2_eq / p_earth
    print(f"beta={beta}: pCO2_eq/p_earth = {ratio:.1f}")

# Verify: lower beta requires larger pCO2 buildup
assert (p_earth * (V / (W_earth * f))**(1.0/0.25)) > (p_earth * (V / (W_earth * f))**(1.0/0.5))
assert (p_earth * (V / (W_earth * f))**(1.0/0.5)) > (p_earth * (V / (W_earth * f))**(1.0/1.0))
# Verify: at beta=1, f=0.5, ratio = 2
assert np.isclose(p_earth * (V / (W_earth * f))**(1.0/1.0) / p_earth, 2.0)
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model's predictions are qualitatively robust: any weathering law with positive dependence on both $pCO_2$ and $T_{\rm surf}$ produces cycling at low insolation [s:016]. Time-dependent integrations confirm the equilibrium analysis—planets at sufficient insolation relax to steady state, while those beyond the critical distance cycle indefinitely [s:014]. The cycling periods and warm-state fractions vary with insolation: model 1 spends 4.6% of a 70 Myr cycle warm, while model 6 spends 17% of a 517 Myr cycle warm [s:015]. The framework breaks down when land vascular plants become widespread, effectively decoupling weathering from atmospheric $pCO_2$ ($\beta \to 0$), which restores stable climates even at low insolation [s:018]. It also assumes Earth-like volcanic outgassing rates; higher $V$ (e.g., $3V_\oplus$) shifts the stable climate warmer and extends the insolation range for steady states [s:010]. The albedo–$pCO_2$ dependence is quantitatively negligible for $pCO_2 \ll 0.2$ bar but could matter at the massive $pCO_2$ levels ($> 0.3$ bar) found beyond 1.3 AU [s:007][s:013].
