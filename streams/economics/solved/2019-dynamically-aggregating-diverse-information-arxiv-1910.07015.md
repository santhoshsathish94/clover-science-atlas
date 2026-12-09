---
schema_version: '2.1'
id: ARXIV-1910.07015
kind: solved_problem
title: Dynamically Aggregating Diverse Information
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 7e007af3279b8b8fed3027274d48d6d68d21097761e79b63a562f0a513fec352
one_sentence_insight: The optimal attention-allocation path for learning a linear
  combination of correlated unknowns is history-independent and identical across all
  decision problems.
the_trick: The authors show that variance-minimizing strategies for different end
  dates can be "stringed together" into a single dynamic strategy that minimizes posterior
  variance at every moment, making the optimal attention path independent of when
  or whether the agent stops. This uniform-optimality property holds under a weak
  condition on the prior covariance matrix, collapsing what would otherwise be a joint
  stopping-and-allocation problem into a purely deterministic, payoff-independent
  schedule.
counterfactual: Without uniform optimality, the decision-maker would have to jointly
  solve for the stopping rule and the attention allocation, and the optimal strategy
  would depend on the specific payoff function and stopping-time distribution, destroying
  tractability.
enabling_conditions:
- Payoff-relevant state is a known linear combination of finitely many jointly normal
  attributes with known prior covariance matrix Sigma.
- For K=2, cov_1 + cov_2 >= 0 (satisfied when attributes are positively correlated
  or weights are equal); for general K, one of three sufficient conditions on Sigma
  holds (perpetual substitutes, perpetual complements, or diagonal dominance).
- Waiting is costly in the sense that earlier decisions are weakly better (monotone
  stopping preference).
problem_structure:
  objects: K >= 2 noisy information sources, each a continuous-time diffusion observing
    one unknown attribute theta_i; a payoff-relevant scalar omega that is a known
    linear combination of the attributes; a fixed total attention budget allocated
    over continuous time.
  unknown: The optimal dynamic attention-allocation path (beta_1(t), ..., beta_K(t))
    that minimizes posterior variance of omega at every point in time, without joint
    dependence on the stopping rule.
  constraints: Attributes are jointly normal with known prior covariance Sigma; each
    source provides a noisy signal whose precision equals cumulative attention time;
    attention budget is fixed and must be split across sources; the payoff-relevant
    state has no residual uncertainty beyond the attributes.
  objective: Characterize the variance-minimizing attention path that is uniformly
    optimal—i.e., minimizes posterior variance of omega at every moment simultaneously
    for all stopping rules and all payoff functions consistent with the linear structure.
  regime: Continuous-time, finite-attribute regime with Gaussian priors and linear
    payoffs; no asymptotic or large-sample approximation is invoked.
  invariants: Posterior variance of omega is the sufficient statistic for Blackwell
    comparisons; the final attention split is always proportional to the payoff weights
    alpha regardless of stopping time; the switch time and stage structure are fully
    determined by (Sigma, alpha) alone.
failed_attempts:
- approach: Dynamic learning with correlated unknowns via single Brownian motion observed
    at different points
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing models with correlation assume agents can perfectly observe
    infinitely many attributes and derive correlation from a primitive notion of similarity,
    which is structurally incompatible with the finite-attribute, flexible-correlation
    setting where each source provides a noisy signal about a distinct unknown.
  span: s:013
- approach: Best-arm identification literature with three or more arms
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Payoffs in the best-arm framework depend on a multi-dimensional unknown
    with no sufficient-statistic reduction, so the tractable variance-minimization
    decomposition does not apply when the payoff-relevant state is a general linear
    combination of correlated attributes.
  span: s:015
- approach: Joint optimization of stopping rule and attention allocation without a
    compatibility condition
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without a structural condition ensuring that variance-minimizing
    strategies for different end dates are compatible, strategies for different stopping
    times conflict with one another, making the problem intractable because the agent
    would need to solve for the stopping rule and attention allocation simultaneously.
  span: s:006
operator_interface:
  requires:
  - A finite set of unknown attributes with a known joint Gaussian prior (mean and
    covariance matrix Sigma)
  - A payoff-relevant state expressible as a known linear combination of the attributes
  - A fixed total attention/information budget allocated over continuous time
  - A compatibility condition on Sigma (e.g., cov_i + cov_j >= 0 for K=2) ensuring
    uniform optimality
  produces:
  - A deterministic, history-independent, multi-stage attention allocation path that
    minimizes posterior variance of the target at every moment
  - A closed-form switch time and final attention split computable from (Sigma, alpha)
    alone
  - Robustness of the optimal path across all decision problems and all stopping-time
    distributions
  conflicts_with:
  - Payoff-relevant state is nonlinear in the attributes (linear-combination requirement
    violated)
  - Prior covariance violates the compatibility condition (e.g., cov_i + cov_j < 0
    for K=2), causing strategies for different end dates to conflict
  - Waiting is not costly (earlier decisions are not weakly better), breaking the
    stopping-rule independence
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A sequential resource-allocation problem over noisy information
    channels is reduced to a

    pointwise variance-minimization problem whose solution is a deterministic, history-independent

    multi-stage path, decoupling the allocation strategy from any downstream decision
    rule.

    '
  before_state: 'A decision-maker faces K correlated Gaussian unknowns with a known
    prior covariance matrix

    Sigma, must allocate a fixed continuous-time attention budget across noisy signal
    sources,

    and must choose when to stop—all without knowing the specific payoff function
    or stopping-time

    distribution in advance.

    '
  obstacle: 'Without a structural compatibility condition on Sigma, variance-minimizing
    strategies optimized

    for different end dates conflict with one another, making the joint problem of
    attention

    allocation and stopping intractable; the agent would need to solve a coupled optimization
    that

    depends on the specific decision problem.

    '
  transformation: '(1) Model each source as a diffusion whose signal-to-noise ratio
    grows with allocated attention

    time. (2) Reduce the Blackwell-dominance criterion to pointwise posterior-variance
    minimization

    under Gaussianity. (3) Prove that a compatibility condition on Sigma (for K=2,
    cov_i + cov_j >= 0)

    ensures that variance-minimizing strategies for all end dates are mutually compatible,
    yielding

    a single uniformly optimal strategy. (4) Compute the resulting multi-stage attention
    path—an

    initial phase concentrating on the highest-covariance source, then a switch at
    a closed-form

    time t*, then a final phase splitting attention proportional to the payoff weights
    alpha.

    '
  invariant_exploited: 'The Gaussian conjugacy structure—posterior precision is additive
    in observed precision, so the

    variance-minimization problem admits a closed-form solution at every time t, and
    the compatibility

    condition on Sigma guarantees that the argmin at each t is consistent with the
    argmin at all other

    t, yielding a time-invariant optimal path.

    '
  cost_paid: 'The compatibility condition on Sigma must hold (a structural restriction
    on the prior); for K > 2,

    only sufficient conditions (not necessary) are known, so some prior structures
    outside these

    conditions may admit uniform optimality but are not certified by this framework.
    The

    linear-combination requirement on the payoff-relevant state excludes nonlinear
    targets.

    '
  preconditions:
  - Finite set of K >= 2 unknown attributes with known joint Gaussian prior (Sigma,
    mu)
  - Payoff-relevant state is a known linear combination omega = sum_i alpha_i * theta_i
  - Attention is allocated in continuous time with a fixed budget rate
  - Compatibility condition on Sigma holds (for K=2, cov_i + cov_j >= 0; for general
    K, one of perpetual substitutes, perpetual complements, or diagonal dominance)
  - Waiting is costly (earlier stopping is weakly preferred)
  failure_modes:
  - Prior covariance violates the compatibility condition (e.g., strongly negative
    cov_i + cov_j for K=2), causing end-date-specific strategies to conflict and destroying
    history-independence
  - Payoff-relevant state is nonlinear in the attributes, breaking the Gaussian conjugacy
    that enables closed-form variance minimization
  - For K > 2, the sufficient conditions on Sigma are not necessary, so the framework
    may fail to certify uniform optimality even when it exists
  - If the number of sources K grows without the compatibility structure, the multi-stage
    path may require exponentially many stages, making computation intractable
sources:
- id: ARXIV-1910.07015
  title: Dynamically Aggregating Diverse Information
  url: https://arxiv.org/abs/1910.07015
solves:
- P-dynamically-aggregating-diverse-information
uses:
- continuous_time_diffusion_signal_model
- posterior_variance_minimization_under_gaussianity
- blackwell_dominance_of_signal_sequences
- multi_stage_attention_path_composition
breaks_obstacle:
- intractability_of_dynamic_learning_with_correlated_unknowns
- joint_optimization_of_stopping_rule_and_attention_allocation
- incompatible_strategies_across_different_end_dates
depends_on: []
combines_with:
- W2107396783
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-08
    box: BoxC
    port: '19008'
    tok_s: 50.59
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
    exec_on: eng-08
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When a decision-maker must learn a linear combination of correlated unknown attributes by allocating a fixed attention budget across noisy sources, the optimal information-acquisition path is history-independent and identical across all decision problems—provided a simple condition on the prior covariance matrix holds [s:004].
- **The Trick:** The authors show that variance-minimizing strategies for different end dates can be "stringed together" into a single dynamic strategy that minimizes posterior variance at every moment, making the optimal attention path independent of when (or whether) the agent stops [s:005].
- **Counterfactual:** Without this uniform-optimality property, the decision-maker would have to jointly solve for the stopping rule and the attention allocation, and the optimal strategy would depend on the specific payoff function and stopping-time distribution [s:006].

## 1. What Was the Problem?

A decision-maker has access to $K \geq 2$ information sources, each providing noisy signals about a different unknown attribute $\theta_i$, and must allocate a fixed budget of attention across these sources over continuous time until an endogenously chosen stopping point [s:002][s:003]. The payoff-relevant state $\omega$ is a known linear combination $\omega = \alpha_1\theta_1 + \cdots + \alpha_K\theta_K$ of the attributes, which are jointly normal with a known prior covariance matrix $\Sigma$ [s:018]. The core challenge is to characterize the optimal dynamic attention allocation $(\beta_1(t), \ldots, \beta_K(t))$ that minimizes posterior variance of $\omega$ at every point in time, without having to solve for the stopping rule jointly [s:024]. Prior work on dynamic information acquisition with correlated unknowns was largely intractable, leaving a gap for a tractable, exact characterization [s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Dynamic learning about correlated unknowns is generally intractable, so there has been relatively little work in this area [s:013]. Existing models with correlation—such as those based on a single Brownian motion path observed at different points—assume agents can perfectly observe infinitely many attributes and derive correlation from a primitive notion of similarity, which is structurally different from the finite-attribute, flexible-correlation setting here [s:013]. The best-arm identification literature with three or more arms also falls outside the tractable framework because payoffs depend on a multi-dimensional unknown with no sufficient-statistic reduction [s:015]. The key bottleneck was that without a structural condition ensuring that variance-minimizing strategies for different end dates are compatible (i.e., a "uniformly optimal" strategy exists), the problem becomes intractable because strategies for different stopping times conflict with one another [s:006].

## 3. What Solution Worked

The authors prove that under a weak condition on the prior covariance matrix $\Sigma$—specifically, for $K=2$, that $\text{cov}_1 + \text{cov}_2 \geq 0$, and for general $K$, one of three sufficient conditions (perpetual substitutes, perpetual complements, or diagonal dominance)—the optimal strategy is a deterministic, history-independent, multi-stage attention path [s:028][s:042]. For two attributes, the strategy has exactly two stages: first, all attention goes to the attribute with higher prior covariance with $\omega$; then, at a computable switch time $t_i^* = (\text{cov}_i - \text{cov}_j)/(\alpha_j \det(\Sigma))$, attention shifts to a constant proportion $(\alpha_1/(\alpha_1+\alpha_2),\; \alpha_2/(\alpha_1+\alpha_2))$ [s:028][s:029]. For general $K$, the strategy has at most $K$ stages with nested sets of sources, and the final stage always allocates attention proportional to $\alpha$ [s:042]. Crucially, this strategy is robust across all decision problems and all stopping rules [s:004].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the problem as continuous-time attention allocation.** Each source $i$ is a diffusion $dX_i^t = \beta_i(t)\,\theta_i\,dt + \sqrt{\beta_i(t)}\,d\mathcal{B}_i^t$, so devoting $T$ units of attention-time to source $i$ is equivalent to observing the signal $\theta_i + \mathcal{N}(0, 1/T)$ [s:020].
2. **Reduce to variance minimization.** Because the state $\omega$ and all sources are Gaussian, the Blackwell-optimal solution for a fixed end date is to minimize posterior variance of $\omega$ at that date [s:005].
3. **Establish uniform optimality.** Generalizing Greenshtein's result on Blackwell-dominance of signal sequences, the authors show that if variance-minimizing strategies for different end dates are compatible, a single strategy minimizes posterior variance at every moment—making it optimal for every decision problem and every stopping-time distribution [s:005][s:016].
4. **Identify the compatibility condition.** For $K=2$, compatibility holds when $\text{cov}_1 + \text{cov}_2 \geq 0$, which is satisfied whenever attributes are positively correlated or when weights are equal [s:026][s:027]. For general $K$, three sufficient conditions on $\Sigma$ guarantee this [s:035][s:036][s:037].
5. **Compute the switch time and final mixture.** The switch time $t_i^*$ is derived from the prior covariance and payoff weights, and the final attention split is proportional to $\alpha$—both fully determined by $(\Sigma, \alpha)$ without reference to the payoff function or stopping rule [s:028][s:031].

## 5. Concrete Walkthrough / Core Equation

Consider the independent-attributes example from the paper: $(\theta_1, \theta_2) \sim \mathcal{N}(\mu, \begin{psmallmatrix}6 & 0 \\ 0 & 1\end{psmallmatrix})$ with $\omega = \theta_1 + \theta_2$, so $\alpha_1 = \alpha_2 = 1$ [s:032]. We compute $\text{cov}_i = \alpha_i \Sigma_{ii} + \alpha_j \Sigma_{ji}$, find the switch time $t_1^*$, and verify the final attention split. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Prior covariance and payoff weights
Sigma = np.array([[6, 0],
                  [0, 1]], dtype=float)
alpha = np.array([1, 1], dtype=float)

# Compute cov_i = alpha_i * Sigma_ii + alpha_j * Sigma_ji
cov = np.array([
    alpha[0]*Sigma[0,0] + alpha[1]*Sigma[1,0],  # cov_1
    alpha[0]*Sigma[0,1] + alpha[1]*Sigma[1,1]   # cov_2
])
# cov_1 = 1*6 + 1*0 = 6,  cov_2 = 1*0 + 1*1 = 1

# Switch time: t_i* = (cov_i - cov_j) / (alpha_j * det(Sigma))
det_Sigma = np.linalg.det(Sigma)  # 6*1 - 0*0 = 6
i, j = 0, 1  # attribute 1 has higher cov
t_star = (cov[i] - cov[j]) / (alpha[j] * det_Sigma)
# t_star = (6 - 1) / (1 * 6) = 5/6

assert np.isclose(t_star, 5/6), f"Expected 5/6, got {t_star}"

# Final attention split proportional to alpha
beta_final = alpha / alpha.sum()  # (0.5, 0.5)
assert np.allclose(beta_final, [0.5, 0.5]), f"Expected [0.5, 0.5], got {beta_final}"

# Verify posterior covariance at t_star equals identity (symmetric case)
# After time t* on source 1: precision added to theta_1 is t*
# Posterior precision matrix = Sigma^{-1} + t* * e_1 e_1^T
Sigma_inv = np.linalg.inv(Sigma)
post_prec = Sigma_inv + t_star * np.outer([1,0],[1,0])
post_cov = np.linalg.inv(post_prec)
assert np.allclose(post_cov, np.eye(2)), f"Expected identity, got {post_cov}"

print("All checks passed. t* =", t_star, ", final beta =", beta_final)
```

[d:toy_check]

## 6. Verification & Where It Breaks

The characterization is verified through multiple worked examples: independent attributes yield a switch at $t_1^* = 5/6$ with equal final attention [s:032]; correlated attributes delay the switch to $t_1^* = 5/2$ because information about $\theta_1$ also reduces uncertainty about $\theta_2$ [s:033]; unequal payoff weights change both the switch time and the final mixture [s:034]. For $K=2$, the condition $\text{cov}_1 + \text{cov}_2 \geq 0$ is not only sufficient but also necessary for the uniform-optimality property [s:031]. When this condition is violated, the optimal strategy can depend on the stopping rule and payoff function, and the clean history-independent characterization breaks down [s:031][s:006]. For $K > 2$, the three sufficient conditions (perpetual substitutes, perpetual complements, diagonal dominance) are not in general necessary, so there may be prior structures outside these conditions where a uniformly optimal strategy still exists [s:042]. The framework also requires that the payoff-relevant state is a linear combination of the attributes with no residual uncertainty [s:018], and that waiting is costly in the sense that earlier decisions are weakly better [s:023].
