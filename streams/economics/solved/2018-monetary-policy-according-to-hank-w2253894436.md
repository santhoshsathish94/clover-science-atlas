---
schema_version: '2.1'
id: W2253894436
kind: solved_problem
title: Monetary Policy According to HANK
year: 2018
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5420ede1ab11fb5096228d7a8dad14525c2ed2a1ea0847508ac9184951467562
one_sentence_insight: In a Heterogeneous Agent New Keynesian model, indirect general
  equilibrium effects via labor income dwarf direct intertemporal substitution in
  driving monetary policy transmission.
the_trick: Build a model with two assets of different liquidity—a liquid account and
  an illiquid account with transaction costs—alongside an idiosyncratic earnings process
  generating leptokurtic income changes. This structure produces empirically realistic
  wealth distributions and high marginal propensities to consume among "wealthy hand-to-mouth"
  households, making the indirect income channel dominate the direct interest rate
  channel.
counterfactual: Without heterogeneous agents and the liquidity structure, monetary
  policy transmission collapses almost entirely into the direct intertemporal substitution
  channel, as in RANK models where 95.5 percent of the consumption response comes
  from that channel.
enabling_conditions:
- Two assets with different degrees of liquidity (liquid account and illiquid account
  with transaction costs)
- Idiosyncratic earnings process generating leptokurtic distribution of annual earnings
  changes consistent with Guvenen et al. (2015)
- Transaction cost function with linear component creating inaction region and convex
  component ensuring finite deposit rates
- Calibration jointly matching earnings, liquid wealth, and illiquid wealth distributions
- Standard New Keynesian supply side with Rotemberg price stickiness and Taylor rule
  monetary authority
problem_structure:
  objects: A continuum of heterogeneous households indexed by liquid asset holdings
    b, illiquid asset holdings a, and idiosyncratic labor productivity z, operating
    within a New Keynesian general equilibrium framework with sticky prices and a
    Taylor rule monetary authority.
  unknown: The relative magnitude and decomposition of direct (intertemporal substitution)
    versus indirect (general equilibrium labor income) channels of monetary policy
    transmission to aggregate consumption.
  constraints: Households face a borrowing limit on liquid assets and pay transaction
    costs for depositing into or withdrawing from the illiquid account. The transaction
    cost function has a linear component generating an inaction region and a convex
    component ensuring finite deposit rates. The model must simultaneously match household
    wealth distributions, marginal propensities to consume, and observed monetary
    policy transmission strength.
  objective: Quantitatively decompose the consumption response to an interest rate
    change into direct and indirect general equilibrium components and determine which
    channel dominates under heterogeneous versus representative agent assumptions.
  regime: Steady-state perturbation regime around a deterministic transition following
    a one-time monetary policy shock, with mean-reverting interest rate path r_t =
    rho + exp(-eta*t)*(r_0 - rho).
  invariants: The additive decomposition of the consumption response into direct and
    indirect components is exact within the perturbation framework. The shares of
    direct and indirect effects sum to one. In RANK models, the relative importance
    depends only on the discount rate rho and mean-reversion rate eta.
failed_attempts:
- approach: Representative Agent New Keynesian (RANK) models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: RANK models treated all households as identical, so the consumption
    response to an interest rate cut was driven almost entirely by intertemporal substitution,
    with 95.5 percent of the response coming from the direct channel in Smets-Wouters
    (2007). With a single representative household, there was no distribution of marginal
    propensities to consume, and the indirect general equilibrium channel through
    labor demand was quantitatively unimportant.
  span: s:003
- approach: Spender-saver models of Campbell and Mankiw (1989, 1991)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These models partially addressed heterogeneity by splitting households
    into spenders who consume all income and savers who substitute intertemporally,
    but they still featured highly responsive savers and did not capture the realistic
    distribution of wealth and liquidity constraints observed in micro data.
  span: s:009
operator_interface:
  requires:
  - A population of heterogeneous agents indexed by at least two state variables (e.g.,
    liquid and illiquid holdings) with a non-degenerate joint distribution
  - An additive decomposition of the aggregate response into a direct channel (dependent
    on a single scalar policy parameter) and an indirect channel (dependent on a general-equilibrium
    feedback variable)
  - A transaction-cost or friction structure that generates an inaction region, producing
    a sub-population with high marginal propensity to consume out of the feedback
    variable
  produces:
  - A quantitative decomposition showing the indirect (feedback-driven) channel dominates
    the direct (parameter-driven) channel in aggregate response, inverting the RANK
    baseline
  - A calibrated joint distribution of agent states consistent with observed empirical
    moments (wealth distribution, income dynamics)
  conflicts_with:
  - Supply-side structure that weakens the mapping from aggregate demand to agent-level
    income (severs the indirect channel)
  - Agent populations with homogeneous marginal propensities to consume (collapses
    back to representative-agent dominance of the direct channel)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a single-agent decision framework with a heterogeneous-agent
    framework featuring multiple state variables and a friction-induced inaction region,
    then decompose the aggregate response into a direct parameter-driven channel and
    an indirect feedback-driven channel, demonstrating that the indirect channel dominates
    when a sub-population has high marginal propensity to consume out of the feedback
    variable but low sensitivity to the direct parameter.

    '
  before_state: 'A single-agent (representative) decision framework where all agents
    are identical, the aggregate response to a policy perturbation is driven almost
    entirely by one direct intertemporal-substitution channel, and no distribution
    of behavioral responses exists across agents.

    '
  obstacle: 'The representative-agent aggregation collapses all heterogeneity into
    a single behavioral parameter, making the indirect general-equilibrium feedback
    channel quantitatively negligible regardless of empirical evidence of vast heterogeneity
    in agent states and responses.

    '
  transformation: '(1) Introduce a continuum of agents indexed by multiple state variables
    (liquid holdings, illiquid holdings, idiosyncratic productivity). (2) Impose a
    transaction-cost structure with a linear component generating an inaction region
    and a convex component ensuring finite deposit rates, so that many agents hold
    near-zero liquid wealth and behave as high-MPC consumers. (3) Decompose the aggregate
    consumption response additively into a direct intertemporal-substitution term
    and an indirect labor-income-feedback term. (4) Show that the high-MPC sub-population
    amplifies the indirect channel while the direct channel remains small due to the
    kink in individual budget constraints.

    '
  invariant_exploited: 'Additive separability of the consumption response into direct
    and indirect components (exact within the perturbation framework around steady
    state), combined with the structural fact that agents in the inaction region have
    near-zero sensitivity to the direct policy parameter but high sensitivity to income
    changes.

    '
  cost_paid: 'Computational complexity of solving a high-dimensional heterogeneous-agent
    model (continuum of agents with multi-dimensional state space) instead of a single
    representative agent; calibration burden of matching joint distributions of multiple
    state variables; sensitivity of quantitative decomposition to transaction-cost
    parameters and income-process specification.

    '
  preconditions:
  - Agent population must exhibit sufficient heterogeneity in at least two state variables
    to generate a non-degenerate joint distribution
  - A friction or transaction-cost structure must exist that creates an inaction region,
    producing a sub-population with high marginal propensity to consume out of income
  - The general-equilibrium feedback variable (e.g., aggregate labor demand) must
    be meaningfully responsive to the policy perturbation
  - The additive decomposition of direct and indirect effects must be valid within
    the model's perturbation framework
  failure_modes:
  - If the supply-side structure weakens the mapping from aggregate demand to agent-level
    income, the indirect channel is severed and the decomposition reverts to direct-channel
    dominance
  - If the transaction-cost parameters are calibrated such that no meaningful inaction
    region exists, all agents become interest-rate-sensitive and the model collapses
    toward representative-agent behavior
  - If aggregate uncertainty is introduced (precautionary savings motive), the deterministic
    transition assumption breaks and the clean additive decomposition may no longer
    hold
  - If the income process lacks leptokurtic features, the wealth distribution fails
    to match empirical moments and the high-MPC sub-population is too small to amplify
    the indirect channel
sources:
- id: W2253894436
  title: Monetary Policy According to HANK
  url: https://doi.org/10.1257/aer.20160042
solves:
- P-monetary-policy-according-to-hank
uses:
- additive-channel-decomposition
- heterogeneous-agent-distribution
breaks_obstacle:
- representative-agent-aggregation-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-03
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 64.62
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In a Heterogeneous Agent New Keynesian model, the indirect general equilibrium effects of an interest rate cut—operating through increased labor demand and hence household income—far outweigh direct intertemporal substitution effects, a finding in stark contrast to Representative Agent New Keynesian models where intertemporal substitution drives virtually all transmission [s:003].
- **The Trick:** Build a model with two assets of different liquidity (liquid and illiquid) and an idiosyncratic income process generating leptokurtic earnings changes, which together produce empirically realistic wealth distributions and high marginal propensities to consume among "wealthy hand-to-mouth" households [s:003][s:017].
- **Counterfactual:** Without heterogeneous agents and the liquidity structure, monetary policy transmission collapses almost entirely into the direct intertemporal substitution channel, as it does in RANK models where 95.5 percent of the consumption response comes from that channel in the Smets-Wouters benchmark [s:016].

## 1. What Was the Problem?

The prerequisite for successful monetary policy is understanding the transmission mechanism—the ensemble of forces linking interest rate changes to aggregate economic performance, especially household consumption, the largest component of GDP [s:005]. Changes in interest rates affect consumption through two channels: direct effects (intertemporal substitution, where lower rates induce households to save less or borrow more) and indirect effects (general equilibrium expansion in labor demand, raising labor income) [s:005]. The critical question is the relative magnitude of these two channels. In standard Representative Agent New Keynesian models, the answer was clear: virtually all transmission runs through direct intertemporal substitution, with indirect effects being negligible [s:003][s:016]. But this finding sat uneasily with micro evidence showing vast wealth inequality, a sizable fraction of households holding close to zero liquid wealth, and leptokurtic income dynamics [s:006][s:007]. The problem was that no existing macro model could simultaneously match household wealth distributions, marginal propensities to consume, and the observed strength of monetary policy transmission [s:003][s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Representative Agent New Keynesian models treated all households as identical, so the consumption response to an interest rate cut was driven almost entirely by intertemporal substitution [s:003][s:016]. In the Smets-Wouters (2007) medium-scale DSGE model, 95.5 percent of the overall consumption response to an expansionary monetary policy shock came from direct intertemporal substitution [s:016]. This result followed from the model structure: with a single representative household, there was no distribution of marginal propensities to consume, and the indirect general equilibrium channel through labor demand was quantitatively unimportant [s:006]. The spender-saver models of Campbell and Mankiw (1989, 1991) partially addressed heterogeneity by splitting households into spenders (who consume all income) and savers (who substitute intertemporally), but these models still featured highly responsive savers and did not capture the realistic distribution of wealth and liquidity constraints [s:009]. The real bottleneck was the absence of a tractable heterogeneous agent framework with multiple liquid assets and realistic idiosyncratic income risk that could generate both empirical realism in household behavior and a quantitatively different decomposition of monetary policy transmission [s:017].

## 3. What Solution Worked

Kaplan, Moll, and Violante constructed a Heterogeneous Agent New Keynesian (HANK) model with two key innovations: (1) multiple assets with different degrees of liquidity—a liquid account and an illiquid account with transaction costs—and (2) an idiosyncratic earnings process generating a leptokurtic distribution of annual earnings changes, consistent with evidence in Guvenen et al. (2015) [s:003][s:007]. The model is populated by a continuum of households indexed by liquid asset holdings $b$, illiquid asset holdings $a$, and idiosyncratic labor productivity $z$ [s:017]. Households face a borrowing limit on liquid assets and pay transaction costs for depositing into or withdrawing from the illiquid account, with a cost function $\chi(d,a) = \chi_0|d| + \chi_1\left|\frac{d}{\max\{a,\underline{a}\}}\right|\chi_2\max\{a,\underline{a}\}$ where $\chi_2 > 1$ [s:019]. The linear component of transaction costs generates an inaction region, while the convex component ensures finite deposit rates [s:019]. The supply side borrows standard New Keynesian assumptions: price stickiness via Rotemberg adjustment costs and a Taylor rule monetary authority [s:017][s:020]. The model is calibrated to match the joint distribution of earnings, liquid wealth, and illiquid wealth [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Decompose the consumption response into direct and indirect effects.** Starting from the Euler equation in a representative agent model, the initial consumption response to an interest rate change decomposes additively into a direct intertemporal substitution term and an indirect term operating through changes in labor income $Y_t$ [s:013]. For the mean-reverting rate path $r_t = \rho + e^{-\eta t}(r_0 - \rho)$, the decomposition yields $-\frac{d\log C_0}{dr_0} = \frac{1}{\gamma\eta}\left[\frac{\eta}{\rho+\eta} + \frac{\rho}{\rho+\eta}\right]$, where the first term is direct and the second is indirect [s:013].

2. **Show that RANK models are dominated by direct effects.** In the representative agent model, the relative importance of direct versus indirect effects depends only on the discount rate $\rho$ and the mean-reversion rate $\eta$ [s:013]. With plausible parameter values, the direct channel dominates. This extends to medium-scale DSGE models: in Smets-Wouters (2007), 95.5 percent of the consumption response is direct [s:016].

3. **Introduce heterogeneous agents with two assets and realistic income risk.** The HANK model features a continuum of households differing in liquid wealth $b$, illiquid wealth $a$, and productivity $z$, with a leptokurtic idiosyncratic earnings process [s:017]. The transaction cost structure on the illiquid account creates an inaction region, so many households hold near-zero liquid wealth and behave as "wealthy hand-to-mouth" consumers with high marginal propensities to consume [s:019][s:007].

4. **Demonstrate that indirect effects dominate in HANK.** Because many households have high marginal propensities to consume out of labor income but low sensitivity to interest rate changes (due to the kink in their budget constraint), the direct intertemporal substitution channel is small [s:007]. Monetary policy becomes effective only to the extent that it generates a general equilibrium response of labor demand, and hence household income [s:007].

5. **Preserve aggregate consumption responses.** Despite the modest direct channel, overall consumption responses can be as large as in the data because of the powerful indirect general equilibrium effects [s:007]. This reconciles the observed strength of monetary policy with micro evidence of limited direct interest rate sensitivity [s:007][s:006].

## 5. Concrete Walkthrough / Core Equation

Consider the decomposition formula from equation (5) for the representative agent model with mean-reverting interest rates [s:013]. We verify the algebraic identity that the direct and indirect components sum to the total effect. Let $\rho = 0.04$, $\eta = 0.10$, and $\gamma = 1.0$. The total effect is $\frac{1}{\gamma\eta} = 10$. The direct component is $\frac{1}{\gamma\eta} \cdot \frac{\eta}{\rho+\eta} = 10 \cdot \frac{0.10}{0.14} \approx 7.143$. The indirect component is $\frac{1}{\gamma\eta} \cdot \frac{\rho}{\rho+\eta} = 10 \cdot \frac{0.04}{0.14} \approx 2.857$. The sum equals 10, confirming additivity [d:toy_check].

```python
# [d:toy_check]
import numpy as np

rho = 0.04
eta = 0.10
gamma = 1.0

total_effect = 1.0 / (gamma * eta)
direct = total_effect * (eta / (rho + eta))
indirect = total_effect * (rho / (rho + eta))

assert np.isclose(direct + indirect, total_effect), "Additivity fails"
assert np.isclose(direct, 10.0 * 0.10 / 0.14), "Direct component mismatch"
assert np.isclose(indirect, 10.0 * 0.04 / 0.14), "Indirect component mismatch"
assert np.isclose(direct / total_effect + indirect / total_effect, 1.0), "Shares don't sum to 1"
print(f"Total: {total_effect:.4f}, Direct: {direct:.4f}, Indirect: {indirect:.4f}")
```

## 6. Verification & Where It Breaks

The HANK model's central finding—that indirect general equilibrium effects dominate monetary policy transmission—depends critically on the supply side of the New Keynesian framework. The technology and labor market structure implicit in the model takes the mapping from goods demand to household labor income for granted; any modification that weakens this relationship would dampen the potency of monetary policy [s:008]. The model assumes a deterministic transition following a one-time zero-probability shock, which abstracts from aggregate uncertainty and the role of precautionary savings under risk [s:017]. The decomposition into direct and indirect effects is exact within the model's perturbation framework around the steady state, but the quantitative balance between the two channels is sensitive to calibration—particularly the parameters governing the wealth distribution, the transaction cost function, and the income process [s:007][s:019]. The paper also notes that forward guidance is typically less powerful in HANK than conventional monetary policy, in contrast to RANK models, and the extent of this difference depends on the decomposition between direct and indirect channels [s:008]. The result that monetary policy works through indirect effects does not necessarily imply that the intertemporal elasticity of substitution is small, as other offsetting direct effects can be powerful, including negative income effects on rich households and portfolio rebalancing [s:006].
