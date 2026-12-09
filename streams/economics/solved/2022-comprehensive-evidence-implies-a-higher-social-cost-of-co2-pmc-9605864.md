---
schema_version: '2.1'
id: PMC-9605864
kind: solved_problem
title: Comprehensive evidence implies a higher social cost of CO2
year: 2022
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 31ddf5ebe7120feab78675a5e53a11179379718cc0045a962cc4735efd461a3a
one_sentence_insight: Propagating compounding uncertainties through socioeconomic,
  climate, damage, and discounting modules via Monte Carlo sampling yields a mean
  SC-CO₂ of $185/tCO₂, triple the prior $51 estimate.
the_trick: Replace deterministic point estimates in every IAM component with fully
  probabilistic distributions and propagate them jointly through 10,000 Monte Carlo
  draws, so compounding uncertainties across socioeconomic pathways, climate response,
  sectoral damages, and stochastic discounting are captured rather than ignored. Anchor
  the near-term discount rate to 2%—tied to observed real interest rates and a Ramsey-like
  stochastic consumption-growth framework—rather than the conventional constant 3%,
  which alone accounts for the largest single contributor to the revised estimate.
counterfactual: Without the lower 2% discount rate and updated sectoral damage functions,
  the estimate would remain near DICE-2016R's $44/tCO₂, failing to reflect current
  climate science, mortality risk, and observed interest-rate declines. Deterministic
  point estimates would also collapse the wide uncertainty band ($44–$413) into a
  single misleadingly precise number.
enabling_conditions:
- Fully probabilistic multi-century socioeconomic projections (RFF-SPs) with expert-elicited
  uncertainty over policy and technology, extending to 2300
- Open-source Mimi.jl platform enabling modular coupling of socioeconomic, climate,
  sea-level, damage, and discounting components
- FaIR v1.6.2 climate model with state-dependent carbon cycle feedback replicating
  Earth system model behavior
- Regionally disaggregated sectoral damage functions covering mortality, agriculture,
  sea-level rise, and energy costs
- Stochastic Ramsey-like discounting framework with ρ = 0.2% and η = 1.24 consistent
  with recent real interest rate literature
- Monte Carlo infrastructure (10,000 draws) to propagate interrelated uncertainties
  across all modules simultaneously
problem_structure:
  objects: 'Integrated assessment model (IAM) composed of four coupled sub-modules:
    socioeconomic projections (population, GDP, emissions), a simple climate model
    (FaIR with carbon cycle feedback), sectoral damage functions (mortality, agriculture,
    coastal, energy), and a stochastic discounting kernel. Each sub-module maps inputs
    to probability distributions over outputs spanning 2020–2300.'
  unknown: The social cost of CO₂ (SC-CO₂) expressed as the present value of marginal
    damages per tonne of CO₂ emitted, treated as a full probability distribution rather
    than a point estimate.
  constraints: SC-CO₂ must integrate over compounding uncertainties across all four
    sub-modules simultaneously; discount rate must be consistent with observed real
    interest rates and stochastic consumption growth; damage functions must be empirically
    calibrated and sectorally disaggregated; climate model must replicate Earth system
    model carbon cycle feedback behavior.
  objective: Produce a calibrated probability distribution of SC-CO₂ that reflects
    the best available scientific, economic, and demographic evidence, suitable for
    regulatory impact analysis.
  regime: Multi-century horizon (2020–2300) with global coverage across multiple regions;
    operates in a regime of deep uncertainty where socioeconomic, climate sensitivity,
    and damage parameters are jointly uncertain and interrelated.
  invariants: Total radiative forcing must be consistent with cumulative emissions
    via the carbon cycle; damage functions must be monotone in temperature increase;
    discount rate must reflect intertemporal consumption preferences; Monte Carlo
    draws must preserve inter-module correlations.
failed_attempts:
- approach: Deterministic point-estimate IAMs (e.g., DICE-2016R)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous IAMs like DICE used deterministic point estimates rather
    than probabilistic uncertainty, failing to propagate compounding uncertainties
    across socioeconomic, climate, and damage components, which collapsed the true
    uncertainty range into a single misleadingly precise value.
  span: s:007
- approach: Socioeconomic scenarios (SSP narratives) without associated probabilities
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Socioeconomic scenarios lacked associated probabilities and could
    not span the continuous, multi-century uncertainty space needed for SC-CO₂ estimation,
    leaving a critical input dimension unquantified.
  span: s:012
- approach: Simplified climate models without carbon cycle feedback
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Climate models used in prior IAMs lacked carbon cycle feedback and
    responded too slowly to radiative forcing changes compared to more sophisticated
    Earth system models, systematically underestimating long-run warming.
  span: s:032
- approach: Aggregate damage functions from decades-old studies
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Damage functions were outdated, based on decades-old studies, and
    did not include non-market sectoral damages such as mortality risk, omitting the
    largest single damage contributor ($90/tCO₂).
  span: s:008
- approach: Constant 3% discount rate disconnected from observed interest rates
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Discounting used a constant 3% rate disconnected from observed real
    interest rates, which had declined substantially over recent decades, systematically
    undervaluing distant-future damages and suppressing the SC-CO₂ estimate.
  span: s:015
operator_interface:
  requires:
  - A multi-stage sequential pipeline where each stage maps outputs of the prior stage
    to inputs of the next
  - Per-stage parametric uncertainty distributions (or expert-elicited priors) available
    for sampling
  - A well-defined scalar summary statistic (e.g., present-value metric) aggregating
    all pipeline stages
  - A discounting or aggregation rule that is sensitive to the temporal profile of
    stage outputs
  produces:
  - Full probability distribution (not point estimate) of the scalar summary statistic
  - Per-stage partial contributions to the summary statistic with their own uncertainty
    bands
  - Decomposition isolating which pipeline stage update drives the largest shift in
    the summary
  conflicts_with:
  - Stages whose uncertainties are strongly correlated but modeled as independent
    (underestimates tail risk)
  - Summary statistic that is non-monotone in a stage parameter (Monte Carlo mean
    may not reflect policy-relevant quantile)
  - Pipeline stages with discontinuous or non-smooth response surfaces (Monte Carlo
    convergence degrades)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: modular_stochastic_cascade_propagation
  abstract_form: 'Propagate compounding parametric uncertainties through a multi-stage
    sequential pipeline via

    Monte Carlo sampling at each stage, producing a full probability distribution
    of a terminal

    scalar summary statistic and a per-stage decomposition of its variance contributions.

    '
  before_state: 'A multi-stage pipeline where each stage maps inputs to outputs, but
    each stage is

    parameterized by a single deterministic point estimate; the terminal scalar summary

    is a single number with no uncertainty quantification, and updating any single
    stage

    does not reveal how much of the terminal variance it explains.

    '
  obstacle: 'Deterministic point estimates at each stage fail to capture compounding
    uncertainty

    across stages; stale or disconnected parameters in any single stage silently bias
    the

    terminal summary without diagnostic signal; the terminal scalar cannot be decomposed

    to identify which stage update matters most.

    '
  transformation: '(1) Replace each stage''s point estimate with a calibrated probability
    distribution

    (from empirical data, expert elicitation, or Bayesian updating). (2) Draw N joint

    samples across all stages, propagating each sample through the full pipeline.

    (3) Aggregate the N terminal values into a probability distribution of the scalar

    summary. (4) Decompose the terminal distribution into per-stage partial contributions

    by toggling stage updates on/off.

    '
  invariant_exploited: 'Linearity (or monotone continuity) of each stage map preserves
    the ordering and

    approximate distributional shape of its inputs, so Monte Carlo sampling at each

    stage composes additively in log-space or multiplicatively in level-space to yield

    a well-behaved terminal distribution; the pipeline''s sequential structure ensures

    that stage-wise variance decomposition is identifiable.

    '
  cost_paid: 'N pipeline evaluations (N = 10,000 in the source) instead of 1; requires
    calibrated

    uncertainty distributions for every stage parameter (expert elicitation cost);

    Monte Carlo convergence rate O(1/√N) for tail quantiles; omitted pipeline stages

    introduce systematic downward bias in the terminal distribution.

    '
  preconditions:
  - Each pipeline stage must be a well-defined function from its inputs to its outputs
    (deterministic given parameters)
  - Stage parameters must have identifiable uncertainty distributions (empirical,
    elicited, or Bayesian)
  - The terminal scalar summary must be a monotone or at least continuous function
    of stage outputs
  - Inter-stage correlations must be either negligible or explicitly modeled in the
    joint sampling
  failure_modes:
  - Omitted pipeline stages (unmodeled sectors) produce systematic one-sided bias
    in the terminal estimate
  - Strong inter-stage correlations modeled as independent inflate confidence and
    underestimate tail risk
  - Non-smooth or discontinuous stage response surfaces cause Monte Carlo estimates
    to converge slowly or to biased quantiles
  - Expert-elicited distributions that are poorly calibrated (overconfident or under-dispersed)
    propagate silently through all downstream stages
sources:
- id: PMC-9605864
  title: Comprehensive evidence implies a higher social cost of CO2
  url: https://doi.org/10.1038/s41586-022-05224-9
solves:
- P-comprehensive-evidence-implies-a-higher-social-cost-of-c
uses:
- monte-carlo-uncertainty-propagation
- modular-cascade-coupling
- stochastic-discounting-via-ramsey
- sectoral-damage-decomposition
- expert-elicited-probabilistic-projection
breaks_obstacle:
- deterministic-point-estimate-blindness
- stale-component-accumulation
- constant-disconnect-rate-mispricing
depends_on: []
combines_with:
- W2116151775
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 52.95
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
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
- **One-Sentence Insight:** Coupling fully probabilistic socioeconomic projections, state-of-the-art climate models, sectoral damage functions, and empirically calibrated stochastic discounting into a single modular IAM (GIVE) yields a mean SC-CO₂ of $185 per tCO₂—triple the widely used US government value of $51 per tCO₂ [s:002][s:014].
- **The Trick:** Propagate compounding uncertainties through every step—socioeconomics, climate, damages, discounting—via Monte Carlo sampling (10,000 draws) rather than deterministic point estimates, and use a lower 2% near-term discount rate tied to observed real interest rates and stochastic consumption growth [s:007][s:010][s:015].
- **Counterfactual:** Without the lower discount rate and updated damage functions, the estimate would remain near DICE-2016R's $44 per tCO₂; the discount rate change alone accounts for the single largest contributor to the increase [s:017][s:019].

## 1. What Was the Problem?
The US government and other nations use the SC-CO₂ to measure the benefits of reducing CO₂ emissions in regulatory impact analysis of over 60 finalized, economically significant regulations, including appliance efficiency standards and vehicle emissions rules [s:004]. The SC-CO₂ is estimated via integrated assessment models (IAMs) that couple simplified climate and economic representations through a four-step process: socioeconomic projections drive emissions, emissions drive climate outcomes, climate impacts are monetized as damages, and discounting converts future damages to present value [s:005]. A 2017 NASEM report found that leading IAMs had not kept pace with advances in climate, economic, and demographic science, and that damage functions were largely based on studies from several decades ago [s:006]. The widely used US government value of $51 per tCO₂ (at a 3% constant discount rate) rested on outdated components that failed to capture recent scientific understanding [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous IAMs like DICE used deterministic point estimates rather than probabilistic uncertainty, failing to propagate compounding uncertainties across socioeconomic, climate, and damage components [s:007][s:009]. Socioeconomic scenarios (e.g., SSP narratives) lacked associated probabilities and could not span the continuous, multi-century uncertainty space needed for SC-CO₂ estimation [s:012][s:030]. Climate models used in prior IAMs lacked carbon cycle feedback and responded too slowly to radiative forcing changes compared to more sophisticated Earth system models [s:032]. Damage functions were outdated, based on decades-old studies, and did not include non-market sectoral damages such as mortality risk [s:008][s:009]. Discounting used a constant 3% rate disconnected from observed real interest rates, which had declined substantially over recent decades [s:015].

## 3. What Solution Worked
The GIVE model, built on the open-source Mimi.jl platform, integrates four key advances: (1) fully probabilistic, multi-century socioeconomic projections (RFF-SPs) with expert-elicited uncertainty over policy and technology [s:007][s:025]; (2) the FaIR climate model with state-dependent carbon cycle feedback that replicates Earth system model behavior [s:032]; (3) regionally disaggregated, sectoral damage functions covering mortality, agriculture, sea-level rise, and energy costs [s:018][s:020]; and (4) stochastic discounting tied to uncertain economic growth via a Ramsey-like equation with a 2% near-term risk-free rate [s:015]. The model produces 10,000 SC-CO₂ values via Monte Carlo sampling of interrelated uncertainties, yielding a mean of $185 per tCO₂ (5%–95% range: $44–$413) [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Probabilistic socioeconomic projections (RFF-SPs):** Country-level population projections extend UN statistical methods to 2300 with expert panel review; GDP per capita uses a multifactor Bayesian dynamic model reweighted by expert elicitation; emissions distributions for CO₂, CH₄, and N₂O come from formal expert surveys incorporating future policy and technology uncertainty [s:028][s:029][s:031].
2. **Climate system (FaIR v1.6.2):** An emissions-based simple climate model with state-dependent carbon cycle that replicates equilibrium and impulse-response behaviors of sophisticated Earth system models; calibrated with randomly sampled emissions and climate model parameters [s:032].
3. **Sea-level rise (BRICK):** A probabilistic model representing Greenland, Antarctic (including tipping point), glacier, thermal expansion, and land water contributions, calibrated via Bayesian framework to 1850–2017 observations [s:033][s:034].
4. **Sectoral damage functions:** Mortality uses expert meta-analysis of temperature–mortality risk by region, monetized via VSL; agriculture uses crop yield relationships; coastal damages use CIAM optimization across 12,000+ segments; energy costs use GCAM-derived linear temperature–expenditure functions [s:039][s:035][s:037].
5. **Stochastic discounting:** A Ramsey-like framework with ρ = 0.2% and η = 1.24, consistent with a 2% near-term rate reflecting recent real interest rate literature and risk aversion parameters [s:015][s:017].
6. **Monte Carlo propagation:** 10,000 draws sample interrelated socioeconomic, climate, and damage uncertainties, producing a full probability distribution of SC-CO₂ values [s:010].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified two-region example to verify the VSL scaling formula from the paper. The paper states that VSL for country *i* in year *t* scales from the US 2020 baseline VSL of $10.05 million according to the ratio of country GDP per capita to US GDP per capita raised to an income elasticity [s:042][d:toy_check]. We verify the algebraic identity: VSL_{i,t} = VSL_{US,2020}^{base} × (GDP_per_capita_{i,t} / GDP_per_capita_{US,t})^η.

```python
# [d:toy_check]
import numpy as np

# Baseline US VSL in 2020 dollars (from paper)
VSL_US_base = 10.05e6  # $10.05 million

# Toy example: two countries, one income elasticity
gdp_pc_us = 70000.0   # US GDP per capita (toy value)
gdp_pc_i = 25000.0    # Country i GDP per capita (toy value)
eta = 0.5             # income elasticity (toy value)

# Compute VSL for country i
VSL_i = VSL_US_base * (gdp_pc_i / gdp_pc_us) ** eta

# Verify: VSL_i should equal 10.05e6 * (25000/70000)^0.5
expected = 10.05e6 * np.sqrt(25000.0 / 70000.0)
assert np.isclose(VSL_i, expected, rtol=1e-12), f"Mismatch: {VSL_i} vs {expected}"

# Verify monotonicity: richer country => higher VSL
VSL_rich = VSL_US_base * (120000.0 / 70000.0) ** eta
assert VSL_rich > VSL_i > 0, "VSL should increase with income"
print(f"VSL_i = ${VSL_i:,.0f}, VSL_rich = ${VSL_rich:,.0f}")
```

The formula scales the baseline VSL by the income ratio raised to an elasticity parameter, ensuring that wealthier populations have higher willingness-to-pay for mortality risk reduction [s:042][d:toy_check].

## 6. Verification & Where It Breaks
The decomposition in Table 1 shows that updating climate modeling, socioeconomic scenarios, and discounting to a 3% rate (retaining DICE damage functions) raises SC-CO₂ by 34% to $59; adding sectoral damage functions further raises it to $80; switching to the preferred 2% discount rate produces the final $185 [s:019]. Sensitivity tests replacing sectoral damage functions with two aggregate meta-analytic damage functions yield mean values differing by only −18% to +11% [s:018]. The authors acknowledge that additional damage sectors (biodiversity, labour productivity, conflict, migration) and climate tipping elements are not yet included, meaning the $185 estimate is probably conservative [s:022][s:023]. The mortality sector contributes the largest partial SC-CO₂ at $90 per tCO₂, while agriculture contributes $84 but with much wider uncertainty (−$23 to $263) [s:020]. Sea-level rise contributes only $2 on average due to physical inertia and optimal adaptation in CIAM, though future research could improve adaptation characterization [s:021]. The model's reliance on four damage sectors means unquantified damages represent a systematic downward bias [s:022].
