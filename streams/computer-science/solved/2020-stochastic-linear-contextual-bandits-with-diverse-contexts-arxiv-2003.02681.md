---
schema_version: '2.1'
id: ARXIV-2003.02681
kind: solved_problem
title: Stochastic Linear Contextual Bandits with Diverse Contexts
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: fc1ceeb7f58ed62bb20bc296f35bd00e699c1f20aedd10456199894d46f9301d
one_sentence_insight: When feature vectors under each arm's optimal contexts span
  the full parameter space, exploitation alone provides enough information to achieve
  constant cumulative regret.
the_trick: Reformulate reward estimation as a constrained optimization that expresses
  the current feature vector as a linear combination of previously observed feature
  vectors, selecting the representation with minimum estimation uncertainty. This
  bypasses explicit parameter estimation entirely, letting the learner infer rewards
  directly from past observations whose feature vectors already span the space.
counterfactual: Without the diversity assumption, arms whose feature vectors lie in
  a lower-dimensional subspace force the learner to rely on dummy contexts, keeping
  estimation bias permanently nonzero and reverting regret to logarithmic scaling.
  Sub-optimal arms indistinguishable from optimal ones under all observed contexts
  would require persistent exploration.
enabling_conditions:
- 'Assumption 1.5 (Diverse Contexts): for every arm, feature vectors under its optimal
  contexts span R^d, i.e., lambda_min of the conditional second-moment matrix is strictly
  positive.'
- 'Assumption 1.2 (Minimum Gap): a strictly positive reward gap Delta separates the
  best arm from all sub-optimal arms under every context.'
- 'Assumption 1.4 (i.i.d. or ergodic contexts): contexts are drawn independently from
  a fixed distribution, or at minimum favorable subsets recur with sufficient frequency.'
- Finite context set or bounded context distribution so that the number of distinct
  feature vectors per arm remains manageable.
problem_structure:
  objects: 'K arms, each with an unknown d-dimensional parameter vector theta(a).
    A context c_t arrives stochastically at each round, mapped to a d-dimensional
    feature vector x(a, c_t) per arm. Reward is linear in features: r(a, c) = theta(a)^T
    x(a, c) plus sub-Gaussian noise.'
  unknown: The optimal arm selection policy minimizing cumulative regret R_T, defined
    as the gap between the best-arm reward and the learner's realized reward over
    T rounds.
  constraints: Rewards are noisy linear functions of known feature vectors. Contexts
    arrive i.i.d. from a fixed distribution. The learner must balance exploration
    and exploitation without knowing theta(a). Feature vectors under optimal contexts
    must span R^d (diversity condition).
  objective: Minimize cumulative regret R_T = sum of (best-arm reward minus realized
    reward) over T rounds, ideally achieving a bound independent of T.
  regime: Finite-horizon T rounds with d-dimensional features and K arms. The constant-regret
    regime applies when context diversity and reward gap are fixed; the bound scales
    with K, d, number of contexts n, and Delta^{-2} but not with T.
  invariants: The feature matrix X_t(a) augmented with d dummy unit vectors always
    has full rank d, guaranteeing the constrained optimization is always feasible.
    The minimum eigenvalue of the conditional covariance under optimal contexts is
    a fixed positive constant lambda_0 that does not degrade over time.
failed_attempts:
- approach: LinUCB and similar UCB algorithms treating contexts as passive side information
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods estimate the parameter vector theta(a) globally across
    all contexts, passively reacting to incoming contexts without exploiting their
    geometric structure. This forces frequent exploration of sub-optimal arms to pin
    down parameters, yielding worst-case regret bounds of O(sqrt(T)) or O(log T) that
    ignore any exploitable context diversity.
  span: s:004
- approach: Worst-case regret analysis ignoring context geometry
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior regret bounds treated contexts as structureless, producing
    bounds that scale logarithmically with T even when real-world context diversity
    (e.g., diverse user profiles) could accelerate learning. No prior work formalized
    context diversity as a geometric condition or connected it to regret acceleration.
  span: s:008
operator_interface:
  requires:
  - Feature vectors for each arm under its favorable contexts must span the full ambient
    space (minimum eigenvalue of conditional second-moment matrix strictly positive)
  - A known lower bound on the reward gap between optimal and sub-optimal arms (Delta
    > 0)
  - Contexts drawn i.i.d. (or ergodic with favorable-subset recurrence) from a known
    or estimable distribution
  - Reward function is linear in a known d-dimensional feature map per arm
  produces:
  - Constant (T-independent) expected cumulative regret under diverse contexts
  - Per-round reward estimates and confidence widths derived from a minimum-uncertainty
    linear-combination representation without explicit global parameter estimation
  conflicts_with:
  - Contexts confined to a lower-dimensional subspace for any arm (lambda_min = 0),
    causing dummy-basis dominance and reversion to logarithmic regret
  - Vanishing reward gaps (Delta -> 0) causing the regret bound to diverge
  - Non-linear reward structure in the feature map (linearity is required for the
    constrained representation to be exact)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Reformulate a sequential estimation problem as a constrained minimum-uncertainty
    optimization: express each new observation as a linear combination of past observations
    (plus dummy basis vectors ensuring full rank), then select the representation
    minimizing a quadratic uncertainty form, thereby bypassing explicit global parameter
    estimation and achieving constant regret when past observations span the ambient
    space.

    '
  before_state: 'A sequential decision system with K arms, each associated with an
    unknown d-dimensional parameter vector, facing stochastically arriving contexts
    whose feature vectors may vary. The learner must balance exploration and exploitation
    to minimize cumulative regret.

    '
  obstacle: 'Global parameter estimation forces the learner to explore sub-optimal
    arms frequently to pin down parameters, even when exploitation under favorable
    contexts already provides sufficient information to identify the optimal arm—yielding
    logarithmic regret that ignores exploitable context diversity.

    '
  transformation: 'At each round, for each arm, solve min_beta beta^T N_t^{-1} beta
    subject to X_t beta = x_new, where X_t stacks all previously observed feature
    vectors plus d dummy unit vectors (ensuring full rank), and N_t is the diagonal
    count/weight matrix. The solution beta = N_t X_t^T (X_t N_t X_t^T)^{-1} x_new
    yields a reward estimate r_hat = s^T N_t^{-1} beta and uncertainty sigma = sqrt(beta^T
    N_t^{-1} beta), selecting the arm maximizing r_hat + alpha * sigma.

    '
  invariant_exploited: 'When feature vectors under an arm''s favorable contexts span
    R^d (lambda_min > 0), the minimum-uncertainty representation concentrates weight
    on real observations rather than dummy vectors, causing the estimation bias to
    vanish geometrically—converting the exploration-exploitation tradeoff from logarithmic
    to constant regret.

    '
  cost_paid: 'Per-round O(K d^2) computation for solving the constrained optimization
    across all arms; dependence on Delta^{-2} in the regret bound; requirement of
    d dummy basis vectors per arm inflating the representation matrix; assumption
    of linear reward structure in the feature map.

    '
  preconditions:
  - Feature vectors under each arm's optimal context set span the full d-dimensional
    space (lambda_min of conditional second-moment matrix > 0)
  - Minimum reward gap Delta between optimal and sub-optimal arms is bounded away
    from zero
  - Contexts are i.i.d. or ergodic with favorable subsets recurring sufficiently often
  - Reward is linear in a known d-dimensional feature representation per arm
  failure_modes:
  - If feature vectors for any arm lie in a lower-dimensional subspace (lambda_min
    = 0), dummy vectors dominate the representation and regret reverts to O(log T)
  - If the reward gap Delta vanishes, the Delta^{-2} factor in the regret bound diverges,
    eliminating any constant-regret guarantee
  - If the reward function is non-linear in the feature map, the constrained linear
    representation introduces unbounded approximation bias
sources:
- id: ARXIV-2003.02681
  title: Stochastic Linear Contextual Bandits with Diverse Contexts
  url: https://arxiv.org/abs/2003.02681
solves:
- P-stochastic-linear-contextual-bandits-with-diverse-contex
uses:
- constrained-minimum-uncertainty-representation
- dummy-basis-full-rank-ensurance
- frame-based-error-isolation
breaks_obstacle:
- context-blind-global-parameter-estimation
- forced-exploration-under-structured-contexts
depends_on: []
combines_with:
- ARXIV-2010.01079
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 57.95
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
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
- **One-Sentence Insight:** When contexts are sufficiently diverse—meaning the feature vectors associated with each arm's optimal contexts span $\mathbb{R}^d$—the learner can exploit information from exploitation to shorten exploration, achieving **constant** cumulative regret instead of logarithmic regret [s:002][s:006].
- **The Trick:** Reformulate reward estimation as a constrained optimization problem: express the current feature vector $\xv(a,c_t)$ as a linear combination of previously observed feature vectors, then estimate the reward directly from past observations without ever estimating $\thetav(a)$ explicitly [s:030][s:031].
- **Counterfactual:** Without the diversity assumption (Assumption 1.5), arms that are sub-optimal under all contexts would require $O(\log T)$ exploration to distinguish them from optimal arms, making constant regret impossible [s:018].

## 1. What Was the Problem?
In stochastic linear contextual bandits, a learner faces $K$ arms with unknown $d$-dimensional parameter vectors $\thetav(a)$, observes a random context $c_t$, pulls an arm, and receives reward $r(a_t, c_t) = \thetav^\TT(a_t)\xv(a_t, c_t) + \eta_t$ [s:011][s:012]. The goal is to minimize cumulative regret $R_T = \sum_{t=1}^T r(a_t^*, c_t) - \sum_{t=1}^T y_t$ [s:021]. Prior work treated contexts as structureless side information, yielding worst-case bounds that ignored any exploitable structure [s:004]. The key question: can the natural diversity of real-world contexts—such as diverse user profiles in recommendation systems—be leveraged to reduce regret? [s:005][s:006]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing algorithms like LinUCB treat contexts as part of the uncontrollable environment, passively reacting to incoming contexts without exploiting their structure [s:004][s:037]. This yields regret bounds that scale with $\sqrt{T}$ or $\log T$, reflecting a worst-case scenario where context diversity is ignored [s:004]. The bottleneck is that these methods estimate $\thetav(a)$ globally across all contexts, forcing the learner to explore sub-optimal arms frequently to pin down parameters, even when exploitation under favorable contexts already provides rich information [s:006][s:018]. No prior work formalized context diversity as a geometric condition or connected it to regret acceleration [s:008].

## 3. What Solution Worked
The authors propose **LinUCB-d**, a UCB-type algorithm that reformulates reward estimation via a constrained optimization: for each arm $a$, express $\xv(a,c_t) = \Xv_t(a)\betav$ where $\Xv_t(a)$ contains all previously observed feature vectors plus $d$ dummy unit vectors, and minimize $\betav^\TT \Nv_t^{-1}(a) \betav$ to select the representation with least estimation uncertainty [s:028][s:030][s:032]. The key assumption enabling constant regret is **Assumption 1.5 (Diverse Contexts):** for every arm $a$, the feature vectors under its optimal contexts $\Cc_a$ span $\mathbb{R}^d$, quantified by $\lambda_{\min}(\mathbb{E}[\xv(a,c)\xv(a,c)^\TT | c \in \Cc_a]) > 0$ [s:014][s:018]. Under uniform finite contexts, the expected regret is bounded by $O\left(Kdn^2 + \frac{dn(K+\delta^2)}{\Delta^2} \log\left(\frac{dn(K+\delta^2)}{\Delta^2}\right)\right)$ where $\delta = l\sqrt{d/\lambda_0}$—a constant independent of $T$ [s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize** with $d$ dummy contexts providing unit vectors scaled by $l$, ensuring $\Xv_t(a)$ always has full rank [s:023][s:028].
2. **At each round**, observe $c_t$, compute $\betav_t(a) = \Nv_t(a)\Xv_t^\TT(a)\Vv_t^{-1}(a)\xv(a,c_t)$, which solves the minimum-uncertainty representation problem [s:028][s:030].
3. **Estimate reward** as $\hat{r}_t(a) = \sv_t^\TT(a)\Nv_t^{-1}(a)\betav_t(a)$ and uncertainty as $\hat{\sigma}_t(a) = \sqrt{\betav_t^\TT(a)\Nv_t^{-1}(a)\betav_t(a)}$ [s:028].
4. **Pull arm** $a_t = \arg\max_a \hat{r}_t(a) + \alpha_t \hat{\sigma}_t(a)$ with $\alpha_t = ls + \sqrt{(2+d)\log f(t)}$ [s:028][s:027].
5. **Diversity ensures** that once arm $a$ is pulled under $d$ diverse contexts in $\Cc_a$, the feature vectors span $\mathbb{R}^d$, making $\betav_t(a)$ concentrate weight on real observations rather than dummy contexts [s:018][s:033].
6. **Frame-based analysis** isolates error events per frame, bounding the frequency of bad decisions via the optimality of the constrained estimator [s:010][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider $K=2$ arms, $d=2$ dimensions, and a finite context set with 4 contexts. Arm 1 is optimal under contexts $c_1, c_2$ with feature vectors $\xv(1,c_1) = [1, 0]^\TT$ and $\xv(1,c_2) = [0, 1]^\TT$ (spanning $\mathbb{R}^2$). Arm 2 is optimal under $c_3, c_4$. The diversity parameter $\lambda_0 = 1$ since the feature vectors are orthonormal. After pulling arm 1 under both $c_1$ and $c_2$, the matrix $\Xv_t(1)$ includes these plus dummy vectors, and any new context's feature vector can be represented as a linear combination with low uncertainty. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Setup: K=2 arms, d=2 dimensions
d = 2
# Arm 1 optimal contexts: feature vectors span R^2
xv_arm1_c1 = np.array([1.0, 0.0])
xv_arm1_c2 = np.array([0.0, 1.0])

# Dummy contexts (unit vectors scaled by l=1)
dummy_vectors = np.eye(d)

# Build Xv_t(1) after observing both contexts + dummies
Xv_t = np.column_stack([xv_arm1_c1, xv_arm1_c2, dummy_vectors[:, 0], dummy_vectors[:, 1]])

# N_t: diagonal with counts (assume each real context pulled once, dummies have weight 1)
N_t = np.diag([1, 1, 1, 1]).astype(float)

# New context for arm 1: e.g., xv = [0.5, 0.7]
xv_new = np.array([0.5, 0.7])

# Solve: min beta^T N_t^{-1} beta s.t. Xv_t beta = xv_new
# Solution: beta = N_t Xv_t^T (Xv_t N_t Xv_t^T)^{-1} xv_new
V_t = Xv_t @ N_t @ Xv_t.T
beta = N_t @ Xv_t.T @ np.linalg.inv(V_t) @ xv_new

# Verify constraint is satisfied
assert np.allclose(Xv_t @ beta, xv_new), "Constraint violated"

# Verify diversity: lambda_min of E[xv xv^T | c in Cc_1] > 0
# With orthonormal vectors, covariance is identity
cov_arm1 = 0.5 * np.outer(xv_arm1_c1, xv_arm1_c1) + 0.5 * np.outer(xv_arm1_c2, xv_arm1_c2)
lambda_min = np.linalg.eigvalsh(cov_arm1).min()
assert lambda_min > 0, "Diversity assumption violated"
assert np.isclose(lambda_min, 0.5), f"Expected 0.5, got {lambda_min}"
```

[d:toy_check]

## 6. Verification & Where It Breaks
The constant regret bound holds under **Assumption 1.5** (diverse contexts spanning $\mathbb{R}^d$) and **Assumption 1.2** (minimum reward gap $\Delta > 0$) [s:014]. If contexts are not diverse—e.g., all feature vectors for an arm lie in a lower-dimensional subspace—then $\lambda_{\min} = 0$, the dummy contexts dominate the representation, and the bias never vanishes, reverting to logarithmic regret [s:018][s:033]. The bound also depends on $\Delta^{-2}$, so vanishing reward gaps degrade performance [s:040]. The i.i.d. context assumption (1.4) can be relaxed to ergodicity, but requires favorable subsets to recur frequently [s:017]. The analysis extends from uniform finite contexts to general distributions, reducing the $n$-dependence to a constant [s:041].
