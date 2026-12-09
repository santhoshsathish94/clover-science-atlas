---
schema_version: '2.1'
id: W1976140283
kind: solved_problem
title: Optimal monetary policy with staggered wage and price contracts
year: 2000
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2940aedd4aef178b3b58199a343ed5356ab464469a526506834a0eb8edd5af1f
one_sentence_insight: When both wages and prices are set under staggered nominal contracts,
  monetary policy faces a three-way variance tradeoff among output, prices, and wages,
  and cannot reach the Pareto optimum.
the_trick: Express the unconditional expectation of average household utility as a
  quadratic function of three variances—output gap, price inflation, and wage inflation—then
  optimize a policy rule over this three-dimensional welfare surface. The key mechanism
  is showing that constant price inflation and constant wage inflation require mutually
  incompatible conditions when both contracts are staggered, which forces a genuine
  tradeoff.
counterfactual: If either wages or prices were completely flexible, strict targeting
  of the flexible-price inflation rate would achieve the Pareto optimum, collapsing
  the three-way tradeoff to a two-way one. Without modeling staggered wage contracts,
  the analysis misses a critical source of nominal rigidity that fundamentally changes
  the policy tradeoff structure.
enabling_conditions:
- Both labor and product markets exhibit monopolistic competition with Calvo-style
  staggered nominal contracts for wages and prices
- Welfare can be approximated as a quadratic loss function in variances of output
  gap, price inflation, and wage inflation for small deviations from steady state
- Contract reset probabilities (θ_w, θ_p) are structural parameters that determine
  the coefficients of the quadratic welfare function
problem_structure:
  objects: Two staggered nominal contract layers (wage-setting by households, price-setting
    by firms) in a dynamic general equilibrium model with monopolistic competition,
    generating three macro variables—output gap, price inflation, and wage inflation—whose
    unconditional variances define the welfare surface.
  unknown: The optimal monetary policy rule (weights on output gap, price inflation,
    and wage inflation) that minimizes the quadratic welfare loss, and the geometry
    of the three-dimensional policy frontier.
  constraints: Constant price inflation requires all firms to be on their labor demand
    schedules; constant wage inflation requires all households to be on their labor
    supply schedules; these two conditions cannot hold simultaneously when both contracts
    are staggered, creating an irreducible three-way tradeoff.
  objective: Minimize the unconditional expectation of average household utility,
    expressed as a quadratic loss in the variances of output gap, price inflation,
    and wage inflation, over the set of feasible policy rules.
  regime: Small deviations from steady state in a calibrated dynamic general equilibrium
    model with Calvo contract durations of approximately four quarters (θ_w = θ_p
    = 0.75), near-log utility, and standard markup parameters.
  invariants: The quadratic scaling of welfare cost with each variance component;
    the identity that welfare cost of an output gap equals the shaded deadweight area
    between labor demand and supply schedules, proportional to (θ/(1−θ)) × gap² /
    elasticity.
failed_attempts:
- approach: Dynamic general equilibrium models with staggered price setting but completely
    flexible wages
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models assumed staggered price setting but completely flexible
    wages, meaning any real-wage distortion could be eliminated instantaneously through
    wage flexibility, which made strict price inflation targeting appear always optimal
    and eliminated any genuine policy tradeoff.
  span: s:003
- approach: Models concluding that constant inflation minimizes output gap variability
    with no tradeoff
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These models omitted staggered wage contracts entirely, leaving open
    whether the apparent absence of a tradeoff was an artifact of assuming fully flexible
    wages, and thus could not capture the real-world institutional feature that wages
    are also set in staggered nominal contracts.
  span: s:004
operator_interface:
  requires:
  - At least two distinct adjustment channels, each governed by an independent stochastic
    contract or delay mechanism
  - A quadratic (or locally quadratic) welfare or loss functional expressible in the
    variances of the channel-specific deviations
  - Steady-state calibration of contract-duration parameters for each channel
  produces:
  - A multi-dimensional variance tradeoff surface with a characterized optimal policy
    locus (tangency of policy frontier to indifference surfaces)
  - Proof that strict targeting of any single channel is suboptimal when all channels
    are simultaneously rigid
  conflicts_with:
  - Systems where one adjustment channel is perfectly flexible (tradeoff collapses
    to lower dimension and single-channel targeting becomes optimal)
  - Large deviations from steady state where quadratic loss approximation breaks down
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Construct a quadratic loss functional over the variances of multiple
    simultaneously rigid adjustment channels, then find the policy locus where the
    feasible frontier is tangent to the indifference surface in variance space, proving
    that strict targeting of any single channel is suboptimal when all channels are
    rigid.

    '
  before_state: 'A system with multiple adjustment channels, each subject to an independent
    stochastic contract or delay mechanism, where prior analysis assumed at least
    one channel was perfectly flexible, yielding a degenerate result that strict targeting
    of the remaining rigid channel achieves the Pareto optimum.

    '
  obstacle: 'When only one channel is modeled as rigid, the perfectly flexible channel
    instantaneously absorbs all real distortions, collapsing the tradeoff to a single
    dimension and making strict targeting of the rigid channel appear optimal; this
    degeneracy is an artifact of the single-rigidity assumption, not a structural
    truth.

    '
  transformation: '(1) Model each channel with its own stochastic contract-duration
    parameter governing the probability of reset. (2) Derive coupled behavioral equations
    linking each channel''s inflation to expected future inflation and the gap between
    its agents'' reservation and actual targets. (3) Express unconditional welfare
    as a quadratic form in the variances of all channel-specific deviations and the
    aggregate output gap. (4) Prove a multi-way tradeoff: constancy in one channel
    requires all agents in that channel to be on their target schedules, which cannot
    hold simultaneously across channels. (5) Locate the optimal policy at the tangency
    of the feasible variance frontier to the welfare indifference surface in multi-dimensional
    variance space.

    '
  invariant_exploited: 'The quadratic structure of the welfare loss around steady
    state, combined with the geometric fact that in a multi-dimensional variance space
    the feasible policy frontier (a surface) is generically tangent to an indifference
    locus at a unique interior point, which is strictly suboptimal for any single-channel
    targeting rule.

    '
  cost_paid: 'Quadratic approximation restricts validity to small deviations from
    steady state; calibration requires contract-duration parameters for every channel;
    the multi-dimensional optimization is analytically tractable only for low-dimensional
    (2–3 channel) systems.

    '
  preconditions:
  - At least two adjustment channels each governed by an independent stochastic contract
    or delay mechanism with known reset probability
  - Welfare loss is locally quadratic in channel-specific deviations from steady state
  - Steady-state structural parameters (elasticities, markup rates, contract durations)
    are calibrated or identified
  failure_modes:
  - If any single channel becomes perfectly flexible, the multi-way tradeoff collapses
    and strict targeting of the remaining rigid channel becomes optimal, invalidating
    the multi-dimensional analysis
  - Large deviations from steady state break the quadratic loss approximation, making
    the tangency characterization inexact
  - Adding more than three rigid channels makes the variance-space geometry intractable
    without numerical methods
sources:
- id: W1976140283
  title: Optimal monetary policy with staggered wage and price contracts
  url: https://doi.org/10.1016/s0304-3932(00)00028-3
solves:
- P-optimal-monetary-policy-with-staggered-wage-and-price-co
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- single-nominal-anchoring-degeneracy
depends_on: []
combines_with:
- W2093972087
provenance:
  memory_snapshot_sha: 2f016458cf95
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 44.15
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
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
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When both wages and prices are set under staggered nominal contracts, monetary policy faces a three-way variance tradeoff among the output gap, price inflation, and wage inflation, and cannot replicate the Pareto-optimal equilibrium that would prevail under fully flexible prices [s:002].
- **The Trick:** Express the unconditional expectation of average household utility as a quadratic function of the unconditional variances of the output gap, price inflation, and wage inflation, then optimize a policy rule over this three-dimensional welfare surface [s:002][s:013].
- **Counterfactual:** If either wages or prices were completely flexible, strict price inflation targeting would achieve the Pareto optimum, but with both sticky, strict inflation targeting forces all real-wage adjustment through nominal wages and induces excessive variance in both output and nominal wages [s:004][s:018].

## 1. What Was the Problem?
For decades, economists had studied the monetary policy tradeoff between price inflation variability and output gap variability using a wide variety of theoretical and empirical models [s:003]. Recent dynamic general equilibrium models with optimizing agents, staggered price setting, and completely flexible wages suggested that monetary policy rules keeping the inflation rate constant also minimize output gap variability, implying no tradeoff exists [s:003]. These models concluded that strict price inflation targeting achieves the Pareto-optimal welfare level regardless of parameter values [s:003]. The critical gap was that these models omitted staggered wage contracts, leaving open whether the apparent absence of a tradeoff was an artifact of assuming fully flexible wages [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior dynamic general equilibrium models assumed staggered price setting but completely flexible wages, which meant that any real-wage distortion could be eliminated instantaneously through wage flexibility [s:003]. Under those assumptions, strict price inflation targeting was always optimal because it kept firms on their labor demand schedules, eliminating price dispersion and the associated output gap [s:018]. The bottleneck was that these models could not capture the real-world institutional feature that wages are also set in staggered nominal contracts [s:004][s:018]. Without modeling staggered wage contracts, the analysis missed a critical source of nominal rigidity that fundamentally changes the policy tradeoff structure [s:004].

## 3. What Solution Worked
The authors formulated an optimizing-agent dynamic general equilibrium model in which both labor and product markets exhibit monopolistic competition and staggered nominal contracts, with Calvo-style random contract duration for both wages and prices [s:002][s:006][s:007]. They derived a quadratic welfare function expressing the policy-maker's objective as a function of the variances of the output gap, price inflation, and wage inflation [s:013][s:016]. They proved that with both wages and prices sticky, a three-way variance tradeoff exists and monetary policy cannot achieve the Pareto optimum [s:017]. They then characterized the optimal policy rule and showed that rules placing substantial weight on both the output gap and price inflation are nearly optimal, while strict price inflation targeting is clearly suboptimal [s:002][s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model setup with dual staggered contracts:** Firms set prices in Calvo-style staggered contracts with a random reset probability, and households set wages in staggered contracts with an analogous reset probability, both indexed to steady-state inflation [s:006][s:007].
2. **Derive behavioral equations:** The price-setting equation shows that current price inflation depends positively on expected future inflation and on the gap between the real wage and the marginal product of labor [s:012]. The wage-setting equation analogously links wage inflation to expected inflation and the labor market gap [s:012].
3. **Construct the welfare function:** The policy-maker maximizes the unconditional expectation of average household utility, which reduces to a quadratic loss function in the variances of the output gap, price inflation, and wage inflation, with coefficients determined by contract durations and structural parameters [s:013][s:016].
4. **Prove the three-way tradeoff (Proposition 1):** Price inflation remains constant only if all firms are continuously on their labor demand schedules, and wage inflation remains constant only if all households are on their labor supply schedules; these conditions cannot hold simultaneously when both contracts are staggered [s:017].
5. **Identify special cases (Proposition 2):** When wages are completely flexible, strict price inflation targeting is optimal; when prices are completely flexible, strict wage inflation targeting is optimal; in either case the Pareto optimum is attainable [s:018].
6. **Characterize optimal policy:** The optimal rule is found at the point where the policy frontier is tangent to one of the indifference loci in three-dimensional variance space, and rules weighting both the output gap and price inflation substantially perform nearly as well as the optimal rule [s:021][s:002].

## 5. Concrete Walkthrough / Core Equation
The core welfare function (equation 63) expresses the expected welfare deviation from the Pareto optimum as a quadratic form in the variances of the output gap, price inflation, and wage inflation, with adjustment coefficients S_p and S_w that depend on contract durations [s:016]. The welfare cost of a given output gap equals the shaded area between the labor demand and labor supply schedules, which scales with the contract duration parameter divided by one minus that parameter, multiplied by the squared output gap [s:014]. We verify the quadratic scaling identity: doubling the output gap quadruples the welfare cost, confirming the squared-gap structure of the loss function [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify quadratic scaling of welfare cost with output gap
# Welfare cost of output gap is proportional to (output_gap)^2 per eq. (58)/(63)
# Coefficient = theta / (1 - theta) / (2 * elasticity)
theta = 0.75   # contract duration parameter (calibrated in paper)
elasticity = 3.0  # labor supply elasticity parameter

def welfare_cost(gap, t, e):
    return (t / (1 - t)) * (gap**2) / (2 * e)

gap1 = 0.02
gap2 = 0.04  # double the gap

cost1 = welfare_cost(gap1, theta, elasticity)
cost2 = welfare_cost(gap2, theta, elasticity)

# Cost must be positive
assert cost1 > 0, "Welfare cost must be positive"

# Quadratic scaling: doubling gap quadruples cost
assert np.isclose(cost2 / cost1, 4.0), "Quadratic scaling: double gap -> 4x cost"

# Tripling gap -> 9x cost
gap3 = 0.06
cost3 = welfare_cost(gap3, theta, elasticity)
assert np.isclose(cost3 / cost1, 9.0), "Quadratic scaling: triple gap -> 9x cost"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model's predictions are verified through geometric representation of the policy frontier in three-dimensional variance space, where each indifference locus forms a plane and the optimal policy is found at the tangency point [s:021]. The calibration uses a discount factor, utility parameters implying near-logarithmic utility in consumption and leisure, a Cobb-Douglas capital share, wage and price markup rates, and contract duration parameters implying an average contract duration of four quarters [s:020]. The model breaks down when either wages or prices are completely flexible, because in that special case the three-way tradeoff collapses to a two-way tradeoff and strict targeting of the flexible-price inflation rate becomes optimal [s:018][s:022]. The welfare function also assumes that welfare losses are proportional to squared deviations, which holds only for small deviations from steady state [s:016].
