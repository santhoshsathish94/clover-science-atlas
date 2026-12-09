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
one_sentence_insight: In HANK models, indirect general-equilibrium effects via labor demand dominate direct
  intertemporal substitution in monetary policy transmission.
the_trick: The authors build a Heterogeneous Agent New Keynesian model with two saving instruments of
  different liquidity and an empirically calibrated idiosyncratic income process with leptokurtic shocks,
  which generates realistic wealth distributions and marginal propensities to consume. This structure
  reveals that wealthy hand-to-mouth households emerge, making the indirect channel—general equilibrium
  expansion of labor demand and household income—the dominant driver of consumption response, rather than
  the direct intertemporal substitution channel that dominates in representative agent models.
counterfactual: Without heterogeneous agents, monetary policy transmission is incorrectly modeled as almost
  exclusively a direct intertemporal substitution effect, missing the substantial indirect general equilibrium
  effects on labor demand and household income that actually drive the consumption response.
enabling_conditions:
- Two saving instruments with different degrees of liquidity (liquid and illiquid assets)
- Empirically realistic idiosyncratic income process with leptokurtic income changes
- Exogenous borrowing constraint on liquid assets
- Transaction cost on illiquid account with linear inaction region and convex component ensuring finite
  deposit rates
- New Keynesian supply side with price stickiness and Taylor rule monetary authority
- Model parameterized to match joint distribution of earnings, liquid wealth, and illiquid wealth
problem_structure:
  objects: Heterogeneous households indexed by liquid asset holdings, illiquid asset holdings, and idiosyncratic
    labor productivity; interest rate path; aggregate consumption; labor demand; household labor income
    distributions.
  unknown: The relative magnitude of direct (intertemporal substitution) versus indirect (general equilibrium
    labor demand and income) effects on aggregate consumption following an interest rate change.
  constraints: Households face exogenous borrowing limits on liquid assets; transaction costs on illiquid
    accounts with linear inaction region; price stickiness on supply side; Taylor rule monetary policy;
    additive decomposition of consumption response into direct and indirect components must hold.
  objective: Decompose the overall consumption response to an interest rate shock into direct and indirect
    general equilibrium effects and determine which channel dominates in realistic heterogeneous-agent
    economies.
  regime: Small-to-medium open economy New Keynesian framework with mean-reverting interest rate shocks;
    calibrated to match empirical joint distributions of household earnings and wealth.
  invariants: 'The additive decomposition identity holds: total effect equals 1/(gamma * eta), splitting
    into direct share eta/(rho+eta) and indirect share rho/(rho+eta); the supply-side structure mapping
    goods demand to labor income remains fixed.'
failed_attempts:
- approach: Representative Agent New Keynesian (RANK) models, e.g., Smets and Wouters (2007)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: RANK models fail to capture the vast inequality in wealth holdings and composition across
    households, causing intertemporal substitution to drive virtually all transmission (95.5% in Smets-Wouters)
    while rendering indirect general equilibrium effects unimportant, which contradicts empirical evidence.
  span: s:003
- approach: Models ignoring heterogeneous liquidity and borrowing constraints
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: A sizable fraction of households hold close to zero liquid wealth and face high borrowing
    costs, making them insensitive to small interest rate changes; some households rebalance asset portfolios
    rather than adjusting consumption, a behavior invisible in models without multiple liquid assets.
  span: s:006
operator_interface:
  requires:
  - A single aggregate response variable decomposable into additive direct and indirect channels via a
    general-equilibrium feedback loop
  - A heterogeneous population with observable distributional state (e.g., asset holdings, income) that
    breaks the aggregation identity
  - A supply-side structure that maps demand stimulus into real-factor-income changes (non-vanishing feedback
    gain)
  produces:
  - A quantitative split of total response into direct and indirect channel contributions with identified
    relative magnitudes
  - A corrected transmission-mechanism model where indirect general-equilibrium effects dominate
  conflicts_with:
  - Supply-side structures where demand stimulus does not propagate to real factor income (feedback gain
    near zero)
  - Populations with homogeneous holdings where the aggregation identity holds and heterogeneity adds
    no information
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A single aggregate response to a perturbation is decomposed into an additive direct
    channel (agent-level intertemporal substitution) and an indirect channel (general-equilibrium factor-demand
    feedback), revealing that the dominant channel reverses when the agent population is heterogeneous
    in its sensitivity to the perturbation.

    '
  before_state: 'A homogeneous-agent model in which a perturbation propagates almost entirely through
    one direct channel (intertemporal substitution), with indirect general-equilibrium effects negligible;
    the aggregate response is dominated by a single mechanism.

    '
  obstacle: 'The homogeneous-agent aggregation identity collapses a heterogeneous population into a single
    representative unit, erasing distributional variation in sensitivity to the perturbation and thereby
    misattributing the dominant transmission channel.

    '
  transformation: 'Replace the single representative agent with a distribution of heterogeneous agents
    indexed by portfolio composition and income state; introduce a two-asset structure with differential
    liquidity and transaction costs that generates an inaction region; re-derive the additive decomposition
    of the aggregate response, which now reveals that the indirect general-equilibrium channel (factor-demand
    expansion → income → consumption) dominates over the direct channel.

    '
  invariant_exploited: 'Additive separability of the consumption response into direct and indirect components
    under a linearized general-equilibrium structure; the decomposition is exact when the supply-side
    feedback from demand to factor income is well-defined.

    '
  cost_paid: 'Computational complexity increases from solving a single representative agent''s problem
    to solving a distributional fixed-point over heterogeneous agent states; calibration requires matching
    a joint distribution of earnings and multi-asset wealth rather than aggregate moments alone.

    '
  preconditions:
  - Agent population exhibits sufficient heterogeneity in asset holdings and income to break the representative-agent
    aggregation identity
  - A well-defined general-equilibrium feedback loop exists from aggregate demand to real factor income
  - The perturbation is small enough that linearized additive decomposition remains valid
  failure_modes:
  - If the supply-side structure weakens the mapping from demand stimulus to factor income, the indirect
    channel vanishes and the decomposition reverts to the direct-channel-dominated regime
  - If agent heterogeneity is insufficient (e.g., all agents have near-zero marginal propensity to consume
    out of the perturbed variable), both channels are negligible and the decomposition is uninformative
  - The decomposition assumes additive separability; strong nonlinear interactions between direct and
    indirect channels invalidate the clean split
sources:
- id: W2253894436
  title: Monetary Policy According to HANK
  url: https://doi.org/10.1257/aer.20160042
solves:
- P-monetary-policy-according-to-hank
uses:
- additive-channel-decomposition
- heterogeneous-agent-portfolio-structure
breaks_obstacle:
- representative-agent-aggregation-blindness
depends_on: []
combines_with:
- ARXIV-2602.09490
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.91
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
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
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In a Heterogeneous Agent New Keynesian (HANK) model, the indirect effects of an interest rate cut—operating through a general equilibrium increase in labor demand—far outweigh direct effects such as intertemporal substitution, which is in stark contrast to Representative Agent New Keynesian (RANK) models where intertemporal substitution drives virtually all of the transmission [s:003].
- **The Trick:** The authors introduce a HANK model featuring multiple assets with different degrees of liquidity and an idiosyncratic income process with leptokurtic income changes, which generates empirically realistic distributions of household wealth and marginal propensities to consume [s:003].
- **Counterfactual:** Without this heterogeneous agent framework, monetary policy transmission would be incorrectly modeled as almost exclusively a direct intertemporal substitution effect, failing to capture the substantial indirect general equilibrium effects on labor demand and household income [s:007].

## 1. What Was the Problem?
The prerequisite for successful monetary policy is a satisfactory understanding of the monetary transmission mechanism, specifically how interest rate changes affect household consumption [s:005]. Changes in interest rates affect consumption through direct effects (intertemporal substitution) and indirect effects (general equilibrium expansion in labor demand and labor income) [s:005]. Understanding this transmission mechanism requires assessing the relative magnitude of these direct and indirect channels [s:005]. 

Prior to this work, it was unclear how much of the consumption response to an interest rate change was driven by households substituting consumption over time versus the broader macroeconomic expansion of labor demand [s:005]. The problem was to accurately decompose the overall consumption response to an interest rate change into these direct and indirect effects within a realistic economic environment [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
In small- and medium-scale Representative Agent New Keynesian (RANK) economies, intertemporal substitution drives virtually all of the transmission from interest rates to consumption, making indirect effects unimportant [s:003]. For instance, in the Smets and Wouters (2007) model, 95.5 percent of the overall consumption response to an expansionary monetary policy shock is accounted for by direct intertemporal substitution effects [s:016]. 

This bottleneck occurs because RANK models fail to capture the vast inequality in wealth holdings and composition across households [s:006]. A sizable fraction of households hold close to zero liquid wealth and face high borrowing costs, making them insensitive to small changes in interest rates [s:006]. Furthermore, some households may react to an interest rate cut by rebalancing their asset portfolio rather than by saving less and consuming more [s:006].

## 3. What Solution Worked
The solution is a Heterogeneous Agent New Keynesian (HANK) model that yields empirically realistic distributions of household wealth and marginal propensities to consume [s:003]. The model's key features are an empirically realistic process for idiosyncratic income risk and the existence of two saving instruments with different degrees of liquidity [s:017]. 

In this environment, wealthy hand-to-mouth households with high marginal propensities to consume emerge [s:017]. The main finding is that, in stark contrast to RANK economies, in the HANK model the direct effects of interest rate shocks are small, while the indirect effects are substantial [s:007]. Monetary policy is effective only to the extent that it generates a general equilibrium response of labor demand, and hence of household income [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The authors introduce a formal decomposition of the overall consumption response to an interest rate change into direct and indirect effects, applying it to benchmark New-Keynesian models [s:010]. 
2. They demonstrate that in representative agent economies, conventional monetary policy works almost exclusively through direct intertemporal substitution, and indirect general equilibrium effects are unimportant [s:010]. 
3. They then lay out a HANK framework where households are indexed by their holdings of liquid assets, illiquid assets, and idiosyncratic labor productivity [s:017]. 
4. Households face an exogenous limit on borrowing in liquid assets and pay a transaction cost for depositing into or withdrawing from their illiquid account [s:018]. 
5. This transaction cost has a linear component that generates an inaction region in households' optimal deposit policies, and a convex component that ensures deposit rates are finite [s:019]. 
6. The model's supply side is kept purposefully simple, borrowing assumptions from the New Keynesian literature like price stickiness and a monetary authority that operates a Taylor rule [s:017]. 
7. By parameterizing the model to be consistent with the joint distribution of earnings, and liquid and illiquid wealth, the model captures microeconomic household consumption behavior [s:007]. 
8. Consequently, the indirect effects of an unexpected cut in interest rates, which operate through a general equilibrium increase in labor demand, far outweigh direct effects [s:003].

## 5. Concrete Walkthrough / Core Equation
To understand the decomposition of the initial consumption response in a RANK model, we can look at the formula for the relative importance of the direct effect when the interest rate path mean-reverts [s:013]. The decomposition of the initial consumption response to an interest rate shock $dr_0$ is given by:
$-\frac{d \log C_0}{dr_0} = \frac{1}{\gamma \eta} \left[ \frac{\eta}{\rho + \eta} \right]_{\text{direct}} + \frac{1}{\gamma \eta} \left[ \frac{\rho}{\rho + \eta} \right]_{\text{indirect}}$ [s:013]

Let's construct a toy example to verify this additive decomposition. Suppose the intertemporal elasticity of substitution is $1/\gamma = 0.5$ (so $\gamma = 2$), the discount rate is $\rho = 0.04$, and the rate of mean reversion is $\eta = 0.06$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters
gamma = 2.0
rho = 0.04
eta = 0.06

# Components from equation (5) [s:013]
# direct_effect = (1 / (gamma * eta)) * (eta / (rho + eta))
#              = 1 / (gamma * (rho + eta))
# indirect_effect = (1 / (gamma * eta)) * (rho / (rho + eta))
#
# total_effect = direct_effect + indirect_effect
#              = (1 / (gamma * eta)) * (eta + rho) / (rho + eta)
#              = (1 / (gamma * eta)) * 1
#              = 1 / (gamma * eta)

direct_effect = (1 / (gamma * eta)) * (eta / (rho + eta))
indirect_effect = (1 / (gamma * eta)) * (rho / (rho + eta))
total_effect = direct_effect + indirect_effect

# Correct analytical total: 1 / (gamma * eta)
analytical_total = 1 / (gamma * eta)

assert np.isclose(total_effect, analytical_total), "Additive decomposition failed!"
assert np.isclose(direct_effect, 1 / (gamma * (rho + eta))), "Direct effect mismatch!"
assert np.isclose(indirect_effect, (1 / (gamma * eta)) * (rho / (rho + eta))), "Indirect effect mismatch!"
```

## 6. Verification & Where It Breaks
The model's validity relies on the mapping from goods demand to household labor income. The technology and labor market structure implicit in the New Keynesian supply side takes this mapping for granted, but any modification that weakens this relationship would dampen the potency of monetary policy [s:008]. 

Furthermore, the monetary authority must be confident that a demand stimulus does indeed lead to a rise in household labor income [s:008]. If the indirect channel is at work, the overall consumption responses can be as large as in the data, even though the strength of the direct channel is modest [s:007]. However, because the indirect channel operates through the real economy, it is typically outside the direct control of the monetary authority, making it difficult to guarantee a contemporary change in aggregate consumption of a certain size [s:008].
