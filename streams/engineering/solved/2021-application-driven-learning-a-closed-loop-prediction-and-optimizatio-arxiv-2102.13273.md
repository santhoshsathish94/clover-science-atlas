---
schema_version: '2.1'
id: ARXIV-2102.13273
kind: solved_problem
title: 'Application-Driven Learning: A Closed-Loop Prediction and Optimization Approach
  Applied to Dynamic Reserves and Demand Forecasting'
year: 2021
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 10e8d8ef1b4e7f1ce7ff18d7ad562b6c675a0e31536b01b2376ffb1c54ba73db
one_sentence_insight: The best point forecast for a decision-making application is
  the one that minimizes the actual downstream cost, not the one that minimizes statistical
  prediction error.
the_trick: Replace the statistical loss function in the forecasting step with the
  application's own cost function, creating a bilevel optimization where the upper
  level picks forecast parameters and the lower level solves the planning problem
  given that forecast. The planning model and the assessment model can differ, so
  the method improves the forecast without requiring any change to the existing dispatch
  model.
counterfactual: Without closing the loop, operators resort to ad hoc upward biasing
  of load forecasts and empirically-tuned reserve rules that lack technical formalism,
  leaving significant cost savings on the table. The asymmetry between over- and under-prediction
  costs is never captured, so the forecast remains statistically optimal but decision-suboptimal.
enabling_conditions:
- Uncertainty enters the planning problem only on the right-hand side of the linear
  program, giving polyhedral value functions amenable to exact KKT-based methods.
- The planning model G_p is held fixed; only the forecast parameters θ are optimized,
  so the existing dispatch framework need not change.
- Per-sample decomposition is possible because there is no coupling between time-steps
  for fixed θ, enabling parallel computation.
- The lower-level solution is unique (achievable by small perturbations to eliminate
  dual degeneracy), which is required for convergence proofs.
problem_structure:
  objects: A point forecast map Ψ(θ, x_t) parameterized by θ; a two-stage linear planning
    problem G_p(z, ŷ_t) with first-stage decision z and recourse Q_p; an assessment
    cost G_a(z*, y_t) that may use a different model than G_p.
  unknown: The forecast parameter vector θ that minimizes average assessment cost
    over the sample, i.e., θ* = argmin_θ (1/T) Σ G_a(z_t*(θ), y_t).
  constraints: The planning model G_p is fixed and must remain a linear program with
    right-hand-side uncertainty. The lower-level solution must be unique for convergence.
    The dispatch model itself cannot be changed.
  objective: Minimize the expected downstream application cost (assessment cost) by
    choosing forecast parameters, rather than minimizing statistical prediction error.
  regime: Finite-sample regime with polyhedral value functions; asymptotic convergence
    guaranteed as sample size T grows, under uniqueness of the lower-level solution.
  invariants: The planning problem structure (linear program with RHS uncertainty)
    is invariant across samples and across the bilevel optimization. The polyhedral
    structure of the objective functions is preserved, enabling exact solution methods.
failed_attempts:
- approach: Least-squares (or symmetric statistical loss) forecasting
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Classical least-squares estimators treat over- and under-prediction
    symmetrically, but downstream costs are highly asymmetric (e.g., under-scheduling
    costs $100/MWh while over-scheduling costs $0/MWh), so the statistically optimal
    forecast is systematically suboptimal for the decision pipeline.
  span: s:013
- approach: Stochastic programming with sample average approximations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Stochastic programming could capture distributions in principle,
    but tractability requires sample average approximations that make solutions sample-dependent,
    which stakeholders in regulated power markets reject on transparency grounds.
  span: s:010
- approach: Existing predict-then-optimize or smart predict-then-optimize methods
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior predict-then-optimize methods either change the optimization
    model itself or assume the planning and assessment cost functions are identical,
    which is unrealistic when planning uses a simplified zonal model while assessment
    uses a detailed nodal model.
  span: s:014
- approach: Ad hoc upward biasing and empirically-tuned reserve rules
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Operators worldwide compensate for forecast-decision misalignment
    with hand-tuned upward biasing of hour-ahead forecasts and exceptional dispatches
    of gas-fired units, but these practices lack any formal optimization grounding,
    preventing agents from internalizing them and leaving cost savings on the table.
  span: s:007
operator_interface:
  requires:
  - A parameterized point-forecast model Ψ(θ, x) mapping features to a scalar or vector
    prediction
  - A fixed lower-level planning problem G_p(z, ŷ) that is a linear program with uncertainty
    on the right-hand side only
  - A separate assessment cost G_a(z*, y) that may differ structurally from G_p
  - Compact feasible set for the upper-level parameter θ
  produces:
  - A point-forecast parameter θ* that minimizes expected downstream application cost
    rather than statistical prediction error
  - Asymptotic convergence guarantee of θ_T to the best estimator under uniqueness
    of the lower-level solution
  - Per-sample decomposability enabling parallel computation of the lower level
  conflicts_with:
  - When the lower-level planning problem has objective-function uncertainty (not
    just RHS uncertainty), the polyhedral value-function structure is lost and KKT-based
    exact methods fail
  - When the lower-level solution is non-unique (dual degeneracy without perturbation),
    the convergence guarantee does not hold
  - When the planning model G_p itself must change (e.g., switching from deterministic
    to stochastic dispatch), the bilevel framework's fixed-lower-level assumption
    is violated
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a statistical loss function in an estimation step with the
    downstream application''s own cost function by formulating a bilevel optimization
    where the upper level selects estimator parameters to minimize realized decision
    cost and the lower level solves a fixed planning problem given the estimate, thereby
    unifying prediction and decision-making into a single closed-loop objective.

    '
  before_state: 'A two-stage pipeline where an estimator is trained by minimizing
    a symmetric statistical loss (e.g., least squares) and its output is fed into
    a separate optimization-based decision problem, with no information flow from
    the decision cost back to the estimator.

    '
  obstacle: 'The statistical loss treats all prediction errors symmetrically, but
    the downstream decision cost is typically asymmetric (e.g., under-prediction costs
    $100/unit while over-prediction costs $0/unit), so the statistically optimal estimate
    is systematically suboptimal for the actual decision cost; changing the decision
    framework itself is often infeasible due to institutional or regulatory constraints.

    '
  transformation: 'Formulate a bilevel program: the upper level minimizes the average
    assessment cost G_a(z*(θ), y) over estimator parameters θ, where z*(θ) is the
    solution to a fixed lower-level planning problem G_p(z, Ψ(θ, x)) for each sample
    independently; exploit the polyhedral structure of the value functions (arising
    from RHS-only uncertainty in the lower-level LP) to derive exact KKT-based solution
    methods and convergence proofs.

    '
  invariant_exploited: 'The polyhedral structure of the lower-level LP value function
    when uncertainty appears only on the right-hand side, which guarantees piecewise-linearity
    and enables exact KKT substitution and asymptotic convergence under uniqueness
    of the lower-level solution.

    '
  cost_paid: 'Solving a bilevel optimization is computationally harder than a single-level
    statistical fit; the exact KKT-based method may fail on very large instances,
    requiring a scalable heuristic that trades exactness for tractability; a uniqueness
    assumption on the lower-level solution must be enforced via small perturbations
    to cost vectors.

    '
  preconditions:
  - The lower-level planning problem must be a linear program with uncertainty only
    on the right-hand side (polyhedral value function structure)
  - The planning model G_p must remain fixed (not co-optimized)
  - The assessment cost G_a must be computable given the planning decision and realized
    data
  - The feasible set of upper-level parameters must be compact
  failure_modes:
  - If the lower-level problem has objective-function uncertainty or is a quadratic
    program, the polyhedral value-function structure breaks and KKT-based exact methods
    fail
  - If the lower-level solution is non-unique (dual degeneracy) and no perturbation
    is applied, the convergence guarantee is void
  - If the planning model G_p itself needs to change (e.g., switching dispatch paradigms),
    the bilevel framework's fixed-lower-level assumption is violated and the method
    does not apply
sources:
- id: ARXIV-2102.13273
  title: 'Application-Driven Learning: A Closed-Loop Prediction and Optimization Approach
    Applied to Dynamic Reserves and Demand Forecasting'
  url: https://arxiv.org/abs/2102.13273
solves:
- P-application-driven-learning-a-closed-loop-prediction-and
uses:
- bilevel_optimization_with_polyhedral_value_functions
- asymmetric_cost_aware_point_estimation
- kkt_based_lower_level_substitution
breaks_obstacle:
- open_loop_statistical_loss_ignores_downstream_cost_asymmetry
- ad_hoc_biasing_rules_lack_formal_optimization_grounding
depends_on: []
combines_with:
- ARXIV-2303.00873
- ARXIV-2311.17836
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 50.97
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
- **One-Sentence Insight:** The best point forecast for a decision-making application is not the one that minimizes statistical prediction error, but the one that minimizes the actual downstream cost incurred after the forecast is fed into an optimization-based decision pipeline [s:003].
- **The Trick:** Replace the traditional statistical loss function in the estimation step with the application's own cost function, creating a bilevel optimization where the upper level picks forecast parameters and the lower level solves the planning problem given that forecast [s:029].
- **Counterfactual:** Without closing the loop, system operators resort to *ad hoc* upward biasing of load forecasts and empirically-tuned reserve rules that lack technical formalism, leaving significant cost savings on the table [s:007][s:008].

## 1. What Was the Problem?
Decision-making under uncertainty in power systems follows a sequential open-loop pipeline: first forecast demand, then schedule generation and reserves based on that forecast [s:005]. The forecast is trained by minimizing statistical error (e.g., least squares), completely ignoring how the forecast will actually be used downstream [s:003]. System operators worldwide still rely on deterministic scheduling models with exogenous forecasts because stochastic alternatives produce sample-dependent solutions that compromise market transparency [s:010]. To compensate, operators apply *ad hoc* rules—upward biasing of hour-ahead forecasts, exceptional dispatches of gas-fired units—without any formal optimization grounding [s:007]. These practices lack technical formalism and transparency, preventing agents from internalizing them and leaving a gap between forecast quality and actual operating cost [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is that classical forecasting methods do not account for the asymmetry in downstream costs [s:013]. A least-squares estimator treats over- and under-prediction symmetrically, but in power systems, under-scheduling (requiring load shedding) can cost \$100/MWh while over-scheduling costs \$0/MWh [s:036]. Stochastic programming could in principle capture distributions, but tractability requires sample average approximations that make solutions sample-dependent, which stakeholders reject [s:010]. Existing "predict-then-optimize" or "smart predict-then-optimize" methods either change the optimization model itself or assume the planning and assessment cost functions are identical [s:014][s:032]. Changing the decision-making framework from deterministic to stochastic is a major and possibly impractical task in regulated power markets [s:012]. The real gap is improving the forecasting model while keeping the existing dispatch model fixed—a closed-loop approach that feeds application cost back into the estimator [s:015].

## 3. What Solution Worked
The authors propose **application-driven learning**, a closed-loop framework where the best point forecast is defined by minimizing the application's own cost function rather than a statistical loss [s:016]. The method is formulated as a bilevel optimization: the upper level selects forecast parameters θ to minimize average assessment cost G_a, while the lower level solves the planning problem G_p given the forecast ŷ_t = Ψ(θ, x_t) [s:029]. Crucially, G_a and G_p can differ—planning may use a simplified zonal model while assessment uses a detailed nodal model [s:032]. Two solution methods are provided: an exact method based on KKT conditions of the second-level problem, and a scalable heuristic suitable for decomposition and parallel computing [s:018]. The method comes with asymptotic convergence proofs showing it converges to the best estimator in terms of expected application cost [s:019]. Tested on systems up to 13,659 buses, it consistently outperforms the traditional sequential least-squares benchmark on out-of-sample tests [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the forecast model** Ψ(θ, x_t) mapping features to a point forecast ŷ_t, parameterized by θ [s:029].
2. **Define the planning problem** G_p(z, ŷ_t): a two-stage linear program where z is the first-stage decision and the recourse Q_p handles uncertainty on the right-hand side [s:033].
3. **Define the assessment problem** G_a(z*, y_t): evaluates the realized cost of the planning decision z* against actual data y_t, potentially using a different model than G_p [s:030][s:032].
4. **Solve the bilevel problem:** upper level minimizes (1/T) Σ G_a(z_t*, y_t) over θ; lower level solves z_t* = argmin G_p(z, ŷ_t) for each t independently [s:029][s:031].
5. **Decompose per sample:** for fixed θ, there is no coupling between samples t, enabling parallel computation [s:031].
6. **Exploit polyhedral structure:** since uncertainty appears only on the right-hand side, the objective functions are polyhedral, enabling exact KKT-based solution methods and convergence proofs [s:034][s:040].
7. **Convergence guarantee:** under uniqueness of the lower-level solution (achievable via small perturbations to eliminate dual degeneracy), the estimated θ_T converges to the best estimator for the expected application cost [s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider the paper's own toy example: a single power plant with 4 MW capacity, generation cost \$10/MWh, penalty \$100/MWh for under-scheduling, and \$0 for over-scheduling [s:036]. Demand is either 0 or 2 MWh with equal probability [s:037]. The planning problem is min_{z∈[0,4]} {10z + 100(ŷ − z)⁺}, and the assessment cost is G_a(z*, y) = 10z* + 100(y − z*)⁺ [s:036][s:037]. With least squares, the forecast is ŷ = 1, giving z* = 1 and average cost \$60 [s:037]. With application-driven learning, the lower level gives z*(θ) = θ, so we minimize ½[G_a(θ, 0) + G_a(θ, 2)] over θ, yielding θ* = 2, z* = 2, and average cost \$20 [s:038]. The optimally biased forecast doubles the LS estimate because the asymmetric cost structure makes over-scheduling free while under-scheduling is expensive [s:039].

```python
# [d:toy_check]
import numpy as np

def planning_cost(z, y_hat):
    """G_p(z, y_hat) = 10*z + 100*(y_hat - z)_+"""
    return 10 * z + 100 * max(y_hat - z, 0)

def assessment_cost(z_star, y):
    """G_a(z*, y) = 10*z* + 100*(y - z*)_+"""
    return 10 * z_star + 100 * max(y - z_star, 0)

def optimal_z(y_hat):
    """Lower-level: min_{z in [0,4]} G_p(z, y_hat). Analytical: z* = y_hat."""
    return min(y_hat, 4.0)

# Demand scenarios: 0 and 2 MWh, each with probability 0.5
demands = [0.0, 2.0]

# --- Open-loop (LS forecast) ---
y_hat_ls = np.mean(demands)  # = 1.0
z_ls = optimal_z(y_hat_ls)
avg_cost_ls = np.mean([assessment_cost(z_ls, y) for y in demands])
assert abs(y_hat_ls - 1.0) < 1e-9, "LS forecast should be 1.0"
assert abs(avg_cost_ls - 60.0) < 1e-9, f"LS avg cost should be 60, got {avg_cost_ls}"

# --- Closed-loop (application-driven) ---
# Minimize avg assessment cost over theta, where z*(theta) = theta
thetas = np.linspace(0, 4, 4001)
avg_costs = [np.mean([assessment_cost(optimal_z(th), y) for y in demands]) for th in thetas]
theta_star = thetas[np.argmin(avg_costs)]
z_star = optimal_z(theta_star)
avg_cost_closed = np.mean([assessment_cost(z_star, y) for y in demands])
assert abs(theta_star - 2.0) < 0.01, f"Optimal theta should be ~2.0, got {theta_star}"
assert abs(avg_cost_closed - 20.0) < 1.0, f"Closed-loop avg cost should be ~20, got {avg_cost_closed}"
```

## 6. Verification & Where It Breaks
The method was validated on test systems ranging from single-bus to realistic systems with up to 13,659 buses, using both synthetic and real load data [s:022]. Both the demand-and-reserves variant and the reserves-only variant consistently outperformed the traditional sequential least-squares benchmark on out-of-sample tests [s:022]. For very large systems where the exact KKT-based method fails to find solutions within reasonable computational times, the scalable heuristic method still exhibited high-quality performance [s:022]. The convergence theory requires a uniqueness assumption on the lower-level solution (Assumption 1), which can be enforced by perturbing cost vectors c_p and q_p with small numbers to eliminate dual degeneracy [s:041][s:042]. The method assumes the planning model G_p remains fixed—changing the dispatch model itself is outside scope [s:015]. The framework also assumes right-hand-side uncertainty structure in the linear programs; extending to objective-function uncertainty or quadratic programs would require different solution techniques [s:034]. The convergence proof relies on the polyhedral structure of the value functions and compactness of the solution set ζ(y) [s:042].
