---
schema_version: '2.1'
id: ARXIV-2512.19405
kind: solved_problem
title: 'Three Tiers and Thresholds: Incentives in Private Market Investing'
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 45af42af8f92b0f7b615ad1e39c11b064b41a4851f6e35be03021b0cf6afd63a
one_sentence_insight: A three-tier contract paying only on aligned recommendation–outcome
  pairs suffices to induce costly due diligence and truthful reporting, collapsing
  to a simple threshold rule under symmetry and MLRP.
the_trick: Fix a target accuracy γ* and solve a linear program for the cheapest contract
  inducing that accuracy, then optimize over γ* to find the profit-maximizing level.
  This separates "how to buy accuracy at minimum cost" from "how much accuracy is
  worth buying." The LP's extreme-point structure guarantees that strictly positive
  rewards need only occupy a few outcome–report cells, yielding a three-tier contract
  with payments in {0, r₁, r₂}.
counterfactual: Without MLRP, threshold contracts are suboptimal; optimal payments
  may require non-monotonic, non-threshold structures to preserve both effort and
  truthfulness incentives simultaneously. Without the two-step decomposition, the
  principal faces a joint optimization over contract payments and accuracy levels
  that resists clean characterization.
enabling_conditions:
- Convex effort cost function c(γ)
- Finite return support
- Observability of outcomes for declined investments
- Symmetric distributions satisfying MLRP (for threshold simplification)
problem_structure:
  objects: A principal choosing a payment schedule r(report, realized_return) ∈ {0,
    r₁, r₂}; an agent exerting costly information-gathering effort to produce a binary
    signal of accuracy γ; a risky asset with finite-support return v drawn from state-dependent
    distributions F_l and F_h; a safe asset with known return 1.
  unknown: The profit-maximizing contract (payment levels and their placement on report–outcome
    cells) and the induced signal accuracy γ*.
  constraints: Agent effort cost c(γ) is convex; agent derives no intrinsic utility
    from effort; agent's signal is private; outcomes of declined investments are observable;
    contract must satisfy both effort incentive compatibility (T'(γ*;r) = c'(γ*))
    and reporting incentive compatibility (no profitable misreport).
  objective: Maximize the principal's expected profit net of payments, V(γ*) − T(γ*;r),
    over both the accuracy target γ* and the contract structure r.
  regime: Finite return support with two states; general (non-symmetric, non-MLRP)
    distributions for the three-tier sufficiency result; symmetric MLRP distributions
    for the threshold simplification.
  invariants: The three-tier payment structure {0, r₁, r₂} is sufficient regardless
    of distributional symmetry; the decomposition into accuracy-minimization LP followed
    by accuracy selection is always valid; under MLRP, tail outcomes are most diagnostic
    of the corresponding state.
failed_attempts:
- approach: Scoring rules and elicitation mechanisms maximizing forecast accuracy
    under an ex post budget constraint
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior elicitation work focused on maximizing forecast accuracy subject
    to a budget constraint rather than maximizing the principal's expected profit
    net of payments, so it ignored the critical trade-off that higher accuracy increases
    expected commission payments and may reduce net profit.
  span: s:008
- approach: Classical managerial incentive models with unobservable effort
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Classical models did not address the joint problem of inducing both
    information acquisition and truthful reporting in settings where outcomes of declined
    investments are observable, leaving a critical incentive gap because the principal
    could not reward prudent pass decisions.
  span: s:009
operator_interface:
  requires:
  - A principal-agent pair with a binary (or finite) action space and a finite-support
    outcome distribution
  - Convex effort cost function c(γ) with well-defined marginal cost c'(γ)
  - Outcome observability for both accepted and declined actions (or negligible loss
    from relaxing this)
  - '{''For threshold simplification'': ''symmetric state priors and MLRP-ordered
    outcome distributions''}'
  produces:
  - A three-tier payment contract (payments in {0, r₁, r₂}) sufficient for joint effort
    and truthfulness incentives
  - Under MLRP + symmetry, a threshold contract paying only on aligned extreme outcomes
  - A calibrated target accuracy γ* maximizing net value (gross value minus expected
    payment)
  conflicts_with:
  - When MLRP fails, threshold contracts are suboptimal and non-monotonic payment
    structures may be required
  - When outcome observability for declined actions is absent, the prudent-pass incentive
    gap cannot be closed by this contract class
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Decompose a joint incentive-design problem into (1) a linear program
    that finds the sparsest payment structure achieving a fixed target performance
    level, then (2) an outer optimization over the target level itself, exploiting
    extreme-point sparsity of the LP to reduce the contract to a small number of non-zero
    payment tiers.

    '
  before_state: 'A principal must induce an agent to both exert costly unobservable
    effort and truthfully report a private signal, with payments contingent on observable
    outcomes and reports, but no prior structure on which outcome–report cells should
    carry non-zero rewards.

    '
  obstacle: 'Two simultaneous incentive constraints (effort provision and truthful
    reporting) interact through a shared payment schedule; naively maximizing forecast
    accuracy ignores that higher accuracy inflates expected payments, and classical
    single-constraint models cannot exploit outcome observability for both accepted
    and rejected actions.

    '
  transformation: 'Fix a target accuracy γ*, solve a linear program over the payment
    simplex to find the cheapest contract inducing γ* (the LP''s extreme-point structure
    guarantees at most three non-zero payment tiers), then optimize γ* to maximize
    net value, balancing marginal accuracy value against marginal payment cost.

    '
  invariant_exploited: 'Linear-programming extreme-point sparsity (optimal solutions
    lie on vertices, so strictly positive payments concentrate on few cells); under
    MLRP and symmetry, likelihood-ratio monotonicity concentrates diagnostic power
    in distribution tails, collapsing the three-tier contract to a two-threshold form.

    '
  cost_paid: 'The principal must solve an inner LP for each candidate target accuracy
    and then optimize over the target, incurring a two-level optimization cost; the
    threshold simplification is lost when MLRP or symmetry fails, requiring full three-tier
    (or richer) contract search.

    '
  preconditions:
  - Finite outcome support with known (or estimable) conditional distributions under
    each state
  - Convex, differentiable effort cost function with well-defined marginal cost
  - Binary action space (accept/reject) with observable outcomes in both branches
  - For threshold collapse: symmetric priors and MLRP-ordered likelihood ratios
  failure_modes:
  - When MLRP is violated, optimal payments may be non-monotonic and non-threshold,
    invalidating the simple tail-payment structure
  - When effort cost is non-convex or has flat regions, the first-order condition
    T'(γ*;r) = c'(γ*) may have multiple or no solutions
  - When outcomes of declined actions are unobservable, the prudent-pass incentive
    is lost and the three-tier sufficiency result does not apply
  - Raising rewards uniformly does not monotonically improve principal payoff because
    higher accuracy increases expected payments faster than gross value in some regimes
sources:
- id: ARXIV-2512.19405
  title: 'Three Tiers and Thresholds: Incentives in Private Market Investing'
  url: https://arxiv.org/abs/2512.19405
solves:
- P-three-tiers-and-thresholds-incentives-in-private-market-
uses:
- linear-programming-extreme-point-sparsification
- monotone-likelihood-ratio-tail-concentration
- marginal-value-cost-optimization-over-target-parameter
breaks_obstacle:
- joint-unobservable-effort-and-private-information-incentive-gap
- ex-post-budget-constrained-accuracy-maximization-misalignment
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.74
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In private market investing, a principal can induce costly due diligence and truthful reporting with a three-tier contract paying only on aligned recommendation–outcome pairs, and under symmetry with MLRP this collapses to a simple threshold contract [s:001].
- **The Trick:** Fix a target accuracy γ*, solve a linear program for the cheapest contract inducing that accuracy, then optimize over γ*—separating "how to buy accuracy at minimum cost" from "how much accuracy is worth buying" [s:028].
- **Counterfactual:** Without MLRP, threshold contracts are suboptimal; optimal payments may require non-monotonic, non-threshold structures to preserve both effort and truthfulness incentives [s:039].

## 1. What Was the Problem?
A principal (senior partner or investment committee) must incentivize a junior professional to exert costly due diligence effort and truthfully report a private signal about whether to invest [s:012]. Two frictions coexist: the agent's information-gathering effort is unobservable, and her signal about the investment's potential return is private [s:003]. The principal faces a binary choice between a safe asset yielding return 1 and a risky asset whose return depends on an unobserved state [s:013]. The agent can acquire a binary signal with accuracy γ at convex cost c(γ), but derives no intrinsic utility from doing so [s:014]. The central design question is how to structure contracts that align incentives while balancing costs [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on elicitation and scoring rules focused on maximizing forecast accuracy subject to an ex post budget constraint, not on maximizing the principal's expected profit net of payments [s:008]. This distinction matters: the profit-maximizing contract may deliberately avoid inducing the most precise signal because higher accuracy increases expected commission payments [s:008]. Classical managerial incentive models with unobservable effort did not address the joint problem of inducing both information acquisition and truthful reporting in a setting where outcomes of declined investments are observable [s:009]. Without exploiting outcome observability for declined deals, the principal cannot reward prudent pass decisions, leaving a critical incentive gap [s:003].

## 3. What Solution Worked
The paper characterizes profit-maximizing contracts in a general principal-agent framework with convex effort costs and finite return support, without requiring symmetry or MLRP [s:004]. The key result is that a three-tier contract—payments in {0, r₁, r₂} contingent on the agent's recommendation and realized return—is sufficient for optimality [s:026]. Under additional structure (symmetric distributions satisfying MLRP), the optimal contract simplifies further to a threshold contract that pays only when the recommendation aligns with an extreme realized return [s:034]. The proof proceeds by first solving a payment-minimization linear program for each target accuracy, then selecting the accuracy that maximizes net value [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The principal fixes a target accuracy γ* > 1/2 and solves a linear program to find the cheapest contract inducing that accuracy, separating the "buy accuracy" problem from the "how much to buy" problem [s:028].
2. The LP's extreme-point structure ensures strictly positive rewards need only be placed on a few outcome–report cells, yielding a three-tier contract with payments in {0, r₁, r₂} [s:030].
3. Two forces shape the contract: effort incentives require expected pay to be sensitive to correct reporting (T'(γ*;r) = c'(γ*)), and reporting incentives require a second payoff region on the opposite alignment to deter misreporting [s:029].
4. Under symmetry and MLRP, higher returns are most diagnostic of state h and lower returns of state l, so paying only in these tails maximizes incentive power per dollar spent [s:036].
5. The principal then selects γ* to maximize net value V(γ*) − T(γ*;r), balancing the marginal value of accuracy against its cost [s:038].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We instantiate the numerical example from the paper: two states with equal priors p = 1/2, finite support v ∈ {0, 1, 2}, and distributions F_l = (3/5, 1/5, 1/5), F_h = (1/5, 1/5, 3/5) [s:041]. The means are μ_l = 0.6 < 1 and μ_h = 1.4 > 1 [s:042]. We verify that MLRP holds (the likelihood ratio f_h(v)/f_l(v) is weakly increasing in v) and compute the threshold contract structure.

```python
# [d:toy_check]
import numpy as np

# Distributions from [s:041]
f_l = np.array([3/5, 1/5, 1/5])
f_h = np.array([1/5, 1/5, 3/5])
v = np.array([0, 1, 2])

# Verify MLRP: likelihood ratio f_h/f_l is weakly increasing
lr = f_h / f_l  # [1/3, 1, 3]
assert np.all(np.diff(lr) >= 0), "MLRP violated"

# Verify means
mu_l = np.dot(v, f_l)  # 0*3/5 + 1*1/5 + 2*1/5 = 0.6
mu_h = np.dot(v, f_h)  # 0*1/5 + 1*1/5 + 2*3/5 = 1.4
assert abs(mu_l - 0.6) < 1e-10
assert abs(mu_h - 1.4) < 1e-10

# Under threshold contract: pay r* if (signal_h and v >= v_bar) or (signal_l and v <= v_under)
# With symmetric distributions, thresholds are symmetric around v_hat = 1
# Check: v=2 is most diagnostic of h, v=0 most diagnostic of l
assert lr[2] > lr[0], "Upper tail should favor h"
assert lr[0] < lr[1], "Lower tail should favor l"
```

## 6. Verification & Where It Breaks
The three-tier sufficiency result holds under convex effort costs and finite return support without requiring symmetry or MLRP [s:026]. However, the threshold simplification critically depends on both symmetry (p = 1/2 and symmetric distributions around a center) and MLRP [s:034]. When MLRP fails, optimal contracts can require genuinely non-threshold, possibly non-monotonic payment structures to preserve effort and reporting incentives [s:039]. The observability assumption—that outcomes of declined investments can be observed ex post—can be relaxed with negligible profit loss for the principal [s:003]. Raising rewards does not always improve the principal's payoff because higher accuracy avoids mistakes but also increases expected payments, so the optimal contract must carefully calibrate the marginal value of accuracy against its cost [s:038].
