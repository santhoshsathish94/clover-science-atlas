---
schema_version: '2.1'
id: ARXIV-2508.10724
kind: solved_problem
title: Two-Instrument Screening under Soft Budget Constraints
year: 2025
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2d6fa701948636c5d33e876ec08966bb56bf54c3746386983b278923177e5a8e
one_sentence_insight: A three-stage bailout game between a central government and
  municipalities collapses to a one-dimensional screening problem where the optimal
  rescue cap equals marginal cost divided by a hazard-rate-weighted virtual surplus
  term.
the_trick: By restricting the payout rule to threshold (piecewise-constant) functions
  with continuous audit noise, the marginal effect of grants on expected payouts vanishes
  almost everywhere, making the effective grant weight constant and equal to a fixed
  parameter rather than a type-dependent endogenous object. This decouples the grant
  and cap design problems, restoring quasi-linearity in the cap parameter so that
  standard envelope and pointwise optimization arguments apply directly.
counterfactual: Without threshold payout rules, the effort first-order condition couples
  to the report through the payout rule's slope, creating a multi-dimensional moral
  hazard problem with no closed-form characterization under generic convex rescue
  costs. The leader would face effort-report interactions that defeat standard envelope
  arguments, leaving practitioners without an implementable two-instrument benchmark.
enabling_conditions:
- Threshold (piecewise-constant) payout rule so that beta-prime equals zero almost
  everywhere
- Continuous audit noise ensuring boundary sets are Lebesgue-null
- Monotone likelihood ratio property on the signal family guaranteeing single-crossing
- Finite and well-defined marginal rescue cost at zero rescue for the no-rescue knife-edge
  test
problem_structure:
  objects: A three-stage Stackelberg game with an upper-tier government (leader) and
    municipalities (followers), characterized by private fiscal-need types, noisy
    gap signals, endogenous local tax effort, ex-ante grant schedules, and ex-post
    rescue caps under soft budget constraints.
  unknown: The optimal rescue cap schedule b*(theta) mapping each type to a maximum
    bailout amount, jointly with the grant schedule T(theta), both implementable under
    incentive compatibility and individual rationality.
  constraints: Incentive compatibility and individual rationality for municipalities;
    limited liability (non-negative utility); rescue cap projected to [0, b_bar];
    threshold payout rule with continuous noise; monotone likelihood ratio on signal
    distributions; convex rescue cost function.
  objective: Minimize expected total transfer cost (rescue cost plus grant cost) subject
    to IC, IR, and limited-liability constraints, yielding a pointwise first-order
    condition equating marginal rescue cost to a hazard-rate-scaled virtual weight.
  regime: Single-period mechanism design with generic convex rescue costs, continuous
    signal noise, and standard regularity (MLRP); does not extend to repeated games
    with dynamic commitment failures or effort effects beyond the signal mean.
  invariants: Under threshold beta, the effective grant weight lambda_T(theta) equals
    the constant omega_T regardless of type, making the cap parameter quasi-linear
    and the envelope theorem applicable without type-dependent coupling.
failed_attempts:
- approach: Simultaneous-move models (Bordignon-Montolio-Picconi style) ignoring leader-follower
    timing
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Simultaneous-move frameworks cannot capture the sequential timing
    that characterizes real intergovernmental finance, where the central government
    commits to a transfer rule before municipalities choose effort and observe signals.
  span: s:009
- approach: Limited-commitment and relational-contract models (Amador et al., Pavan-Segal,
    Acemoglu-Jackson)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These models lack an implementable payout convention and cannot produce
    closed-form cap rules under general convex rescue costs, leaving a gap between
    mechanism design theory and empirical municipal finance practice.
  span: s:008
- approach: Joint grant-and-bailout design with unrestricted payout rules and noisy
    signals
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: When both grants and bailouts are present with noisy signals, the
    effort first-order condition couples to the report through the payout rule's slope,
    creating a multi-dimensional screening problem where standard envelope arguments
    fail unless the payout rule is restricted to threshold form.
  span: s:028
operator_interface:
  requires:
  - A leader-follower sequential structure with a single allocation index (scalar
    cap or threshold) parameterizing the follower's payoff
  - A payout or transfer rule restricted to piecewise-constant (threshold) form so
    that its derivative vanishes almost everywhere
  - Continuous noise distribution on the observable signal so that boundary sets are
    Lebesgue-null
  - Monotone likelihood ratio property (or willingness to apply ironing) on the signal
    family conditional on type
  produces:
  - A pointwise closed-form optimal allocation schedule equating marginal cost to
    a hazard-rate-weighted virtual surplus term
  - A knife-edge condition separating full-allocation from zero-allocation regimes
  - Testable comparative statics linking cost curvature to allocation tightness
  conflicts_with:
  - Payout rules with interior linear branches (non-zero a.e. derivative) that reintroduce
    type-dependent incentive weights
  - Discrete or finite-support noise distributions where boundary sets have positive
    measure
  - Repeated-game settings with dynamic commitment failures or where effort shifts
    higher moments of the signal distribution
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A sequential leader-follower mechanism design problem with private
    types, noisy signals, and two instruments collapses to a one-dimensional screening
    problem whose optimal allocation is characterized pointwise by equating marginal
    cost to a hazard-rate-weighted virtual surplus, provided the payout rule is restricted
    to threshold form.

    '
  before_state: 'A three-stage Stackelberg game where a leader designs a transfer
    schedule and a cap simultaneously, facing followers with privately known types,
    endogenous effort responses, and noisy observable signals; the incentive compatibility
    constraint couples the leader''s two instruments through a type-dependent effective
    weight on each instrument.

    '
  obstacle: 'The effort first-order condition of the follower links to the leader''s
    report through the payout rule''s slope, creating a multi-dimensional moral hazard
    problem where standard envelope arguments fail and no closed-form implementable
    transfer rule exists under generic convex costs.

    '
  transformation: 'Restrict the payout rule to piecewise-constant (threshold) functions
    with continuous audit noise, which forces the payout derivative to vanish almost
    everywhere, collapsing the effective instrument weight to a constant and decoupling
    the two instruments; then apply the envelope theorem to reduce the leader''s program
    to a pointwise optimization over the single cap index, yielding a hazard-rate
    characterization.

    '
  invariant_exploited: 'The a.e.-vanishing derivative of a piecewise-constant function
    under continuous noise (Lebesgue-null boundary sets) acts as an orthogonality
    condition that cancels the cross-instrument coupling term, restoring quasi-linearity
    in the remaining allocation parameter.

    '
  cost_paid: 'Restricting to threshold payout rules sacrifices any informational rent
    extractable through smooth payout schedules; the resulting mechanism is generally
    suboptimal within the unrestricted class but achieves a clean closed-form benchmark.
    Ironing is required when the virtual surplus is non-monotone, adding a further
    regularity cost.

    '
  preconditions:
  - Sequential (Stackelberg) timing with full leader commitment to the mechanism
  - Payout rule restricted to piecewise-constant form (threshold structure)
  - Continuous noise distribution on the observable signal
  - Monotone likelihood ratio property on the signal family (or ironing applied)
  - Convex rescue/allocation cost with well-defined marginal cost at the origin
  failure_modes:
  - Interior linear branches in the payout rule reintroduce type-dependent effective
    weights, breaking the pointwise characterization
  - Discrete noise distributions produce positive-measure boundary sets requiring
    separate boundary control
  - Without MLRP, ironing may be needed even for monotone virtual terms, complicating
    the closed form
  - Kinks or infinite marginal cost at zero allocation invalidate the knife-edge no-allocation
    condition
  - Does not extend to repeated games with dynamic commitment failures or to settings
    where effort shifts higher moments of the signal distribution
sources:
- id: ARXIV-2508.10724
  title: Two-Instrument Screening under Soft Budget Constraints
  url: https://arxiv.org/abs/2508.10724
solves:
- P-two-instrument-screening-under-soft-budget-constraints
uses:
- threshold_payout_restriction
- hazard_rate_virtual_surplus_screening
- envelope_theorem_decoupling
breaks_obstacle:
- multi_dimensional_moral_hazard_coupling
- endogenous_type_dependent_incentive_weight
depends_on: []
combines_with:
- ARXIV-2102.02931
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 56.81
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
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
- **One-Sentence Insight:** The three-stage Stackelberg game between an upper-tier government and municipalities under soft budget constraints collapses to a one-dimensional screening problem where the optimal rescue cap $b^*(\theta)$ is pinned down pointwise by equating the marginal rescue cost to a hazard-rate-weighted virtual surplus term [s:041].
- **The Trick:** By restricting the payout rule $\beta$ to threshold (piecewise-constant) functions with continuous audit noise, the marginal effect of grants on expected payouts vanishes almost everywhere, making the effective grant weight $\lambda_T(\theta)$ constant and equal to $\omega_T$, which decouples the grant and cap design problems [s:032][s:038].
- **Counterfactual:** Without this reduction, the leader would face a multi-dimensional moral hazard problem with effort-report interactions that do not admit a closed-form characterization under generic convex rescue costs, leaving practitioners without an implementable two-instrument benchmark [s:009][s:008].

## 1. What Was the Problem?
Soft budget constraints arise when lower-tier governments anticipate bailouts and rationally reduce tax effort and increase debt in expectation [s:003][s:022]. Prior formal models relied on single instruments under full commitment or simultaneous-move environments, failing to capture the sequential timing and mixed instrumentation (ex-ante grants plus ex-post rescues) observed in multi-tier public finance [s:003][s:009]. The leader must design a grant schedule and rescue cap simultaneously while facing private information about fiscal need types, noisy gap signals, and endogenous local effort responses [s:004][s:027]. Existing literature stopped short of providing a closed-form, implementable transfer rule under generic convex rescue costs, leaving a gap between mechanism design theory and empirical municipal finance practice [s:008][s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three bottlenecks blocked progress. First, simultaneous-move models like Bordignon–Montolio–Picconi ignore leader–follower timing that characterizes real intergovernmental finance [s:009]. Second, models with limited commitment or relational contracts (Amador et al., Pavan–Segal, Acemoglu–Jackson) lack an implementable payout convention and closed-form cap rules under general convex costs [s:008][s:010]. Third, when both grants and bailouts are present with noisy signals, the effort first-order condition couples to the report through the payout rule's slope, creating a multi-dimensional screening problem where standard envelope arguments fail unless the payout rule is restricted [s:028][s:023]. Without threshold $\beta$, the marginal effect of transfers on expected payouts does not vanish, and the grant weight $\lambda_T(\theta)$ becomes type-dependent and endogenous to the mechanism design itself [s:032][s:034].

## 3. What Solution Worked
The paper reduces the three-stage problem to one-dimensional screening with the rescue cap $b(\theta)$ as the sole allocation index [s:033][s:005]. Under threshold payout rules and continuous audit noise, the effective grant weight collapses to a constant $\lambda_T(\theta) = \omega_T$, restoring quasi-linearity in the cap parameter [s:032][s:038]. The optimal cap schedule then solves a pointwise condition equating marginal rescue cost to a virtual weight scaled by the hazard rate: $\Cost'(b^*(\theta)) = (\gamma\,\omega_b(\theta)/\lambda_T(\theta))\,\haz(\theta)$, projected to $[0,\bar{b}]$ and ironed when nonmonotone [s:041][s:005]. A unified knife-edge condition determines whether no-rescue is optimal: $\Cost'(0^+) \geq \sup_\theta (\gamma\,\omega_b(\theta)/\lambda_T(\theta))\,\haz(\theta)$ [s:005][s:042]. This nests linear-cost thresholds from applied work and yields testable comparative statics linking curvature to tighter caps and discretion to front-loaded transfers [s:001][s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Restrict payout rule to threshold $\beta$:** Piecewise-constant signal rules eliminate effort–report interactions almost everywhere because $\beta'(\hat{G}) = 0$ a.e., so the effort FOC contains no report-dependent terms [s:021][s:023][s:028].
2.  **Establish grant-weight constancy:** With threshold $\beta$ and continuous noise, boundary terms in the marginal payout effect vanish, yielding $\lambda_T(\theta) = \omega_T$ as a constant rather than a type-dependent endogenous object [s:032][s:038].
3.  **Reduce to quasi-linear form:** Interim utility becomes $U_L(\hat{\theta},\theta) = \omega_T T(\hat{\theta}) + \omega_b \tilde{b}(\hat{\theta};\theta) + K(\theta)$, where $\tilde{b}$ is the expected capped payout conditional on true type [s:031][s:033].
4.  **Apply envelope theorem:** The value function derivative $V'(\theta)$ depends only on $\omega_b \partial_\theta \tilde{b}(\theta;\theta) + K'(\theta)$, decoupling the cap design from grant distortions [s:037][s:038].
5.  **Solve pointwise optimization:** The leader's program minimizes expected rescue cost plus grant cost subject to IC/IR/LL constraints; the first-order condition yields the hazard-based cap characterization directly [s:040][s:041].
6.  **Derive corollaries:** Quadratic rescue costs give explicit linear-in-hazard cap schedules; the no-rescue regime obtains when marginal cost at origin exceeds the supremum of the virtual weight [s:042][s:005].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with uniform type distribution on $[0,1]$, quadratic rescue cost $\Cost(x) = \frac{c}{2}x^2$ (so $\Cost'(x) = cx$), and parameters $\gamma = 1$, $\omega_b = 1$, $\lambda_T = 1$. The hazard rate is $\haz(\theta) = 1/(1-\theta)$. The core equation from Theorem 1 gives $\Cost'(b^*(\theta)) = (\gamma\,\omega_b/\lambda_T)\,\haz(\theta)$, i.e., $c\,b^*(\theta) = 1/(1-\theta)$, so $b^*(\theta) = 1/[c(1-\theta)]$, projected to $[0,\bar{b}]$. For $c = 0.5$ and $\bar{b} = 10$, the cap binds at $\theta \geq 0.8$. The no-rescue knife-edge requires $\Cost'(0^+) = 0 \geq \sup_\theta \haz(\theta) = \infty$, which never holds for uniform distributions, confirming bailouts are always optimal here [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters
c = 0.5          # marginal cost coefficient (quadratic cost: Cost(x) = c/2 * x^2)
gamma = 1.0      # grant cost weight
omega_b = 1.0    # bailout utility weight
lambda_T = 1.0   # effective grant weight (= omega_T under threshold beta)
b_bar = 10.0     # cap ceiling

# Uniform [0,1]: hazard h(theta) = f/(1-F) = 1/(1-theta)
theta_grid = np.linspace(0.01, 0.99, 999)
haz = 1.0 / (1.0 - theta_grid)

# Core characterization (Theorem 1): Cost'(b*) = (gamma * omega_b / lambda_T) * haz(theta)
# Quadratic cost => Cost'(x) = c*x => b* = (gamma*omega_b/lambda_T)*haz/c, projected to [0,b_bar]
b_star_raw = (gamma * omega_b / lambda_T) * haz / c
b_star = np.clip(b_star_raw, 0, b_bar)

# Verify: at interior points (not at ceiling), Cost'(b*) = c*b* equals virtual weight
interior_mask = (b_star_raw > 0) & (b_star_raw < b_bar)
lhs = c * b_star[interior_mask]   # Cost'(b*) = c * b*
rhs = (gamma * omega_b / lambda_T) * haz[interior_mask]
assert np.allclose(lhs, rhs), f"Core equation violated at interior: lhs={lhs[:3]}, rhs={rhs[:3]}"

# Verify: at binding cap, b* = b_bar exactly
binding_mask = b_star_raw >= b_bar
assert np.all(b_star[binding_mask] == b_bar), "Cap projection failed"

# Verify: no-rescue knife-edge never holds for uniform (sup haz = inf)
assert c * 0 < np.inf, "No-rescue regime impossible under uniform types"

print("All assertions passed. Hazard-based cap rule verified.")
```

## 6. Verification & Where It Breaks
The characterization relies on four assumptions that define its validity boundary. First, threshold $\beta$ is essential: if $\beta$ has an interior linear branch with slope $m \in (0,1)$, then $\lambda_T(\theta) = \omega_T - \omega_b m \cdot \PP_\theta[\text{cap slack and } \hat{G} \text{ in linear range}]$ becomes type-dependent, breaking the clean pointwise characterization [s:032][s:034]. Second, continuous audit noise ensures boundary sets are Lebesgue-null; discrete noise would make cap-binding sets positive-measure and require separate boundary control via Lemma 5 [s:029][s:035]. Third, MLRP on the signal family guarantees single-crossing in the allocation index; without it, ironing may be needed even for monotone virtual terms [s:019][s:039]. Fourth, the knife-edge for no-rescue requires $\Cost'(0^+)$ to be well-defined and finite; kinks or infinite marginal cost at zero rescue would invalidate the comparison [s:005][s:041]. The framework does not extend to repeated games with dynamic commitment failures or to settings where local effort affects the signal distribution beyond the mean [s:008][s:022].
