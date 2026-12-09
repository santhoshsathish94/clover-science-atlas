---
schema_version: '2.1'
id: W2781604507
kind: solved_problem
title: Structural Change in a Multisector Model of Growth
year: 2007
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 79cbc74aa3d2e71c355b7d0756abb5c161fad477d49965e0273ebaf52955bb58
one_sentence_insight: Logarithmic utility plus subunit elasticity of substitution
  lets structural change and balanced aggregate growth coexist in a multisector economy.
the_trick: Setting the intertemporal elasticity parameter θ = 1 annihilates the drift
  term (θ − 1)(γ_m − γ̄) in the aggregate consumption dynamics, collapsing the multi-sector
  system into a one-sector Ramsey problem in aggregate consumption and capital. Combined
  with ε < 1, this guarantees that ψ remains constant and aggregate ratios stay balanced
  while employment shares shift persistently across sectors.
counterfactual: Without θ = 1, the weighted average TFP growth rate γ̄ drifts as employment
  shares evolve, making ψ time-varying and destroying balanced aggregate growth. Structural
  change and balanced growth cannot coexist under any other parameterization.
enabling_conditions:
- Elasticity of substitution across final goods ε < 1
- Logarithmic intertemporal utility (θ = 1)
- Identical production functions across sectors differing only in TFP levels
- Static efficiency (equal factor returns across sectors)
problem_structure:
  objects: m sectors with CES-aggregated final goods, sector-specific TFP levels and
    growth rates, labor and capital allocations, relative prices, and employment shares.
  unknown: Conditions on utility and production parameters under which structural
    change (shifting employment shares) and balanced aggregate growth (constant aggregate
    ratios) coexist.
  constraints: Static efficiency requires equal factor returns across sectors; CES
    utility with elasticity ε governs demand reallocation; intertemporal elasticity
    1/θ governs aggregate savings behavior; all sectors share identical production
    function form.
  objective: Derive sufficient conditions on utility and production functions proving
    simultaneous existence of structural change and balanced growth path.
  regime: Continuous-time multisector growth model with heterogeneous TFP growth rates
    and CES demand structure.
  invariants: Aggregate capital-labor ratio k converges to a steady state; aggregate
    consumption-to-output ratio c/y remains constant on the balanced growth path;
    relative price growth equals TFP growth differentials.
failed_attempts:
- approach: Equal TFP growth across all sectors
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Equalizing TFP growth across sectors eliminates structural change
    entirely because relative prices and employment shares never shift, defeating
    the purpose of modeling structural transformation.
  span: s:011
- approach: Unit elasticity of substitution (ε = 1)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: With ε = 1, relative prices stay constant and structural change among
    consumption sectors vanishes, collapsing the model back to a trivial one-sector
    economy with no reallocation.
  span: s:011
- approach: Allowing θ ≠ 1 with heterogeneous TFP growth
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The term (θ − 1)(γ_m − γ̄) in aggregate consumption dynamics is generically
    time-varying because γ̄ drifts as employment shares shift, preventing the aggregate
    capital-labor ratio from converging to a steady state.
  span: s:010
operator_interface:
  requires:
  - N parallel subsystems each characterized by a single scalar growth/decay rate
    γ_i
  - A CES-type aggregator with elasticity ε < 1 across subsystem outputs
  - Intertemporal elasticity of substitution set to unity (θ = 1)
  - Identical production structure across subsystems (differing only in scalar rate)
  produces:
  - A reduced one-dimensional aggregate dynamical system (2 ODEs in aggregate capital
    and consumption) with constant growth rate γ_m
  - Guaranteed coexistence of balanced aggregate growth and persistent intra-system
    structural change
  - Closed-form proportionality between relative employment-share growth and relative
    price growth, scaled by (1 − ε)
  conflicts_with:
  - ε ≥ 1 (structural change vanishes or reverses direction)
  - θ ≠ 1 (weighted average γ̄ drifts, destroying balanced growth)
  - Heterogeneous production structures across subsystems (breaks equal factor-return
    condition)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A parameter-constrained specialization (θ = 1, ε < 1) of a multi-component
    system collapses N coupled subsystem dynamics into a single aggregate dynamical
    system by annihilating a time-varying weighted-average term, while preserving
    internal structural change within the original subsystems.

    '
  before_state: 'N coupled subsystems, each with its own scalar growth rate γ_i, linked
    through a CES aggregator with elasticity ε and intertemporal elasticity 1/θ. The
    aggregate dynamics contain a term (θ − 1)(γ_m − γ̄) where γ̄ = Σ x_i γ_i is a
    time-varying weighted average whose weights depend on evolving relative subsystem
    states.

    '
  obstacle: 'The weighted average γ̄ drifts over time because employment/state shares
    shift as relative subsystem levels evolve, making the aggregate dynamical system
    non-autonomous and preventing convergence to a steady-state growth path. No choice
    of ε alone can eliminate this drift without also eliminating structural change.

    '
  transformation: 'Impose θ = 1 (logarithmic intertemporal utility) to zero out the
    coefficient (θ − 1) multiplying the drifting γ̄, and impose ε < 1 to ensure relative
    state shares evolve proportionally to relative price differentials. The N-dimensional
    system reduces to a 2-dimensional aggregate system in (aggregate capital, aggregate
    consumption) with constant growth rate γ_m—formally identical to a single-component
    Ramsey problem.

    '
  invariant_exploited: 'The algebraic identity (θ − 1)(γ_m − γ̄) = 0 when θ = 1, regardless
    of γ̄''s time-variation. This decouples the aggregate growth rate from the internal
    redistribution dynamics, exploiting the separability between the intertemporal
    elasticity channel and the cross-sectional reallocation channel.

    '
  cost_paid: 'Exact logarithmic intertemporal utility (θ = 1) is required—any deviation
    reintroduces drift. The elasticity must satisfy ε < 1 strictly, ruling out the
    Cobb-Douglas boundary (ε = 1) and gross substitutes (ε > 1). Production functions
    must be identical across subsystems up to a scalar rate, ruling out heterogeneous
    factor intensities.

    '
  preconditions:
  - All subsystems share identical production structure differing only in a scalar
    TFP growth rate γ_i
  - CES aggregator with elasticity ε strictly less than 1
  - Intertemporal elasticity of substitution exactly equal to 1 (log utility)
  - Static efficiency (equal factor returns across subsystems) holds
  failure_modes:
  - θ ≠ 1 causes γ̄ to drift, destroying balanced aggregate growth despite structural
    change
  - ε = 1 freezes relative prices and eliminates structural change entirely
  - ε > 1 reverses the direction of reallocation (fast-growing subsystems gain share)
  - Heterogeneous production structures break the equal factor-return condition, invalidating
    the price-growth identity
sources:
- id: W2781604507
  title: Structural Change in a Multisector Model of Growth
  url: https://doi.org/10.1257/000282807780323460
solves:
- P-structural-change-in-a-multisector-model-of-growth
uses:
- generalized-forecast-error-variance-decomposition
breaks_obstacle:
- time-varying-weighted-average-destroys-aggregate-steady-state
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b91a2b159ea2
  domain_engineer:
    role: eng-03
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 55.08
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When sectors have different TFP growth rates and the elasticity of substitution across final goods is below one, labor gradually shifts toward the slowest-growing sector while aggregate ratios stay perfectly balanced. [s:001]
- **The Trick:** Impose a logarithmic intertemporal utility function (θ = 1) so that the term (θ − 1)(γ_m − γ̄) vanishes, collapsing the multi-sector economy into a one-sector Ramsey problem in aggregate consumption and capital. [s:011]
- **Counterfactual:** Without θ = 1, the weight γ̄ drifts as employment shares shift, making ψ non-constant and destroying balanced aggregate growth—structural change and balanced growth cannot coexist. [s:011]

## 1. What Was the Problem?
Economic growth proceeds at uneven rates across sectors, and labor reallocation toward "stagnant" sectors has been observed empirically for decades. [s:003] The core challenge is to reconcile two simultaneous facts: (a) large, persistent shifts in sectoral employment shares and relative prices, and (b) the apparent constancy of aggregate growth ratios (output, consumption, and capital growing at a common rate). [s:002] Prior explanations invoked either technological differences (unequal TFP growth) or utility-based income-elasticity differences, but no single model demonstrated that structural change and balanced aggregate growth could coexist under weak, standard functional-form assumptions. [s:003] The paper must derive sufficient conditions on utility and production functions that permit both phenomena simultaneously. [s:001]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The difficulty lies in the interaction between structural change and aggregate balance. During structural change, the weight γ̄ (a weighted average of sectoral TFP growth rates) is not constant because the weights x_i depend on each sector's relative TFP level, which evolves over time. [s:011] This means the expression (θ − 1)(γ_m − γ̄) appearing in the aggregate consumption dynamics is generically time-varying, preventing the aggregate capital-labor ratio from converging to a steady state. [s:010] Two obvious fixes—equal TFP growth across all sectors or unit elasticity of substitution—each eliminate structural change entirely, defeating the purpose. [s:011] The bottleneck is finding a condition that keeps ψ constant while allowing relative prices and employment shares to shift. [s:011]

## 3. What Solution Worked
The solution requires two conditions working in tandem. First, set the elasticity of substitution across final goods ε < 1, which makes relative employment shares grow in proportion to relative price changes with a positive factor (1 − ε). [s:007] Second, set θ = 1 (logarithmic intertemporal utility), which forces ψ = 0 and eliminates the drift in γ̄ from the aggregate dynamics. [s:011] Under these conditions, the aggregate economy in (c, k) becomes formally identical to a one-sector Ramsey model with growth rate γ_m, guaranteeing a balanced growth path. [s:011] Meanwhile, within the consumption sector, labor continuously reallocates toward sectors with the lowest TFP growth, and in the limit only the slowest-growing consumption sector retains nontrivial employment. [s:001]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Specify m sectors with identical production functions F^i = A_i F(n_i k_i, n_i) differing only in TFP growth rates γ_i, and a CES utility function with elasticity ε across goods and intertemporal elasticity 1/θ. [s:005]
2. Static efficiency (equal factor returns across sectors) implies k_i = k for all i and relative prices p_i/p_m = A_m/A_i, so relative price growth equals the TFP growth differential. [s:005]
3. Derive employment shares n_i = (x_i/X)(c/y) for consumption sectors, showing that the growth rate of relative employment depends only on (1 − ε)(γ_j − γ_i). [s:006]
4. When ε < 1, sectors with lower γ_i attract growing employment shares, confirming Baumol's prediction of labor flowing to stagnant sectors. [s:009]
5. Write aggregate dynamics as two differential equations in (k, c) where the key term is (θ − 1)(γ_m − γ̄). [s:010]
6. Set θ = 1 to zero out this term, reducing the system to a standard Ramsey structure with growth rate γ_m. [s:011]
7. Verify that under θ = 1 and ε < 1, aggregate balanced growth coexists with ongoing structural change: employment shifts persist while c/y remains constant. [s:011]

## 5. Concrete Walkthrough / Core Equation
Consider a 3-sector economy with ε = 0.5, γ_1 = 0.04, γ_2 = 0.02, γ_3 = 0.06 (sector m), and equal utility weights x_i = 1/3. [d:toy_check] The key identity from equation (15) is: the growth rate of relative employment between sectors i and j equals (1 − ε)(γ_j − γ_i). [d:toy_check] With ε = 0.5, sector 2 (slowest TFP growth) should gain employment share relative to sector 1 at rate (1 − 0.5)(0.04 − 0.02) = 0.01 per unit time. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from the paper
epsilon = 0.5
gamma = np.array([0.04, 0.02, 0.06])  # sectors 1, 2, m

# Equation (15): d(n_i)/n_i - d(n_j)/n_j = (1 - epsilon)*(gamma_j - gamma_i)
# For i=1, j=2:
growth_rate_1_minus_2 = (1 - epsilon) * (gamma[1] - gamma[0])
# Expected: 0.5 * (0.02 - 0.04) = -0.01
assert np.isclose(growth_rate_1_minus_2, -0.01), "Eq (15) failed"

# Equation (16): d(p_i)/p_i - d(p_j)/p_j = gamma_j - gamma_i
# For i=1, j=2:
price_growth_1_minus_2 = gamma[1] - gamma[0]
# Expected: 0.02 - 0.04 = -0.02
assert np.isclose(price_growth_1_minus_2, -0.02), "Eq (16) failed"

# Equation (17): d(n_i)/n_i - d(n_j)/n_j = (1 - epsilon) * [d(p_i)/p_i - d(p_j)/p_j]
# For i=1, j=2:
rhs_eq17 = (1 - epsilon) * price_growth_1_minus_2
# Expected: 0.5 * (-0.02) = -0.01
assert np.isclose(growth_rate_1_minus_2, rhs_eq17), "Eq (17) failed"

# Cross-check: sector 1 vs sector m
growth_rate_1_minus_m = (1 - epsilon) * (gamma[2] - gamma[0])
price_growth_1_minus_m = gamma[2] - gamma[0]
assert np.isclose(growth_rate_1_minus_m, (1 - epsilon) * price_growth_1_minus_m), "Eq (17) sector 1 vs m failed"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model's predictions are verified against empirical facts: nominal consumption shares shift dramatically while real shares remain nearly constant, which the paper reconciles through a small ε. [s:009] The balanced growth path requires θ = 1 exactly; any deviation (θ ≠ 1) destroys the coexistence of structural change and aggregate balance because γ̄ drifts over time. [s:011] The model also breaks down if ε ≥ 1: with ε = 1, relative prices stay constant and structural change among consumption sectors vanishes; with ε > 1, sectors with low TFP growth lose employment rather than gain it. [s:008] In the extension with intermediate goods, the asymptotic result modifies: sectors producing intermediate goods retain a constant employment share ϕ_i β even in the limit, rather than vanishing entirely. [s:016] The framework assumes identical production functions across sectors (differing only in TFP levels), so introducing different capital shares or fixed factors modifies the static efficiency conditions but preserves the proportionality of employment-share growth to relative price changes. [s:020]
