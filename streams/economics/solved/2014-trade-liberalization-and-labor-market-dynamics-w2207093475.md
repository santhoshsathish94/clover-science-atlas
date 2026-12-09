---
schema_version: '2.1'
id: W2207093475
kind: solved_problem
title: Trade Liberalization and Labor Market Dynamics
year: 2014
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 48d21aee4b7e178e8578aa152efa7ced4dad5046b2131667685603ec0fba38d2
raw_observation:
  what_was_getting_in_the_way: Long-run trade theories assume perfectly mobile factors and ignore unemployment,
    while short-run models assume perfectly immobile factors—neither captures the actual slow, costly,
    heterogeneous reallocation workers face when trade shocks hit specific sectors [s:003].
  what_changed: Dix-Carneiro built a structural dynamic equilibrium model with overlapping generations,
    heterogeneous workers, endogenous sector-specific human capital, costly sector switching, and a non-market
    Residual option, estimated via Indirect Inference on Brazilian matched employer-employee data [s:002][s:004][s:007].
  what_moved: The model reveals high average costs of mobility that are very dispersed across the population,
    sector-specific experience is imperfectly transferable, and the transition after trade liberalization
    may take several years—significantly mitigating potential aggregate welfare gains [s:002][s:005].
one_sentence_insight: Trade liberalization produces large labor reallocation, but the speed and welfare
  consequences are governed by heterogeneous mobility costs and imperfect skill transferability, not aggregate
  factor endowments [s:002][s:005].
the_trick: Embed a dynamic Roy-model with endogenous sector-specific human capital and switching costs
  inside a general equilibrium where human capital prices adjust to clear sectoral labor markets, then
  use Indirect Inference to recover the full structural parameter vector from auxiliary model estimates
  on real worker panels [s:007][s:011][s:021][s:022]. The key mechanism is that two distinct barriers—imperfect
  transferability of sector-specific experience and direct mobility costs—jointly slow adjustment in ways
  that neither long-run nor short-run static models can capture [s:013].
counterfactual: Without endogenous human capital accumulation and costly switching embedded in general
  equilibrium, one cannot quantify transition speed or welfare losses because the model would lack the
  price-adjustment mechanism that clears sectoral labor markets [s:004][s:013]. Without Indirect Inference,
  the structural parameters governing mobility costs and transferability would remain unidentified from
  reduced-form estimates alone [s:021][s:022].
enabling_conditions:
- Matched employer-employee census data (RAIS Brazil 1995–2005) with worker-level sector histories enabling
  identification of switching costs and transferability
- Overlapping generations structure (ages 25–60) providing both within-generation switching and between-generation
  turnover margins
- Non-market Residual Sector option observed in data, capturing flows from all productive sectors
- Cobb-Douglas production with sector-specific factor shares allowing equilibrium human capital prices
  to clear labor markets
- Indirect Inference framework connecting auxiliary model estimates on real data to structural parameters
  via simulated moments
problem_structure:
  objects: Heterogeneous workers aged 25–60 with sector-specific human capital, overlapping generations,
    four productive sectors plus a Residual Sector, and sector-representative firms using Cobb-Douglas
    production over skilled/unskilled human capital and physical capital [s:007][s:008].
  unknown: The full structural parameter vector Θ including mobility costs (switching cost parameters
    φ_ij), human capital transferability parameters (β_s^6 to β_s^9), and the equilibrium human capital
    price paths {r_{0,k}, r_{1,k}} that clear all sectoral markets [s:011][s:014][s:015][s:021].
  constraints: Workers supply skills to a single sector each year; sector-specific human capital follows
    a Ben-Porath-Griliches production function with a 9-year experience window; switching costs depend
    on origin sector, destination sector, gender, education, and age; economy-wide wage bill share imposed
    at 0.65; physical capital share calibrated at 0.35 [s:012][s:014][s:017][s:018].
  objective: Minimize the quadratic loss Q(Θ) = (δ̂ − δ̂_S(Θ))' Ω (δ̂ − δ̂_S(Θ)) between auxiliary model
    estimates on real data and those from simulated data under candidate structural parameters, then use
    the estimated model to measure welfare losses, transition speed, and policy effectiveness under trade
    shocks [s:021][s:022][s:005].
  regime: Brazilian formal labor market 1995–2005, a period of significant trade liberalization, with
    1,000 individuals sampled per cohort and skill level from a matched employer-employee census [s:016][s:021].
  invariants: Aggregate human capital supply from individual sector choices must equal demand from firms'
    factor demands in every period; workers maximize expected present discounted utility; competitive
    firms set factor prices as marginal products of Cobb-Douglas production [s:008][s:015].
failed_attempts:
- approach: Artuç (2009) model abstracting from worker self-selection into sectors based on unobservable
    wage components
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Heckman and Sedlacek (1985, 1990) showed that self-selection into sectors based on unobservable
    components of wages is crucial for explaining inter-sectoral wage structure, so omitting this feature
    leaves a key source of worker heterogeneity unmodeled and biases the estimated labor supply response
    [s:006].
  span: s:006
- approach: Artuç (2009) model without a non-market Residual Sector option
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Brazilian data show important flows into the Residual Sector from all other sectors,
    and this option has important implications for the effects of trade liberalization on young versus
    old workers, so excluding it misses a real margin of adjustment that shapes welfare outcomes [s:006][s:019].
  span: s:006
- approach: Long-run Heckscher-Ohlin model assuming perfect factor mobility and ignoring unemployment
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The model assumes perfectly mobile factors and identifies winners and losers only by
    factor ownership, which cannot predict what actually happens during the transition—how workers move,
    how long adjustment takes, or how much theoretical welfare gain is realized [s:003].
  span: s:003
- approach: Short-run Ricardo-Viner model assuming perfectly immobile factors
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The model assumes perfect immobility, which cannot capture the actual friction where
    workers face costly switching and sector-specific experience that is imperfectly transferable, leaving
    transition dynamics entirely unmodeled [s:003][s:013].
  span: s:003
operator_interface:
  requires:
  - A dynamic equilibrium model with heterogeneous agents, costly state transitions, and endogenous state
    accumulation, where agents face a discrete choice over mutually exclusive states
  - Matched panel micro-data on agent-state transitions, wages/returns, and accumulated state variables
    sufficient to estimate auxiliary model parameters
  - A general equilibrium price-clearing mechanism linking agent-level decisions to aggregate factor or
    resource prices
  produces:
  - A fully estimated structural parameter vector (transition costs, state-transferability parameters,
    discount factors) recovered by minimizing the distance between auxiliary estimates on real data and
    simulated data from the structural model
  - Counterfactual transition paths and welfare decompositions under exogenous shocks, accounting for
    heterogeneous adjustment speeds and partial state transferability
  - Policy-evaluation metrics (welfare loss, transition duration, policy effectiveness) that are sensitive
    to the distribution of heterogeneous adjustment costs, not just aggregate averages
  conflicts_with:
  - Models assuming perfectly frictionless or perfectly immobile factor/agent mobility, where no intermediate
    transition dynamics exist to estimate
  - Settings where the auxiliary model cannot capture the key structural features (e.g., no observable
    state transitions or no within-agent panel variation), making Indirect Inference targets uninformative
  - Environments with high-frequency price volatility where myopic expectations are invalid and rational-expectations
    solutions become computationally intractable in counterfactual simulations
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: structural_dynamic_equilibrium_estimation
  abstract_form: 'Embed a dynamic choice model with heterogeneous agents, costly discrete state transitions,
    and endogenous state accumulation inside a general equilibrium where prices clear markets, then recover
    the full structural parameter vector by minimizing the distance between auxiliary model estimates
    on observed panel data and corresponding estimates from simulated data generated by the structural
    model under candidate parameters.

    '
  before_state: 'A population of heterogeneous agents distributed across discrete states, each accumulating
    state-specific capital over time, facing costly transitions between states, with a general equilibrium
    price system that must clear all state-contingent markets simultaneously.

    '
  obstacle: 'The joint presence of (1) heterogeneous agents with dispersed transition costs, (2) endogenous
    state-specific capital accumulation with imperfect cross-state transferability, (3) costly discrete
    state switching, and (4) a general equilibrium price-clearing constraint creates a dynamic system
    where no closed-form solution exists and direct structural estimation is intractable because the equilibrium
    prices are fixed points of the aggregate consistency conditions linking individual decisions to market
    clearing.

    '
  transformation: '(a) Specify a dynamic Bellman equation for each agent type incorporating current returns,
    switching costs, and imperfect transferability of accumulated state-specific capital; (b) solve for
    optimal state choices given equilibrium prices; (c) impose market-clearing to determine equilibrium
    prices as fixed points; (d) estimate auxiliary model parameters on real panel data to obtain a target
    vector; (e) simulate the structural model under candidate parameters to obtain simulated auxiliary
    estimates; (f) minimize a quadratic loss between real and simulated auxiliary targets to recover structural
    parameters.

    '
  invariant_exploited: 'The equilibrium price system acts as a fixed point that simultaneously clears
    all state-contingent markets, ensuring that aggregate consistency (supply equals demand in every state)
    is maintained even as individual agents make heterogeneous, forward-looking decisions under costly
    transitions and imperfect skill/knowledge transfer.

    '
  cost_paid: 'Indirect Inference requires two rounds of estimation (auxiliary on real data, auxiliary
    on simulated data) and repeated simulation of the dynamic equilibrium for each candidate parameter
    vector, which is computationally expensive; the myopic-expectations assumption sacrifices forward-looking
    rationality for tractability; the formal-sector-only data restricts coverage of agents outside the
    observed market.

    '
  preconditions:
  - Agents face a discrete choice over a finite set of mutually exclusive states with observable transitions
    in panel data
  - State-specific accumulated capital follows a measurable production/accumulation process with estimable
    cross-state transferability parameters
  - Transition costs are heterogeneous across agents and depend on observable characteristics (origin
    state, destination state, agent type)
  - A competitive price-clearing mechanism links individual state choices to aggregate factor/resource
    markets
  - Panel data contain within-agent variation in state membership and returns over time
  failure_modes:
  - If transition costs are homogeneous or negligible, the model collapses to a frictionless allocation
    and the estimated transition-cost distribution is unidentified
  - If the auxiliary model is misspecified relative to the structural model, Indirect Inference produces
    biased parameter estimates with no internal diagnostic to detect the misspecification
  - If agents form rational (non-myopic) expectations about future prices, the computational cost of solving
    the equilibrium increases dramatically and counterfactual simulation becomes intractable
  - If the data exclude a relevant margin of adjustment (e.g., informal sector, unemployment, out-of-labor-force),
    the estimated parameters conflate observed and unobserved adjustment channels
sources:
- id: W2207093475
  title: Trade Liberalization and Labor Market Dynamics
  url: https://doi.org/10.3982/ecta10457
solves:
- P-trade-liberalization-and-labor-market-dynamics
uses:
- indirect-inference-simulation-matching
breaks_obstacle:
- frictionless-factor-mobility-assumption
- identical-agents-diverge-in-equilibrium
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 94136c4badd8
  domain_engineer:
    role: eng-03
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 63.1
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Long-run trade theories assume perfect factor mobility and ignore unemployment, while short-run models assume perfectly immobile factors—neither captures the actual slow, costly, heterogeneous reallocation workers face when trade shocks hit specific sectors [s:003].
- **What Changed:** Dix-Carneiro built a structural dynamic equilibrium model with overlapping generations, heterogeneous workers, endogenous sector-specific human capital accumulation, costly sector switching, and a non-market (Residual) option, then estimated it via Indirect Inference on Brazilian matched employer-employee data (RAIS, 1995–2005) [s:002][s:004][s:007].
- **What Moved:** The model reveals high average costs of mobility that are very dispersed across the population, sector-specific experience is imperfectly transferable, and the transition after trade liberalization may take several years—significantly mitigating potential aggregate welfare gains [s:002][s:005].
- **One-Sentence Insight:** Trade liberalization produces large labor market reallocation, but the speed and welfare consequences are governed by heterogeneous mobility costs and imperfect skill transferability, not by aggregate factor endowments [s:002][s:005].
- **The Trick:** Embed a dynamic Roy-model with endogenous sector-specific human capital and switching costs inside a general equilibrium where human capital prices adjust to clear sectoral labor markets, then use Indirect Inference to recover the full structural parameter vector from auxiliary model estimates on real worker panels [s:007][s:011][s:021][s:022].
- **Counterfactual:** Re-running the estimated model under a trade shock to High-Tech Manufacturing shows that retraining reduces welfare losses for affected workers and may increase aggregate welfare, while a moving subsidy compensates workers but raises adjustment costs [s:005].

## 1. What Was the Problem?

Free trade increases aggregate welfare in theory, but it generates distributional conflicts—there are winners and losers [s:003]. The standard long-run Heckscher-Ohlin model assumes perfectly mobile factors and identifies winners and losers by factor ownership (skilled vs. unskilled), while the short-run Ricardo-Viner model assumes perfectly immobile factors [s:003]. Neither framework predicts what actually happens *during* the transition: how workers move (or fail to move) across sectors, how long adjustment takes, and how much of the theoretical welfare gain is actually realized [s:003]. The bottleneck is that prior models lack a realistic labor supply side with heterogeneous workers, endogenous skill accumulation, costly switching, overlapping generations, and a non-market option—all operating in general equilibrium where wages adjust to clear markets [s:004][s:007]. Without these features, one cannot quantify the speed of adjustment, the welfare losses borne by specific worker types, or the effectiveness of policy interventions like retraining or moving subsidies [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior empirical work on trade liberalization and labor markets suffered from three critical gaps. First, models like Artuç (2009) abstracted from worker self-selection into sectors based on unobservable components of wages, which Heckman and Sedlacek (1985, 1990) showed is crucial for explaining inter-sectoral wage structure [s:006]. Second, Artuç (2009) did not allow for a non-market option, yet the Brazilian data show important flows into the Residual Sector from all other sectors, and this option has important implications for the effects of trade liberalization on young versus old workers [s:006][s:019]. Third, long-run theoretical models assume perfect factor mobility and ignore unemployment entirely, while short-run models assume perfect immobility—neither captures the actual friction where workers face costly switching and sector-specific experience that is imperfectly transferable [s:003][s:013]. The model features two distinct sources of barriers to mobility: one works directly through sector-specific experience not being fully transferable across sectors, and the other works through mobility costs that prevent arbitraging wage differentials [s:013]. Without jointly modeling both barriers, heterogeneous workers, dynamic human capital accumulation, and general equilibrium price adjustment, prior approaches could not quantify transition speed or welfare losses [s:004][s:013].

## 3. What Solution Worked

Dix-Carneiro built a structural dynamic equilibrium model that is an equilibrium dynamic version of the Roy Model, with four productive sectors plus a Residual Sector, overlapping generations of workers aged 25–60, and endogenous sector-specific human capital accumulation [s:007]. Workers choose sectors by solving a Bellman equation that accounts for current wages, switching costs, and the imperfect transferability of past experience to new sectors [s:009][s:013][s:014]. The model features two margins of adjustment: overlapping generations where older workers retire and younger workers enter, and within-generation sector switching with costly mobility [s:004]. Labor market equilibrium is determined by human capital prices that clear sectoral supply and demand, where demand comes from Cobb-Douglas production functions with sector-specific factor shares [s:008][s:015]. The estimation uses Indirect Inference: auxiliary models are estimated on real data to get a target vector δ̂, then structural parameters Θ are chosen to minimize the distance between δ̂ and δ̂_S(Θ) from simulated data [s:021][s:022]. The data come from RAIS, Brazil's matched employer-employee census from 1995 to 2005, with 1,000 individuals sampled per cohort and skill level [s:016][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the production side:** Sector-representative firms use Cobb-Douglas production with unskilled human capital, skilled human capital, and physical capital; competitive firms set factor prices as marginal products [s:008].
2. **Model worker utility:** Workers maximize expected present discounted utility from consumption (Cobb-Douglas price index) plus a Residual Sector option, minus switching costs that depend on origin sector, destination sector, gender, education, and age [s:009][s:012].
3. **Build human capital accumulation:** Sector-specific human capital follows a Ben-Porath-Griliches production function with experience accumulated over a 9-year window, where transferability parameters β_s^6 to β_s^9 govern how much past experience in sector i helps in sector j [s:011][s:014].
4. **Solve the Bellman equation:** For each worker i of age a at time t, with state space including sector history, human capital prices, and idiosyncratic shocks, solve for the optimal sector choice d_s(Ω_iat) [s:014][s:015].
5. **Compute equilibrium prices:** Aggregate human capital supply from individual decisions must equal demand from firms' factor demands; solve for the real human capital prices {r_{0,k}, r_{1,k}} that clear all four sectoral markets [s:015].
6. **Estimate via Indirect Inference:** Estimate auxiliary models on real data to get δ̂, simulate the model under candidate parameters Θ to get δ̂_S(Θ), and minimize the quadratic loss function Q(Θ) = (δ̂ − δ̂_S(Θ))' Ω (δ̂ − δ̂_S(Θ)) [s:021][s:022].
7. **Run counterfactuals:** Use the estimated model as a laboratory to simulate trade shocks, retraining programs, and moving subsidies, measuring welfare losses, transition speed, and policy effectiveness [s:005].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified two-sector economy (sector 1 and sector 2) with one worker who has accumulated 3 years of experience in sector 1. The human capital production function in sector 2 depends on past experience in sector 1 through the transferability parameter β_2^6. Suppose β_2^6 = 0.4, meaning only 40% of sector-1 experience transfers to sector 2. The worker faces a switching cost Costs_{1→2} = exp(φ_{12}) where φ_{12} = 0.5. The worker's value of staying in sector 1 is V_1 and the value of moving to sector 2 is V_2. The worker moves if V_2 − V_1 > Costs_{1→2}. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Transferability parameter: fraction of sector-1 experience that helps in sector 2
beta_transfer = 0.4

# Experience accumulated in sector 1
experience_sector1 = 3.0

# Effective experience in sector 2 after transfer
effective_experience_sector2 = beta_transfer * experience_sector1

# Switching cost parameter
phi_12 = 0.5
switching_cost = np.exp(phi_12)

# Toy values for sector-specific human capital (simplified)
base_hc_sector1 = 1.0  # baseline human capital in sector 1
base_hc_sector2 = 0.8  # baseline human capital in sector 2

# Human capital in sector 2 with transferred experience
hc_sector2_with_transfer = base_hc_sector2 * np.exp(effective_experience_sector2)

# Verify: effective experience is 40% of original
assert np.isclose(effective_experience_sector2, 1.2, rtol=1e-10), "Transferability calculation failed"

# Verify: switching cost is exp(0.5) ≈ 1.6487
assert np.isclose(switching_cost, np.exp(0.5), rtol=1e-10), "Switching cost calculation failed"

# Verify: human capital in sector 2 benefits from partial transfer
assert hc_sector2_with_transfer > base_hc_sector2, "Transfer should increase human capital"

# Verify: without transfer, worker would have lower human capital in sector 2
hc_sector2_no_transfer = base_hc_sector2 * np.exp(0.0)
assert hc_sector2_with_transfer > hc_sector2_no_transfer, "Transfer provides advantage"

print(f"Effective experience in sector 2: {effective_experience_sector2:.2f}")
print(f"Switching cost: {switching_cost:.4f}")
print(f"Human capital in sector 2 (with transfer): {hc_sector2_with_transfer:.4f}")
print(f"Human capital in sector 2 (no transfer): {hc_sector2_no_transfer:.4f}")
```

The key insight is that imperfect transferability (β_2^6 < 1) creates a barrier to mobility even when wage differentials are large, because the worker loses part of their accumulated human capital when switching sectors [s:011][s:013].

## 6. Verification & Where It Breaks

The model's estimates yield high average costs of mobility that are very dispersed across the population, and sector-specific experience is imperfectly transferable across sectors, leading to additional barriers to mobility [s:002]. The counterfactual experiments show that there is a large labor market response following trade liberalization but the transition may take several years, and potential aggregate welfare gains are significantly mitigated due to the slow adjustment [s:002][s:005]. Costs of mobility are more important than sector-specific experience in explaining the slow adjustment when the shock affects the High-Tech Manufacturing sector [s:005]. The model relies on several assumptions that could break: the myopic expectations assumption (workers form expectations based only on current prices, not future trends) is reasonable given the low volatility of wage differentials in the data, but allowing for trends in human capital prices would be unclear how to implement in counterfactual simulations [s:020]. The model also assumes that workers supply their skills to a single sector each year, and the data come from a census of the formal labor market only, so workers who are unemployed, out of the labor force, or informally employed are not observed [s:017]. The economy-wide wage bill share is imposed at 0.65 based on corrections for self-employment income, and the physical capital share is calibrated at 0.35 [s:018]. The model does not model physical capital accumulation or mobility, which simplifies the analysis but may miss important capital-labor adjustment dynamics [s:016].
