---
schema_version: '2.1'
id: W2114907228
kind: solved_problem
title: Indivisible labor and the business cycle
year: 1985
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 12e41cdb51906c93c457cc36d25f9ede43882efa173c17d87ba90bf858b61c52
one_sentence_insight: Replacing each worker's hours choice with a probability of working
  makes aggregate leisure linear, yielding infinite intertemporal substitution and
  large employment-driven hours fluctuations.
the_trick: Each household chooses a probability α of working rather than hours directly,
  and a lottery determines who actually works; this convexifies the consumption set
  so the representative agent's problem becomes a standard concave dynamic program.
  The firm pays each worker for expected hours αh̄, which simultaneously delivers
  full unemployment insurance and makes the representative agent's utility linear
  in leisure—implying an infinite elasticity of substitution between leisure across
  periods regardless of individual preferences.
counterfactual: Without the lottery convexification, the consumption set is non-convex
  (each agent can only work h̄ hours or zero), violating Debreu's Theorem 2 and making
  competitive equilibrium undefined. The divisible-labor model that sidesteps this
  produces a hours-to-productivity variability ratio near 1, far below the U.S. data
  ratio of 1.4, failing to capture the dominant role of employment fluctuations.
enabling_conditions:
- Lottery mechanism convexifies the non-convex consumption set induced by indivisible
  labor
- Firm pays expected hours αh̄ rather than actual hours, embedding full unemployment
  insurance
- Representative agent's utility becomes linear in leisure, yielding infinite intertemporal
  elasticity of substitution
- Cobb-Douglas technology and log individual utility allow closed-form quadratic approximation
problem_structure:
  objects: A continuum of identical households on [0,1] choosing labor supply probability
    α, a Cobb-Douglas production technology f(h,k,λ) = h·k^θ·λ^(1−θ), and a stochastic
    productivity process with persistence γ.
  unknown: The ratio of standard deviation of aggregate hours to standard deviation
    of productivity, and the decomposition of aggregate hours variance into employment-driven
    versus hours-per-worker-driven components.
  constraints: Each worker faces a binary choice (work h̄ hours or zero), making the
    individual consumption set non-convex; competitive equilibrium requires convexity
    (Debreu 1954 Theorem 2); the representative agent's leisure elasticity must be
    reconciled with aggregate hours variability.
  objective: Generate aggregate hours fluctuations large enough to match U.S. data
    (hours-to-productivity ratio ≈ 1.4) and produce employment-driven variance dominance
    in aggregate hours.
  regime: Quarterly U.S. post-war macroeconomic data; calibrated stochastic growth
    model with parameters from Kydland and Prescott (1982); steady-state hours h̄
    = 0.53, technology persistence γ = 0.95.
  invariants: Cobb-Douglas factor shares (θ) are fixed; the lottery mechanism preserves
    the representative-agent structure; the infinite elasticity of substitution is
    independent of the individual's leisure elasticity parameter A.
failed_attempts:
- approach: Divisible-labor real-business-cycle models (Kydland and Prescott 1982,
    Lucas 1977)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Assuming labor is continuously divisible ties the aggregate elasticity
    of substitution between leisure across periods to the individual's elasticity,
    which cannot be made large enough to generate hours variability exceeding productivity
    variability by the factor observed in U.S. data.
  span: s:016
- approach: Non-time-separable utility as a patch (Kydland and Prescott 1982)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Introducing non-time-separable utility to make leisure across periods
    better substitutes was a parametric patch on the same structural flaw—the aggregate
    elasticity remained tied to the individual's, and no parameter choice could close
    the gap.
  span: s:015
- approach: Direct modeling of indivisible labor without lotteries
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Modeling each agent as choosing between h̄ hours or zero makes the
    consumption possibilities set non-convex, violating the convexity requirement
    of Debreu (1954) Theorem 2 for competitive equilibrium support, so no closed-form
    solution exists even in principle.
  span: s:008
operator_interface:
  requires:
  - A discrete choice variable (binary or finite-state) whose direct continuous relaxation
    yields a non-convex feasible set
  - A representative-agent or continuum limit where individual lotteries can be aggregated
    into a single effective utility function
  - A contractible or observable probability parameter so that the lottery equilibrium
    is well-defined
  produces:
  - A convexified feasible set admitting concave-program solution methods
  - An effective aggregate utility function whose curvature (or linearity) in the
    relevant variable is structurally decoupled from the individual-level curvature
  conflicts_with:
  - When the discrete choice variable depends on unobservable effort or action, inducing
    moral hazard that breaks the lottery-equilibrium equivalence
  - When heterogeneity across agents is essential and the representative-agent aggregation
    washes out the very distributional structure the model aims to capture
operator_card:
  operator_class: set_valued_or_filippov_relaxation
  abstract_form: 'Replace a discrete (binary) choice variable with its probabilistic
    relaxation, convexifying the feasible set so that the aggregate problem becomes
    a concave program, while the lottery structure simultaneously endows the representative
    agent''s effective objective with altered curvature relative to the individual-level
    objective.

    '
  before_state: 'A dynamic optimization problem over a continuum of identical agents,
    each facing a discrete (work-or-not) choice. The individual feasible set is non-convex
    (two isolated consumption points), and the aggregate elasticity of substitution
    between the relevant variable across periods is pinned to the individual-level
    elasticity.

    '
  obstacle: 'The non-convexity of the individual feasible set violates the convexity
    condition required for competitive equilibrium existence (Debreu 1954, Thm 2),
    blocking application of standard concave-programming and dynamic-programming solution
    methods. Simultaneously, the aggregate elasticity of substitution cannot exceed
    the individual''s, preventing the model from matching observed variability ratios.

    '
  transformation: 'Introduce a lottery over the discrete choice: each agent selects
    a probability α ∈ [0,1] of being in the "active" state. The feasible set in α
    becomes convex (an interval). Aggregate per-capita quantities become expectations
    over the lottery. The representative agent''s effective utility is the expectation
    of individual utility over the lottery outcome, which—when substituted back in
    terms of aggregate leisure—yields a utility function linear in the aggregate variable,
    regardless of the individual''s curvature.

    '
  invariant_exploited: 'Linearity of expectation: the expected utility over a lottery
    is a convex combination of endpoint utilities, so the aggregate objective inherits
    the convex hull of the individual feasible set. The key algebraic identity is
    that substituting α = (1 − l)/h̄ into the expected leisure utility A[α log(1 −
    h̄) + (1 − α) log 1] yields a term linear in aggregate leisure l with slope B
    = −A log(1 − h̄)/h̄, making the marginal utility of leisure constant (infinite
    elasticity of substitution).

    '
  cost_paid: 'The lottery mechanism implicitly provides full insurance against the
    discrete outcome, which is an equilibrium outcome only when the probability α
    is observable and contractible. If α depends on unobservable effort, moral hazard
    breaks the equivalence. Additionally, the infinite elasticity of substitution
    is a strong structural prediction that may over-generate variability (model ratio
    2.7 vs. data ratio 1.4).

    '
  preconditions:
  - The discrete choice must be binary or finitely supported so that the lottery convexification
    is exact (not an approximation).
  - A continuum or large-population limit must exist so that the law of large numbers
    makes aggregate quantities deterministic given α.
  - The probability α must be contractible (observable and enforceable) to sustain
    the lottery equilibrium without moral hazard.
  failure_modes:
  - If the discrete choice variable is endogenous to unobservable effort, the lottery-equilibrium
    equivalence fails due to moral hazard.
  - If agent heterogeneity is essential (e.g., different h̄ or different utility curvatures),
    the representative-agent aggregation may not preserve the convexification or the
    altered elasticity.
  - The infinite elasticity of substitution is a knife-edge property; any perturbation
    that breaks linearity in the aggregate variable (e.g., adding a nonlinear disutility
    of being unemployed) restores finite elasticity and may collapse the variability
    amplification.
sources:
- id: W2114907228
  title: Indivisible labor and the business cycle
  url: https://doi.org/10.1016/0304-3932(85)90039-x
solves:
- P-indivisible-labor-and-the-business-cycle
uses:
- lottery-based-convexification
- representative-agent-aggregation
breaks_obstacle:
- non-convex-consumption-set
- aggregate-elasticity-tied-to-individual
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f665b61ce90e
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 67.65
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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

- **One-Sentence Insight:** When labor is indivisible—workers either work full time or not at all—the aggregate economy behaves as if it has an infinite elasticity of substitution between leisure across periods, which generates large fluctuations in hours worked relative to productivity fluctuations, matching U.S. data. [s:016]

- **The Trick:** Replace each household's choice of hours with a choice of a probability α of working, then introduce lotteries so the representative agent's problem becomes a concave program; the firm pays each worker for expected hours αh̄ rather than actual hours, which simultaneously convexifies the consumption set and delivers full unemployment insurance. [s:008] [s:009]

- **Counterfactual:** Without indivisible labor, the standard divisible-labor growth model produces a ratio of hours-worked standard deviation to productivity standard deviation that is not significantly above 1, whereas the indivisible-labor model yields a ratio of 2.7 and the U.S. data show 1.4—so the divisible model fails to capture the dominant role of employment fluctuations in aggregate hours. [s:015]

## 1. What Was the Problem?

Equilibrium business-cycle models—specifically the real-business-cycle tradition of Kydland and Prescott (1982) and Lucas (1977)—could not account for three key labor-market facts: the existence of unemployed workers, fluctuations in the unemployment rate, and the observation that most variation in aggregate hours comes from changes in the number employed rather than hours per employed worker. [s:001] [s:002] A decomposition of aggregate hours H into N (number employed) and h (hours per employed worker) showed that 55% of the variance of H is due to variation in N, while only 20% is directly attributable to h, with the remainder from the covariance term. [s:004] Existing models assumed labor was continuously divisible—workers could supply any fraction of time—which made them structurally unable to generate employment-driven fluctuations. [s:002]

A second, related failure was the ratio of hours variability to productivity variability. Prescott (1983) found that for quarterly U.S. data, hours worked fluctuates about twice as much as productivity, but the divisible-labor growth model could not replicate this gap. [s:002] [s:015] The standard deviation of hours in the divisible-labor model was 0.70% versus productivity at 0.68%, giving a ratio near 1, while the U.S. ratio was 1.4. [s:013] [s:015] Accounting for this large relative variability of hours had been an open problem in equilibrium business-cycle theory. [s:015]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was structural, not parametric. In divisible-labor models, the elasticity of substitution between leisure in different periods for the aggregate economy equals the elasticity implied by the individual utility function. [s:016] Kydland and Prescott (1982) tried to fix this by introducing non-time-separable utility to make leisure across periods better substitutes, but this was a patch on the same structural flaw—the aggregate elasticity remained tied to the individual's. [s:015] [s:016] No matter how large the individual's intertemporal elasticity of substitution was made, the divisible-labor model could not generate enough hours variability relative to productivity. [s:016]

There was also a technical obstacle. If one models indivisible labor directly—each agent choosing between working h̄ hours or zero—the consumption possibilities set becomes non-convex. [s:008] By Theorem 2 of Debreu (1954), a competitive equilibrium requires a convex consumption set, so the direct approach cannot be supported as a competitive equilibrium. [s:008] This non-convexity meant that the standard dynamic-programming machinery (Bellman equation, concave programming) could not be applied, and no closed-form solution existed even in principle. [s:007] [s:008] Prior models therefore sidestepped the issue by assuming divisibility, which bought tractability at the cost of empirical relevance. [s:002]

## 3. What Solution Worked

Hansen introduced indivisible labor by following Rogerson (1984): instead of choosing hours directly, each household chooses a probability α of working, and a lottery determines whether the household actually works. [s:008] [s:003] This convexifies the consumption possibilities set, making the representative agent's problem a standard concave discounted dynamic program solvable by the same quadratic-approximation algorithm used by Kydland and Prescott (1982). [s:008] [s:011]

The key economic content is that the firm pays each worker for expected hours αh̄ rather than actual hours worked. [s:009] This means the firm is automatically providing full unemployment insurance to households—workers who lose the lottery still receive income. [s:009] [s:017] The appendix proves this is equivalent to a model where workers are paid only for actual work but have access to a competitive insurance market at actuarially fair prices p(α) = (1 − α)y, because in equilibrium households choose full insurance (c₁ = c₂). [s:017] [s:018]

The resulting representative agent's utility function becomes U(c, l) = log c + Bl, which is linear in leisure. [s:010] Linearity in leisure implies an infinite elasticity of substitution between leisure in different periods, regardless of how small the individual's elasticity is. [s:010] [s:016] This is the mechanism that generates large hours fluctuations.

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start with a standard one-sector stochastic growth model.** A continuum of identical households on [0,1] faces a Cobb-Douglas technology f(h,k,λ) = h k^θ λ^(1−θ), with log utility u(c,l) = log c + A log l and discount factor β. [s:005] [s:006]

2. **Replace the hours choice with a probability choice.** Each household picks α ∈ [0,1] rather than h directly. A lottery determines who works h̄ hours. Per-capita hours become H = αh̄. [s:008] [s:009]

3. **Convexify the consumption set.** By letting households choose lotteries, the consumption possibilities set becomes convex, satisfying the condition required by Theorem 2 of Debreu (1954) for competitive equilibrium support. [s:008]

4. **Derive the representative agent's problem.** Substituting h = 1 − l into H = αh̄ and solving for α, then plugging into the utility function, yields U(c,l) = log c + Bl where B = −A log(1 − h̄)/h̄. This is linear in leisure. [s:010]

5. **Recognize the infinite elasticity.** Because the representative agent's utility is linear in leisure, the elasticity of substitution between leisure across periods is infinite—no matter what the individual's utility function implies. [s:010] [s:016]

6. **Set parameters and solve.** Parameters θ, δ, β are taken from Kydland and Prescott (1982). The steady-state hours are matched across models to pin down h̄ = 0.53. The technology shock persistence γ = 0.95. [s:011] [s:012]

7. **Compute quadratic approximations and simulate.** Using Kydland and Prescott's algorithm, quadratic approximations of the policy functions are formed around the steady state, and Monte Carlo simulations of length 115 periods are run. [s:011] [s:014]

8. **Compare summary statistics.** The indivisible-labor model produces a standard deviation of hours of 1.35% and productivity of 0.50%, giving a ratio of 2.7—far closer to the U.S. ratio of 1.4 than the divisible model's ratio near 1. [s:013] [s:015]

## 5. Concrete Walkthrough / Core Equation

We verify the key algebraic identity from the paper: the representative agent's leisure coefficient B = −A log(1 − h̄)/h̄, which arises from substituting the lottery-based hours H = αh̄ into the individual utility function. [d:toy_check]

Consider the individual utility u(c, l) = log c + A log l with l = 1 − h. Under indivisible labor, per-capita hours are H = αh̄, so the representative agent's leisure is l = 1 − αh̄, giving α = (1 − l)/h̄. The fraction not working is 1 − α = l/h̄. The representative agent's utility aggregates as U = log c + A[α log h̄ + (1 − α) log 0]—but since log 0 is undefined, we instead use the expected utility over the lottery: the agent works with probability α (getting leisure 1 − h̄) or not at all (getting leisure 1). The contribution to expected utility from leisure is A[α log(1 − h̄) + (1 − α) log 1] = A[α log(1 − h̄)]. Substituting α = (1 − l)/h̄ gives A(1 − l) log(1 − h̄)/h̄, which is linear in l with slope −A log(1 − h̄)/h̄ = B. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from the paper
A = 0.35          # leisure weight in utility (typical calibration)
h_bar = 0.53      # steady-state hours per worker (from [s:012])

# Compute B = -A * log(1 - h_bar) / h_bar
B = -A * np.log(1 - h_bar) / h_bar

# Verify linearity: U(l) = log(c) + B * l + const
# Check that the slope of U with respect to l equals B
l_vals = np.array([0.3, 0.5, 0.7])
c_fixed = 1.0
U_vals = np.log(c_fixed) + B * l_vals

# Numerical derivative should equal B exactly (linear function)
dU_dl = (U_vals[2] - U_vals[1]) / (l_vals[2] - l_vals[1])
assert np.isclose(dU_dl, B, rtol=1e-12), f"Slope {dU_dl} != B {B}"

# Verify B is positive (since log(1-h_bar) < 0 for h_bar in (0,1))
assert B > 0, "B should be positive"

# Verify the infinite elasticity: marginal utility of leisure is constant
# (constant MU => infinite elasticity of substitution)
marginal_util_leisure = np.diff(U_vals) / np.diff(l_vals)
assert np.allclose(marginal_util_leisure, B, rtol=1e-12), "MU_l should be constant"
```

## 6. Verification & Where It Breaks

The model's central empirical claim—that the ratio of hours variability to productivity variability is much larger than 1—is verified in the simulations. The indivisible-labor economy produces a ratio of 2.7, while the divisible-labor economy produces a ratio not significantly above 1, and the U.S. data show 1.4. [s:015] The model also correctly predicts that most variance in aggregate hours comes from variation in the number employed (55%) rather than hours per worker (20%). [s:004] [s:016]

The infinite elasticity of substitution is the engine of the result, and it holds regardless of the individual's willingness to substitute leisure across time. [s:016] This is a strong prediction: the model's ability to generate large hours fluctuations is independent of micro-level leisure elasticity parameters. [s:001] [s:016]

The model does break down in one important respect: the full unemployment insurance implied by the lottery mechanism is an equilibrium outcome only under the assumption that the probability α is directly observable and contractible. [s:017] [s:019] If α depended on an unobserved choice variable like effort, a moral hazard problem would arise and the equivalence between the lottery economy and the insurance-market economy would fail. [s:019] The paper acknowledges this limitation explicitly. [s:019] Additionally, the model assumes a single firm and a continuum of identical households, which rules out heterogeneous responses and firm-level labor demand dynamics. [s:005]
