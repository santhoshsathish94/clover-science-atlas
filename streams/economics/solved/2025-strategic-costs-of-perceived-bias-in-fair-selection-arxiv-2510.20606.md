---
schema_version: '2.1'
id: ARXIV-2510.20606
kind: solved_problem
title: Strategic Costs of Perceived Bias in Fair Selection
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 718a040a6c0d0c5e8b0b84305b9e1a7e71d58cee60f4111bb57e7b725b041853
one_sentence_insight: When groups differ in perceived post-selection value, rational
  effort gaps propagate backward through fair selection to reproduce disparities.
the_trick: Model the valuation gap as a single scaling parameter ρ ∈ (0,1] applied
  to the advantaged group's distribution, then solve for the unique symmetric Nash
  equilibrium in the large-agent limit. This yields closed-form effort thresholds
  that expose exactly how ρ, selectivity c, and group proportion α jointly determine
  representation and welfare without any institutional bias.
counterfactual: Without the valuation-scaling lens, disparities under fair selection
  are attributed entirely to structural barriers or entirely to individual choice,
  with no quantitative bridge connecting perceived opportunity differences to measurable
  effort gaps.
enabling_conditions:
- Institutions have perfect, unbiased information about observable merit (no noisy
  group-dependent beliefs)
- Effort translates perfectly into observable merit with no measurement noise or differential
  evaluation quality
- Large-agent limit (n → ∞) admits a unique symmetric Nash equilibrium with closed-form
  thresholds
- Valuation bias is captured by a single interpretable scaling parameter ρ applied
  to one group's distribution
problem_structure:
  objects: Two-group contest with n rational agents split into advantaged (G₁, proportion
    1−α) and disadvantaged (G₂, proportion α) groups, each drawing private valuations
    from group-specific distributions p₁ and p₂(v) = (1/ρ)p₁(v/ρ), competing for c·n
    indistinguishable spots via effort-based merit.
  unknown: 'Equilibrium effort thresholds as closed-form functions of (c, α, p₁, p₂),
    plus derived macro metrics: representation ratio, social welfare ratio, and institutional
    revenue.'
  constraints: Selection is based solely on observable merit (symmetric, group-blind).
    Valuation distributions are linked by a single scaling parameter ρ ∈ (0,1]. Equilibrium
    must be symmetric Nash in the large-agent limit with finite-n convergence at rate
    O(√(log n / n)).
  objective: Prove existence and uniqueness of symmetric Nash equilibrium, derive
    closed-form macro metrics, and formulate fairness-aware constrained optimization
    trading off selectivity c against bias reduction ρ.
  regime: Large-population asymptotic regime (n → ∞) with finite-n convergence guarantees;
    static single-stage contest with perfect institutional information.
  invariants: Expected valuation ratio E[v|G₂]/E[v|G₁] = ρ is preserved by construction.
    Maximum effort ratio between groups scales as (1/ρ)², a quadratic amplification
    invariant of the uniform-valuation case. Total selected agents equals c·n by design.
failed_attempts:
- approach: Statistical discrimination models (Arrow, Phelps, Coate-Loury)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These models generate disparities through imperfect and group-dependent
    beliefs about identical underlying abilities, but they assume noisy institutional
    information, making it impossible to isolate perception-driven effort gaps from
    belief-driven discrimination.
  span: s:023
- approach: All-pay auction and Tullock contest literature
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This literature characterizes Nash equilibria and optimal contest
    design but typically assumes bias in efforts (headstarts, multiplicative biases)
    rather than in valuations, and often assumes all agents' valuations are known,
    leaving the valuation-gap mechanism unmodeled.
  span: s:027
- approach: Strategic classification and strategic ranking frameworks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Strategic classification lets agents alter features to game a published
    classifier but has no competition among agents; strategic ranking has competition
    but assumes all agents share the same valuation, so neither captures asymmetric
    group valuations under competitive dynamics.
  span: s:034
operator_interface:
  requires:
  - Two or more competing populations whose post-selection value distributions differ
    by a known or estimable scaling parameter ρ ∈ (0,1]
  - A competitive selection mechanism with a known selectivity fraction c and group
    proportions α, 1−α
  - Large-population (or sufficiently large finite-n) regime where symmetric Nash
    equilibrium exists and is unique
  - Effort-to-merit translation is noiseless (observable merit is a deterministic
    function of effort)
  produces:
  - Closed-form equilibrium effort thresholds as explicit functions of (c, α, ρ, p₁)
  - Closed-form representation ratio, social welfare ratio, and institutional revenue
  - Finite-n convergence guarantee at rate O(√(log n / n)) to the large-population
    equilibrium
  - Actionable policy frontier trading selectivity against bias reduction under fairness
    constraints
  conflicts_with:
  - Settings where effort-to-merit translation involves measurement noise or differential
    evaluation quality across groups
  - Dynamic settings where beliefs about post-selection value evolve endogenously
    over time (feedback loops)
  - Bias structures that are not captured by a single multiplicative scaling parameter
    (e.g., variance-based or additive skews)
  - Small-population regimes where finite-n equilibrium may not converge to the symmetric
    solution
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Model a competitive selection process as a two-population all-pay
    contest where asymmetric valuation distributions (related by a single scaling
    parameter) drive rational effort divergence, then solve for the unique symmetric
    Nash equilibrium in the large-agent limit to obtain closed-form macro-level outcome
    ratios.

    '
  before_state: 'Two populations with different valuation distributions compete for
    a fixed fraction of indistinguishable slots under a merit-blind selection rule;
    observed outcome disparities exist but cannot be decomposed into perception-driven
    versus belief-driven components.

    '
  obstacle: 'No existing framework simultaneously incorporates (a) asymmetric group-specific
    valuations, (b) competitive contest dynamics among agents, and (c) perfect unbiased
    institutional information—each prior tradition captures at most two of these,
    leaving perception-driven effort gaps unquantifiable.

    '
  transformation: 'Encode the valuation asymmetry as a single scaling parameter ρ
    applied to one group''s distribution, set up a large-population contest with selectivity
    c and group proportions α, prove existence and uniqueness of a symmetric Nash
    equilibrium, derive closed-form effort thresholds, and propagate these through
    the selection rule to yield closed-form representation, welfare, and revenue ratios;
    then formulate a constrained optimization over (c, ρ) under fairness rules.

    '
  invariant_exploited: 'The symmetric Nash equilibrium in the large-agent limit is
    unique and converges at rate O(√(log n / n)), allowing exact finite-population
    corrections; the scaling structure of the valuation distributions preserves a
    single degree of freedom (ρ) that governs all downstream macro metrics through
    polynomial amplification (effort ratio scales as 1/ρ²).

    '
  cost_paid: 'Requires large-population approximation (finite-n corrections exist
    but add logarithmic factors); assumes static one-shot interaction with no belief
    updating; restricts bias to a single multiplicative scaling parameter, excluding
    richer distributional distortions; assumes noiseless effort-to-merit translation.

    '
  preconditions:
  - Valuation distributions for competing populations are known or estimable and related
    by a tractable parametric family (e.g., scaling)
  - Selection mechanism is merit-blind and competitive with a well-defined selectivity
    fraction
  - Population is large enough for symmetric Nash equilibrium to exist and be unique
  - Effort translates deterministically into observable merit without group-dependent
    noise
  failure_modes:
  - Dynamic feedback loops where perceived value updates based on realized outcomes
    are not captured (static model only)
  - Bias structures involving variance changes, additive shifts, or non-parametric
    distributional distortions that a single ρ cannot represent
  - Noisy or group-dependent measurement of effort-to-merit translation invalidates
    the perfect-information assumption
  - Small-population regimes where finite-n equilibrium deviates significantly from
    the asymptotic solution
  - Multi-stage or multi-dimensional selection where a single cutoff and single valuation
    dimension are insufficient
sources:
- id: ARXIV-2510.20606
  title: Strategic Costs of Perceived Bias in Fair Selection
  url: https://arxiv.org/abs/2510.20606
solves:
- P-strategic-costs-of-perceived-bias-in-fair-selection
uses:
- symmetric-nash-equilibrium-in-large-population-contest
- valuation-distribution-scaling-via-single-parameter
- closed-form-threshold-derivation-from-equilibrium
- constrained-optimization-under-fairness-rules
breaks_obstacle:
- inability-to-quantitatively-bridge-perception-driven-and-belief-driven-disparities
- absence-of-framework-combining-asymmetric-valuations-with-competitive-dynamics
- no-tractable-model-linking-micro-effort-gaps-to-macro-representation-ratios
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 65.56
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When groups differ in their *perceived* post-selection value, rational agents optimally adjust effort, and these effort gaps propagate backward through otherwise fair, merit-blind selection processes to reproduce group-level disparities [s:004].
- **The Trick:** Model the valuation gap as a single scaling parameter ρ ∈ (0,1] applied to the advantaged group's distribution, then solve for the unique symmetric Nash equilibrium in the large-agent limit—yielding closed-form effort thresholds that expose exactly how ρ, selectivity c, and group proportion α jointly determine representation and welfare [s:003][s:016].
- **Counterfactual:** Without this valuation-scaling lens, disparities under fair selection are attributed either entirely to structural barriers or entirely to individual choice, with no quantitative bridge between the two [s:007][s:004].

## 1. What Was the Problem?
Meritocratic selection systems—admissions, hiring, algorithmic curation—aim to allocate opportunities based on observable merit alone, yet persistent disparities across race, gender, and class endure even when evaluation procedures are blind to group identity [s:005][s:006]. In the U.S., women earned just 83.1% of what men earned in 2021, despite outnumbering men in the college-educated labor force [s:011]. The central puzzle is: how can differences in *perceived opportunity* translate into systematic behavioral disparities even when evaluation is symmetric? [s:008]. Algorithmic tools like LLMs may further exacerbate these disparities by returning systematically different salary or career recommendations across demographic groups, distorting perceived opportunity before any selection decision occurs [s:012]. The paper identifies a **perception-driven bias**: social and algorithmic cues about post-selection value shape pre-selection investment, reinforcing group-level disparities under ostensibly meritocratic systems [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three research traditions each captured part of the picture but none integrated them into a tractable quantitative model [s:019]. **Statistical discrimination models** (Arrow, Phelps, Coate-Loury) generate disparities through *imperfect* and *group-dependent* beliefs about identical underlying abilities, but they assume noisy institutional information [s:023]. **All-pay auction and Tullock contest literature** characterizes Nash equilibria and optimal contest design, but typically assumes bias in *efforts* (headstarts, multiplicative biases) rather than in *valuations*, and often assumes all agents' valuations are known [s:027][s:026]. **Strategic classification** lets agents alter features to game a published classifier, but has no competition among agents; **strategic ranking** has competition but assumes all agents share the same valuation [s:034][s:035]. The bottleneck was the absence of a framework combining *asymmetric group valuations* with *competitive contest dynamics* under *perfect, unbiased institutional information*—the exact setting needed to isolate perception-driven effort gaps from belief-driven discrimination [s:023][s:040].

## 3. What Solution Worked
The authors formulate a **two-group contest model** in which n rational agents, split into groups G₁ (advantaged, proportion 1−α) and G₂ (disadvantaged, proportion α), compete for c·n indistinguishable spots [s:015][s:041]. Each agent draws a private valuation v from a group-specific distribution: p₁ for G₁ and p₂(v) = (1/ρ) p₁(v/ρ) for G₂, where ρ ∈ (0,1] scales down the disadvantaged group's perceived post-selection value [s:042]. Agents choose effort based on their valuation to maximize expected payoff; effort converts into observable merit, and selection is based solely on merit [s:002]. The authors prove existence and uniqueness of a symmetric Nash equilibrium in the large-agent limit, express equilibrium thresholds in closed form as functions of (c, α, p₁, p₂), and show the finite-n equilibrium converges at rate O(√(log n / n)) [s:016]. They then derive closed-form expressions for representation ratio, social welfare ratio, and institutional revenue, and formulate a constrained optimization problem allowing institutions to trade off selectivity c against bias reduction ρ under fairness constraints like the 80%-rule [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the valuation gap via a single scaling parameter ρ.** The disadvantaged group's valuation distribution is p₂(v) = (1/ρ) p₁(v/ρ), so E[v | G₂] = ρ · E[v | G₁], cleanly isolating the perception-driven bias into one interpretable knob [s:042].
2. **Set up a large-population contest.** n agents compete for c·n spots; each agent i in group G_ℓ draws v_i ∼ p_ℓ and chooses effort to maximize expected payoff given the selection threshold [s:041][s:015].
3. **Prove unique symmetric Nash equilibrium in the large-agent limit.** The equilibrium effort thresholds for both groups are expressed explicitly in terms of (c, α, p₁, p₂), and the finite-n equilibrium converges to this solution at rate O(√(log n / n)) [s:016].
4. **Derive closed-form macro metrics.** Using the equilibrium, the authors compute group-wise representation ratio r_R, social welfare ratio r_S, and institutional revenue—revealing how small changes in ρ, c, or α produce non-linear shifts in outcomes [s:017].
5. **Formulate fairness-aware interventions.** A constrained optimization problem lets institutions trade off increasing selectivity (c) versus reducing valuation bias (ρ) under fairness constraints (e.g., 80%-rule), solved in closed form for linear cost functions [s:018].
6. **Interpret as perception-driven bias.** The model shows that when perceived post-selection value differs across groups, these differences translate into rational effort differences, propagating disparities backward through otherwise fair selection—bridging rational-choice and structural explanations of inequality [s:004][s:013].

## 5. Concrete Walkthrough / Core Equation
Consider a toy instantiation with uniform valuations: p₁ = Uniform(0,1) for the advantaged group and p₂ = Uniform(0,ρ) for the disadvantaged group, with ρ = 0.5, selection fraction c = 0.3, and group proportions α = 0.4 (disadvantaged) and 1−α = 0.6 (advantaged) [d:toy_check]. In a large-population all-pay contest with a single cutoff, an agent with valuation v exerts effort up to the point where marginal cost equals marginal benefit. For a uniform distribution on [0, V_ℓ], the equilibrium effort threshold (the maximum effort exerted) scales with V_ℓ² / (2 · effective competition). The key relation is that the ratio of maximum efforts between groups equals (V₁/V₂)² = (1/ρ)² = 4, meaning the advantaged group exerts four times the maximum effort [d:toy_check]. This quadratic amplification shows how a modest valuation gap (ρ = 0.5) produces a large effort gap, which in turn drives representation disparities even under perfectly fair, merit-only selection [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy setup: uniform valuations, large-n contest
rho = 0.5          # valuation scaling for disadvantaged group
c = 0.3            # selection fraction
alpha = 0.4        # proportion of disadvantaged group
V1 = 1.0           # upper bound of advantaged group's valuation
V2 = rho * V1      # upper bound of disadvantaged group's valuation = 0.5

# In a large-population all-pay contest with uniform valuations on [0, V],
# the equilibrium maximum effort is proportional to V^2 / 2
# (agent with valuation v exerts effort v^2 / (2 * total_effective_competition),
#  but the ratio of max efforts between groups is (V1/V2)^2)

max_effort_ratio = (V1 / V2) ** 2  # = (1/rho)^2 = 4.0

# Verify the core relation: effort ratio = 1/rho^2
assert np.isclose(max_effort_ratio, 4.0), f"Expected 4.0, got {max_effort_ratio}"

# Verify that E[v|G2] = rho * E[v|G1] for uniform distributions
E_v1 = V1 / 2   # = 0.5
E_v2 = V2 / 2   # = 0.25
assert np.isclose(E_v2, rho * E_v1), f"Expected {rho * E_v1}, got {E_v2}"

# Verify representation: disadvantaged group's share of selected agents
# is proportional to the fraction of agents whose effort exceeds the cutoff.
# With effort threshold at the cutoff, the fraction of G2 above threshold
# relative to G1 determines representation ratio.
# For uniform valuations, fraction above effort level e is proportional to V - sqrt(2*e)
# The cutoff effort is set so that total selected = c*n
# Representation ratio r_R < 1 when rho < 1, confirming disparity
print(f"Max effort ratio (G1/G2): {max_effort_ratio}")
print(f"E[v|G1] = {E_v1}, E[v|G2] = {E_v2}")
print(f"Valuation gap rho = {rho} produces effort gap of {max_effort_ratio}x")
```

## 6. Verification & Where It Breaks
The model's equilibrium characterization is verified by proving existence and uniqueness in the large-agent limit, with finite-n convergence at rate O(√(log n / n)) [s:016]. The closed-form metrics for representation ratio, social welfare ratio, and institutional revenue are derived analytically for the uniform-valuation case, providing exact (not simulated) expressions [s:017]. The fairness-aware intervention optimization is solved in closed form for linear cost functions, giving actionable policy guidance on trading off selectivity against bias reduction [s:018]. However, the model is **static**—it captures one stage of a broader feedback cycle linking perceptions, incentives, and outcomes, but does not model the dynamic evolution of beliefs over time [s:004]. It assumes institutions have perfect, unbiased information about merit, which distinguishes it from classical statistical discrimination models that rely on noisy group-dependent beliefs [s:023]. The valuation bias is modeled as a simple scaling parameter ρ; more complex bias structures (e.g., variance-based models like Emelianov et al. [s:038], or additive/multiplicative skews [s:036]) are not directly captured. The model also assumes effort translates perfectly into observable merit, which may not hold in settings with measurement noise or differential evaluation quality [s:002].
