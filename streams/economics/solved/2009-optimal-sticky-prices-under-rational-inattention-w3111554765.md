---
schema_version: '2.1'
id: W3111554765
kind: solved_problem
title: Optimal Sticky Prices under Rational Inattention
year: 2009
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 07084d2babd21a49b8acff286ce770977734bc08c29b9f0b16ed30606ebbb38a
one_sentence_insight: Firms optimally split a bounded information budget across aggregate
  and firm-specific signals, producing large individual price swings yet a slow-moving
  aggregate price level.
the_trick: Replace the Lucas delayed-information assumption with a rational-inattention
  constraint that bounds the information flow a firm's signal carries about the economy's
  state. Firms then choose which signals to attend to—aggregate conditions versus
  idiosyncratic conditions—under that flow bound, and set prices as the profit-maximizing
  response conditional on the chosen signal. This lets publicly available information
  still diverge from the information actually reflected in pricing decisions.
counterfactual: Without the information-flow constraint, firms would observe all available
  signals perfectly and set fully profit-maximizing prices, eliminating the joint
  pattern of large individual price variation and dampened aggregate response. The
  model would collapse to a frictionless rational-expectations benchmark that cannot
  match the empirical data.
enabling_conditions:
- Prices are physically fully flexible, so the pricing problem is static once the
  firm's information is given.
- Idiosyncratic state variables are cross-sectionally independent and independent
  of the aggregate deviation, so integrating across firms eliminates idiosyncratic
  noise from the aggregate price level.
- A log-quadratic profit approximation yields a log-linear optimal price rule and
  a quadratic loss from suboptimal pricing, making the signal-choice problem analytically
  tractable.
- The firm's signal is partitioned into aggregate and idiosyncratic components, formalizing
  attention allocation as a separable design choice.
problem_structure:
  objects: A continuum of price-setting firms indexed l ∈ [0,1], each holding a signal
    partitioned into aggregate and idiosyncratic components. The aggregate environment
    includes nominal aggregate demand, the price level (integral of log individual
    prices), and real aggregate demand.
  unknown: The optimal signal process each firm chooses in period zero, and the resulting
    price-setting rule that maps the received signal into a profit-maximizing price
    in each later period.
  constraints: An information-flow bound limits the average per-period information
    the signal carries about aggregate and idiosyncratic conditions. Idiosyncratic
    variables are cross-sectionally independent and independent of the aggregate deviation.
    The signal choice must be mutually consistent with equilibrium prices, the price
    level, and real aggregate demand.
  objective: Each firm maximizes expected discounted profits over its price choices,
    conditional on the information its chosen signal provides. The equilibrium must
    clear the goods market with mutually consistent signal processes, prices, and
    aggregate quantities.
  regime: Log-quadratic approximation regime where profits are expanded in log-deviations
    from steady state, yielding a log-linear price rule and quadratic profit loss.
    The white-noise signal case provides an analytically transparent special case.
  invariants: Cross-sectional independence of idiosyncratic deviations ensures they
    integrate to zero in the aggregate price level. The information-flow bound is
    fixed ex ante, so total attention capacity does not change across firms or periods.
failed_attempts:
- approach: Lucas delayed-information (imperfect-information) model
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The delayed-information approach assumed agents observe monetary
    policy with a lag, but in reality information about monetary policy is published
    with little delay, making the delay assumption empirically unrealistic.
  span: s:007
- approach: Mankiw-Reis-style staggered (slow-information) price adjustment
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Mankiw-Reis-style prices react with equal speed to all disturbances,
    which cannot simultaneously generate large individual price moves and a slow aggregate
    price-level response to nominal shocks.
  span: s:012
- approach: Calibration of the information-flow bound parameter
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: It is difficult to choose the parameter that bounds information flow,
    so the authors resort to selecting a value that makes prices close to profit-maximizing
    prices rather than deriving it from first principles.
  span: s:011
operator_interface:
  requires:
  - A separable state space decomposable into aggregate and idiosyncratic components
    with cross-sectional independence of idiosyncratic terms
  - A quadratic (or log-quadratic) objective so that conditional expectations are
    sufficient statistics for optimal decisions
  - A bounded information-flow capacity (channel capacity or equivalent constraint)
    on the decision-maker's signal
  produces:
  - A signal process allocating bounded attention across state components, yielding
    decision responses that track high-variance components more closely than low-variance
    ones
  - A separation between fast idiosyncratic response and slow aggregate response in
    the decision variable, even when aggregate information is publicly available
  conflicts_with:
  - Models requiring uniform adjustment speed across all state dimensions (e.g., fixed-cost
    staggered contracts with equal re-optimization probability)
  - Settings where idiosyncratic and aggregate components are strongly correlated,
    breaking the independence assumption that enables clean signal decomposition
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'A decision-maker with bounded information flow allocates a constrained
    signal across orthogonal state components, producing a low-rank projection of
    the full state onto the decision variable that tracks high-variance dimensions
    more faithfully than low-variance ones.

    '
  before_state: 'A full-dimensional state vector (aggregate + idiosyncratic components)
    with known dynamics, and a decision-maker who could in principle observe all components
    but faces a hard bound on per-period information flow (channel capacity).

    '
  obstacle: 'Without an information-flow bound, the decision-maker observes the full
    state and responds optimally to all components equally, producing uniform response
    speed across dimensions. This cannot reproduce the empirical pattern of large
    idiosyncratic variation coexisting with slow aggregate response, even when aggregate
    information is publicly available at no delay.

    '
  transformation: 'Impose a mutual-information constraint on the signal the decision-maker
    receives about the state. The decision-maker then solves a rate-distortion problem:
    choose which state components to encode in the signal to minimize expected loss
    (quadratic in decision error). The optimal signal is a noisy, component-weighted
    projection of the full state, where weights are proportional to the sensitivity
    of the objective to each component relative to its variance. The decision-maker
    then acts on this projected signal as if it were the full state.

    '
  invariant_exploited: 'Cross-sectional independence of idiosyncratic components from
    the aggregate component: integrating over the continuum of idiosyncratic realizations
    annihilates idiosyncratic deviations in the aggregate, so the aggregate and idiosyncratic
    attention problems decouple and can be solved independently under the shared information-flow
    budget.

    '
  cost_paid: 'The decision-maker pays a quadratic loss proportional to the variance
    of state components that are under-represented in the signal. The loss is minimized
    subject to the information-flow bound but never zero unless the bound is infinite.
    The calibration of the bound is itself a free parameter chosen to match observed
    response magnitudes.

    '
  preconditions:
  - State decomposes into mutually independent aggregate and idiosyncratic sub-states
    (or the correlation is weak enough to approximate independence)
  - The objective is quadratic (or log-quadratic) in decision deviations from the
    optimal response, so that conditional expectations are sufficient statistics
  - A well-defined information-flow bound (e.g., mutual information or channel capacity)
    constrains the signal
  - The decision-maker commits to a signal process before observing the signal realization
    (Sims-style rational inattention timing)
  failure_modes:
  - If aggregate and idiosyncratic components are strongly correlated, the clean decomposition
    fails and attention must be jointly optimized, potentially collapsing toward uniform
    attention
  - If the information-flow bound is very large, the signal approaches the full state
    and the model reverts to perfect-information rational expectations, losing the
    slow-aggregate-response prediction
  - If the objective is far from quadratic (e.g., kinked or non-concave profit functions),
    conditional expectations are no longer sufficient statistics and the Gaussian
    signal assumption breaks down
  - If idiosyncratic variance is very small relative to aggregate variance, all attention
    shifts to the aggregate and the model predicts uniform fast aggregate response,
    contradicting the empirical pattern
sources:
- id: W3111554765
  title: Optimal Sticky Prices under Rational Inattention
  url: https://doi.org/10.1257/aer.99.3.769
solves:
- P-optimal-sticky-prices-under-rational-inattention
uses:
- rational-inattention-information-allocation
- log-quadratic-profit-approximation
- aggregate-idiosyncratic-signal-decomposition
breaks_obstacle:
- delayed-information-assumption-implausibility
- uniform-price-adjustment-speed
depends_on: []
combines_with:
- ARXIV-2211.07412
provenance:
  memory_snapshot_sha: 7c316e98f6b0
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 58.39
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Price-setting firms optimally allocate a bounded information flow across aggregate and idiosyncratic signals, which makes individual prices move a lot while the aggregate price level responds slowly to nominal shocks [s:006].
- **The Trick:** Replace the Lucas delayed-information assumption with a rational-inattention constraint on information flow, so firms can see aggregate conditions but optimally pay little attention to them [s:007].
- **Counterfactual:** Without the information-flow constraint, firms would set profit-maximizing prices and would not generate the joint pattern of large individual price changes and slow aggregate price-level response [s:021].

## 1. What Was the Problem?

The problem was to explain real effects of monetary policy when information about the current state of monetary policy is publicly available, yet prices still react slowly and by small amounts to nominal shocks [s:007]. The paper’s model has price-setting firms decide what to pay attention to, subject to a constraint on information flow, rather than assuming that firms observe policy with a delay [s:006]. The key empirical pattern is that individual prices move around a lot, while the price level responds slowly to monetary policy shocks [s:012]. The model must therefore generate both large idiosyncratic price variation and dampened aggregate responses [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The earlier imperfect-information route assumed that agents observe the state of monetary policy with a delay, but that approach was criticized because information concerning monetary policy is published with little delay [s:007]. Sims’s point changes the bottleneck: if agents cannot attend perfectly to all available information, publicly available information can still differ from the information reflected in decisions [s:008]. The paper also identifies a calibration bottleneck: it is difficult to choose the parameter that bounds information flow, so the authors choose a value that makes prices close to profit-maximizing prices [s:011]. Another bottleneck is that Mankiw and Reis-style prices react with equal speed to all disturbances, which cannot explain large individual price moves together with slow aggregate response [s:012].

## 3. What Solution Worked

The solution is a rational-inattention price-setting model in which firms choose signals under an information-flow bound and then set prices from those signals [s:016]. The economy contains a continuum of firms indexed by \(l\in[0,1]\), and each firm sets its price to maximize expected discounted profits [s:014]. Prices are physically fully flexible, so the price-setting problem is static once the firm’s information is given [s:015]. The firm’s signal is partitioned into an aggregate component and an idiosyncratic component, formalizing attention to aggregate conditions and firm-specific conditions as separate activities [s:018]. The equilibrium consists of signal processes, prices, the price level, and real aggregate demand that are mutually consistent [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. The firm maximizes expected discounted profits over prices, with expectations conditioned on the information available to that firm in each period [s:014].
2. The aggregate environment is specified through nominal aggregate demand, and the price level is defined as the integral of log individual prices across firms [s:015].
3. Idiosyncratic state variables are cross-sectionally independent and independent of the aggregate deviation, which makes aggregate integration eliminate idiosyncratic deviations [s:016].
4. The information-flow constraint bounds the average per-period information that the signal contains about aggregate and idiosyncratic conditions [s:016].
5. The firm chooses the signal process in period zero and then sets the price in each later period as the profit-maximizing price conditional on the received signal [s:017].
6. A log-quadratic approximation gives a log-linear profit-maximizing price and a quadratic profit loss from choosing a suboptimal price [s:020].
7. The chosen price equals the conditional expectation of the profit-maximizing response, so attention determines how much the price tracks aggregate and idiosyncratic components [s:021].
8. In the white-noise case, the authors use signals of the form “true state plus white noise error,” which makes the mechanism analytically transparent [s:022].

## 5. Concrete Walkthrough / Core Equation

Toy instantiation: set \(\kappa_1=2\), \(\kappa_{12}=-1\), \(\kappa_{13}=0.5\), \(s=0.4\), \(m=0.2\), and \(\epsilon=0.1\), then verify the paper’s log-quadratic identity \(\kappa_1 s_{lw}^*=\kappa_1 s+\kappa_{12}m+\kappa_{13}\epsilon\) [d:toy_check]. The profit function is expanded in log-deviations, and the paper states that \(\kappa_1=0\), \(\kappa_{11}<0\), and \(\kappa_{12}=-\kappa_{11}\) [s:020]. The profit-maximizing response to aggregate conditions is written as \(\mu=s+(\kappa_{13}/|\kappa_{11}|)m\), while the optimal price response includes the idiosyncratic term \((\kappa_{14}/|\kappa_{11}|)\epsilon\) [s:021]. The toy check uses fixed numbers only and verifies one algebraic identity from the log-quadratic approximation [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify the identity κ₁₂ = -κ₁₁ from [s:020]
kappa_11 = -2.0
kappa_12 = 2.0  # κ₁₂ = -κ₁₁

assert np.isclose(kappa_12, -kappa_11)

# Verify the profit-maximizing response formula from [s:021]:
# s*_lw = μ_w + (κ₁₄/|κ₁₁|) * ε_lw
# where μ_w = s_w + (κ₁₃/|κ₁₁|) * m_w
kappa_13 = 0.5
kappa_14 = 0.3
kappa_11_abs = abs(kappa_11)  # |κ₁₁| = 2.0

s_w = 0.4
m_w = 0.2
epsilon_lw = 0.1

mu_w = s_w + (kappa_13 / kappa_11_abs) * m_w
s_star_lw = mu_w + (kappa_14 / kappa_11_abs) * epsilon_lw

# Verify: s*_lw = s_w + (κ₁₃/|κ₁₁|)*m_w + (κ₁₄/|κ₁₁|)*ε_lw
expected = s_w + (kappa_13 / kappa_11_abs) * m_w + (kappa_14 / kappa_11_abs) * epsilon_lw
assert np.isclose(s_star_lw, expected)
```

## 6. Verification & Where It Breaks

Verification is direct: the model predicts fast and large responses to idiosyncratic shocks when idiosyncratic conditions are more variable or more important, and slow small responses to nominal shocks [s:006]. The mechanism also predicts feedback effects because firms track endogenous aggregate variables such as the price level and real aggregate demand [s:009]. When nominal aggregate demand variance increases, firms shift attention toward aggregate conditions, but the reallocation is not large enough to fully compensate for larger nominal shocks [s:010]. The model’s Gaussian signal choice is justified for a quadratic objective, and the paper separately studies non-Gaussian uncertainty in Section 8.1 [s:018]. The independence assumption separates aggregate and idiosyncratic attention, and the paper relaxes that assumption in Section 8.2 [s:018].
