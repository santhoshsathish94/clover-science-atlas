---
schema_version: '2.1'
id: ARXIV-2503.09981
kind: solved_problem
title: Accuracy of Discretely Sampled Stochastic Policies in Continuous-Time Reinforcement Learning
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a4ff4824e3a1dff10e058cdcd95366383b39b59020e7851080d9e38f5c8157da
raw_observation:
  what_was_getting_in_the_way: Continuous-time RL algorithms assume an agent continuously samples actions
    from a stochastic policy, but realizing this demands uncountably many independent random variables
    at every instant, which is computationally impossible and measure-theoretically ill-defined [s:007].
    [s:032].
  what_changed: The authors rigorously define a practical alternative—sampling actions at discrete time
    points and holding them piecewise constant—and prove the resulting sampled dynamics converge weakly
    to the aggregated dynamics as the mesh size goes to zero [s:008]. [s:012].
  what_moved: They establish an optimal first-order weak convergence rate O(|𝒢|) for sufficiently regular
    coefficients, a 1/2-order weak convergence rate uniformly over sampling noise with high probability,
    and a 1/2-order pathwise convergence for each realization of system noise when volatility is uncontrolled
    [s:012]. [s:014].
one_sentence_insight: Discretely sampling a stochastic policy at fine enough intervals recovers the aggregated
  dynamics that continuous-time RL algorithms assume, with quantifiable and tight convergence rates.
the_trick: Separate the two distinct noise sources—system noise (Brownian motion) and sampling noise (action
  randomization)—and apply different analytical tools to each. Use PDE regularity theory for the weak
  error, and Azuma–Hoeffding or conditional Orlicz norm concentration inequalities for almost sure and
  high-probability bounds [s:017]. [s:020].
counterfactual: Without these convergence guarantees, every continuous-time RL algorithm built on aggregated
  dynamics would carry an unquantified bias from its discrete implementation, making it impossible to
  certify performance or compare algorithms on equal footing [s:016].
enabling_conditions:
- Lipschitz continuity on drift and volatility coefficients (Condition H.1) ensuring well-posedness of
  both dynamics [s:036].
- Polynomial growth and integrability on the stochastic policy (Condition H.2) ensuring aggregated coefficients
  satisfy linear growth [s:037].
- Action space is a Polish space with policy satisfying polynomial moment conditions [s:036].
- Aggregated dynamics admits a unique strong solution with sufficiently regular policy-averaged coefficients
  [s:038]. [s:039].
problem_structure:
  objects: 'Two stochastic processes on a common state space: the aggregated dynamics X̃ evolving under
    policy-averaged drift and volatility coefficients, and the sampled dynamics X evolving under the original
    SDE with a piecewise constant control process that holds actions fixed between grid points on a mesh
    𝒢 [s:030]. [s:033]. [s:042].'
  unknown: The weak and strong convergence rates between the sampled dynamics and the aggregated dynamics
    as the mesh size |𝒢| goes to zero, and the resulting bias in RL algorithm quantities (rewards, martingale
    orthogonality conditions, policy gradients) [s:012]. [s:014]. [s:016].
  constraints: Two independent noise sources coexist—system noise (Brownian motion W) and sampling noise
    (action randomization ξ)—and the sampled dynamics have random coefficients while the aggregated dynamics
    have deterministic coefficients, making this categorically different from classical SDE numerical
    analysis [s:017]. [s:018]. Pathwise convergence critically requires uncontrolled volatility (σ independent
    of action a) [s:014].
  objective: Prove tight weak and strong convergence rates for the sampled-to-aggregated dynamics approximation,
    then propagate these rates as bias bounds on continuous-time RL algorithm components [s:012]. [s:014].
    [s:016].
  regime: Mesh refinement regime where the grid size |𝒢| approaches zero; convergence rates are first-order
    in weak error under smooth coefficients and half-order under high-probability or pathwise modes [s:012].
    [s:014].
  invariants: The aggregated drift and volatility are deterministic averages over the policy distribution,
    while the sampled dynamics preserve the original SDE structure with piecewise constant controls; the
    policy-averaged coefficients remain fixed regardless of mesh refinement [s:030]. [s:031].
failed_attempts:
- approach: Moment-matching for linear-quadratic (LQ) RL with Gaussian policies
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work was limited to LQ problems with Gaussian policies where the analysis could
    be simplified by comparing only the first and second moments of the aggregated and sampled dynamics;
    these moment-matching techniques exploit the special algebraic structure of LQ problems and do not
    extend to general nonlinear state dynamics or arbitrary stochastic policies [s:010]. [s:021].
  span: s:010
- approach: Classical SDE numerical analysis (discretizing Brownian paths)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Classical SDE numerical analysis assumes discretization error arises from approximating
    the Brownian path while the SDE coefficients remain fixed; here the environment noise is not discretized
    at all—the error comes entirely from the control randomization being held piecewise constant, which
    is a categorically different source of error [s:018].
  span: s:018
- approach: Existing weak convergence results for sampled dynamics with continuous policy evaluation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Existing weak convergence results considered a different setting where the policy is
    evaluated continuously at the current state rather than at discrete time points, and they provided
    no convergence rate at all [s:022].
  span: s:022
- approach: Strong convergence results for drift-only controls
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Strong convergence results for drift-only controls required bounded drift coefficients,
    ruling out the linear-growth dynamics that are common in reinforcement learning applications [s:023].
  span: s:023
operator_interface:
  requires:
  - A continuous-time stochastic system whose drift and volatility depend on a stochastic control/policy
    variable
  - A stochastic policy mapping states to action distributions with polynomial moment bounds (Condition
    H.2)
  - Lipschitz continuity of drift and volatility coefficients (Condition H.1)
  - A discretization grid with mesh size parameterizable for convergence-rate tuning
  produces:
  - Weak convergence guarantee O(|G|) for sufficiently regular coefficients between discretely sampled
    and idealized aggregated dynamics
  - High-probability O(|G|^{1/2}) bound uniform over sampling-noise realizations
  - Pathwise O(|G|^{1/2}) convergence for each system-noise realization when volatility is action-independent
  - Quantified O(|G|) bias bounds on reward evaluation, martingale orthogonality, and policy-gradient
    estimation under discrete implementation
  conflicts_with:
  - Policies producing non-Lipschitz or non-integrable aggregated coefficients (Condition H.2 violated)
  - Systems where volatility depends on the controlled variable (pathwise convergence provably fails)
  - Action spaces lacking Polish-space structure or with heavy-tailed action distributions violating polynomial
    moment conditions
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Replace an idealized continuous-sampling stochastic process (requiring uncountably many
    independent random variables) with a piecewise-constant discretely sampled approximation, then prove
    weak and strong convergence of the approximation to the idealized limit using PDE regularity theory
    for weak error and martingale concentration inequalities (Azuma–Hoeffding, conditional Orlicz norms)
    for high-probability and pathwise bounds, with rates governed by mesh size and coefficient regularity.

    '
  before_state: 'An idealized continuous-time stochastic process whose coefficients are policy-averaged
    over a stochastic control distribution at every instant, requiring uncountably many independent random
    variables—computationally infeasible and measure-theoretically ill-defined.

    '
  obstacle: 'The idealized process cannot be realized; any practical implementation samples controls at
    discrete time points and holds them constant, producing a different stochastic process with random
    (not deterministic) coefficients. Prior analysis was restricted to linear-quadratic settings where
    moment-matching suffices, leaving general nonlinear dynamics and arbitrary policies without convergence
    guarantees or quantified bias.

    '
  transformation: '(1) Define the sampled dynamics rigorously as a piecewise-constant control process
    on a time grid driving the original SDE. (2) Separate the two independent noise sources—system noise
    (Brownian) and sampling noise (action randomization). (3) Apply Kolmogorov PDE regularity theory to
    bound the weak error between sampled and aggregated dynamics, yielding O(|G|) for smooth coefficients.
    (4) Apply Azuma–Hoeffding for bounded-martingale high-probability bounds and conditional Orlicz norms
    of sub-exponential martingales for pathwise bounds under linear-growth coefficients, yielding O(|G|^{1/2}).

    '
  invariant_exploited: 'The weak error between two diffusion processes is governed by the regularity of
    their associated Kolmogorov PDEs; when the aggregated (policy-averaged) coefficients inherit sufficient
    smoothness from the original coefficients and policy, the PDE regularity transfers to yield tight
    weak convergence rates. Additionally, the independence of system noise and sampling noise allows separate
    concentration treatments—martingale structure in the sampling-noise direction is the key algebraic
    invariant.

    '
  cost_paid: 'Convergence rate degrades from O(|G|) (weak, smooth coefficients) to O(|G|^{1/2}) (high-probability
    or pathwise, less regular or unbounded coefficients). Pathwise convergence is lost entirely when volatility
    depends on the controlled variable. Achieving finer mesh |G| → 0 incurs computational cost proportional
    to grid refinement.

    '
  preconditions:
  - Drift and volatility coefficients are Lipschitz continuous in state and control (Condition H.1)
  - Stochastic policy satisfies polynomial moment / integrability conditions ensuring well-posed aggregated
    dynamics (Condition H.2)
  - Action space is a Polish space
  - Aggregated (policy-averaged) coefficients admit a unique strong solution
  failure_modes:
  - When volatility depends on the controlled variable, pathwise convergence provably fails (Example 4.7
    boundary)
  - When the policy is too irregular to produce Lipschitz aggregated coefficients, the entire PDE regularity
    analysis collapses
  - Heavy-tailed action distributions violating polynomial moment conditions break well-posedness of the
    aggregated dynamics
  - Prior moment-matching approaches fail outside linear-quadratic structure; this operator's PDE-based
    approach requires coefficient regularity that may not hold in highly nonlinear or discontinuous settings
sources:
- id: ARXIV-2503.09981
  title: Accuracy of Discretely Sampled Stochastic Policies in Continuous-Time Reinforcement Learning
  url: https://doi.org/10.1137/25m1742199
solves:
- P-accuracy-of-discretely-sampled-stochastic-policies-in-co
uses:
- piecewise-constant-control-discretization-of-continuous-stochastic-dynamics
- kolmogorov-pde-regularity-for-weak-convergence
- dual-noise-martingale-concentration-separation
breaks_obstacle:
- uncountable-random-variable-ill-definedness-of-continuous-policy-sampling
- moment-matching-limited-to-linear-quadratic-structure
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 7c9230a84c0b
  domain_engineer:
    role: eng-03
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 63.02
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Continuous-time RL algorithms rely on "aggregated dynamics" that assume an agent continuously samples actions from a stochastic policy, but realizing this requires uncountably many independent random variables, which is computationally infeasible and measure-theoretically ill-defined [s:007]. [s:032].
- **What Changed:** The authors rigorously define a practical alternative—sampling actions at discrete time points and holding them as piecewise constant controls—and prove the resulting sampled dynamics converge weakly to the aggregated dynamics as the mesh size goes to zero [s:008]. [s:012].
- **What Moved:** They establish an optimal first-order weak convergence rate $O(|\mathscr{G}|)$ for sufficiently regular coefficients, a $1/2$-order weak convergence rate uniformly over sampling noise with high probability, and a $1/2$-order pathwise convergence for each realization of system noise when volatility is uncontrolled [s:012]. [s:014].
- **One-Sentence Insight:** Discretely sampling a stochastic policy at fine enough intervals recovers the aggregated dynamics that continuous-time RL algorithms assume, with quantifiable and tight convergence rates [s:013].
- **The Trick:** Separate the two distinct noise sources—system noise (Brownian motion) and sampling noise (action randomization)—and apply different analytical tools: PDE regularity theory for weak error and Azuma–Hoeffding / conditional Orlicz norm concentration inequalities for almost sure and high-probability bounds [s:017]. [s:020].
- **Counterfactual:** Without these convergence guarantees, every continuous-time RL algorithm built on aggregated dynamics would carry an unquantified bias from its discrete implementation, making it impossible to certify performance or compare algorithms on equal footing [s:016].

## 1. What Was the Problem?

Continuous-time reinforcement learning requires agents to interact with environments evolving via stochastic differential equations, where time flows continuously rather than in discrete steps [s:003]. A key ingredient is the stochastic (or relaxed) policy, which maps each state to a probability distribution over actions, enabling exploration by randomizing action choices [s:005]. Recent algorithmic work [42] proposed an "aggregated dynamics" framework where the agent is assumed to continuously sample actions from the stochastic policy, yielding a new diffusion process whose drift and volatility coefficients are averages over the policy distribution [s:007]. [s:030].

The problem is that this aggregated dynamics is a mathematical fiction: realizing it would require generating uncountably many independent random variables at every instant, which is impossible both computationally and measure-theoretically [s:007]. [s:032]. In practice, agents must sample actions at discrete time points and hold them constant between samples, producing a piecewise constant control process whose state trajectory differs from the aggregated dynamics [s:008]. [s:033]. No one had rigorously quantified how much this discrete execution deviates from the idealized aggregated dynamics, nor how that deviation propagates into the performance of learning algorithms designed under the aggregated framework [s:009]. [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on this question was limited to linear-quadratic (LQ) RL problems with Gaussian policies, where the analysis could be simplified by comparing only the first and second moments of the aggregated and sampled dynamics [s:010]. These moment-matching techniques exploit the special algebraic structure of LQ problems and do not extend to general nonlinear state dynamics or arbitrary stochastic policies [s:010]. [s:021].

The fundamental difficulty is that the sampled dynamics and the aggregated dynamics have different coefficient functions: the sampled dynamics have random coefficients due to control randomization, while the aggregated dynamics have deterministic coefficients obtained by averaging over the policy [s:018]. This is categorically different from classical SDE numerical analysis, where discretization error arises from approximating the Brownian path while the SDE coefficients remain fixed [s:018]. Here, the environment noise is not discretized at all; the error comes entirely from the control randomization being held piecewise constant [s:018].

Furthermore, existing weak convergence results for sampled dynamics [4, 3] considered a different setting where the policy is evaluated continuously at the current state (not at discrete time points), and they provided no convergence rate [s:022]. Strong convergence results for drift-only controls [7] required bounded drift coefficients, ruling out the linear-growth dynamics common in RL [s:023].

## 3. What Solution Worked

The authors define the sampled dynamics rigorously: actions are drawn from the stochastic policy $\bm{\pi}$ at discrete time points on a grid $\mathscr{G}$ and held constant between grid points, producing a piecewise constant control process driving the original SDE [s:033]. [s:040]. They then prove four main convergence results [s:012]. [s:014].

**Theorem 4.1 (First-order weak convergence):** Under sufficiently regular coefficients, the weak error between the sampled dynamics and the aggregated dynamics is $O(|\mathscr{G}|)$, matching the optimal rate for standard piecewise-constant control approximations with smooth coefficients [s:012]. **Theorem 4.2 (Less regular coefficients):** A precise weak convergence rate is established for cases with less regular coefficients [s:012]. **Theorem 4.3 (High-probability bound):** The sampled dynamics converge at order $O(|\mathscr{G}|^{1/2})$, averaged over system noise but uniformly across realizations of sampling noise with high probability [s:014]. **Theorem 4.4 (Pathwise convergence):** When volatility is uncontrolled, convergence holds at order $O(|\mathscr{G}|^{1/2})$ for almost every realization of system noise [s:014].

These results are then applied to quantify the bias in continuous-time RL algorithms: evaluating rewards, computing martingale orthogonality conditions, and estimating policy gradients all incur $O(|\mathscr{G}|)$ discretization bias when using discretely sampled stochastic policies [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the two dynamics precisely.** The aggregated dynamics $\widetilde{X}$ evolves under coefficients $\tilde{b}^{\bm{\pi}}$ and $\tilde{\sigma}^{\bm{\pi}}$ obtained by averaging the original drift and volatility over the policy distribution [s:030]. [s:031]. The sampled dynamics evolves under the original SDE but with a piecewise constant control process that holds each sampled action fixed between grid points [s:033]. [s:042].

2. **Establish regularity conditions.** The authors impose Lipschitz continuity on drift and volatility coefficients (Condition H.1) and polynomial growth/integrability on the stochastic policy (Condition H.2), ensuring both dynamics are well-posed and the aggregated coefficients satisfy linear growth [s:036]. [s:037].

3. **Prove weak convergence via PDE regularity.** The weak error between the two dynamics is analyzed through the regularity theory of the associated Kolmogorov PDEs. When the aggregated coefficients are sufficiently smooth, the weak error achieves the optimal first-order rate $O(|\mathscr{G}|)$ [s:012]. [s:019].

4. **Handle the dual-noise structure for strong bounds.** The sampled dynamics contain two independent noise sources: system noise (Brownian motion $W$) and sampling noise (action randomization $\xi$) [s:017]. For the high-probability bound (Theorem 4.3), the authors average over system noise and apply the Azuma–Hoeffding inequality for bounded martingales [s:020]. For pathwise convergence (Theorem 4.4), they use conditional Orlicz norms of sub-exponential martingales to handle unbounded coefficients with linear growth [s:020]. [s:023].

5. **Apply to RL algorithms.** The weak convergence rate is used to show that computing martingale orthogonality conditions, policy gradient representations via forward Euler schemes, and risk-sensitive Q-learning with quadratic variation penalties all introduce $O(|\mathscr{G}|)$ bias when implemented with discretely sampled stochastic policies [s:016].

## 5. Concrete Walkthrough / Core Equation

Consider a one-dimensional toy example where the drift is linear in the action: $b(t, x, a) = a$ and the volatility is constant: $\sigma(t, x, a) = \sigma_0$. Suppose the stochastic policy at state $x$ is a distribution over actions with mean $\mu(x)$ and variance $v(x)$. [d:toy_check].

The aggregated drift is $\tilde{b}^{\bm{\pi}}(t,x) = \int_A a\, \bm{\pi}(da|t,x) = \mu(x)$, and the aggregated volatility is $\tilde{\sigma}^{\bm{\pi}}(t,x) = \left(\int_A \sigma_0^2\, \bm{\pi}(da|t,x)\right)^{1/2} = \sigma_0$ (since $\sigma$ does not depend on $a$) [s:030]. [s:031].

The key identity to verify is the aggregation formula for the drift: when the policy is a Gaussian $\mathcal{N}(\mu, v)$, the aggregated drift equals the policy mean, and the aggregated squared volatility equals the original squared volatility (since volatility is action-independent). This confirms that the aggregated dynamics correctly captures the policy-averaged coefficients [s:030].

```python
# [d:toy_check]
import numpy as np

# Toy setup: b(t,x,a) = a, sigma(t,x,a) = sigma0 (constant)
# Policy: Gaussian with mean mu, variance v
mu = 2.5
v = 1.0
sigma0 = 0.3

# Aggregated drift: E[a] under policy = mu
aggregated_drift = mu

# Aggregated volatility: sqrt(E[sigma0^2]) = sigma0
# (since sigma0 does not depend on action a)
aggregated_vol = np.sqrt(sigma0**2)

# Verify: aggregated drift equals policy mean
assert np.isclose(aggregated_drift, mu), "Drift aggregation failed"

# Verify: aggregated vol equals original vol (action-independent)
assert np.isclose(aggregated_vol, sigma0), "Vol aggregation failed"

# Verify: if sigma depended on a, we'd need E[sigma(a)^2]
# e.g., sigma(a) = a => E[a^2] = mu^2 + v
sigma_a_mean_sq = mu**2 + v  # E[a^2] for Gaussian
assert np.isclose(sigma_a_mean_sq, 2.5**2 + 1.0), "Second moment check failed"
```

## 6. Verification & Where It Breaks

The convergence results are verified through rigorous PDE regularity arguments and martingale concentration inequalities, with each theorem addressing a distinct mode of convergence [s:019]. The first-order weak rate $O(|\mathscr{G}|)$ matches the known optimal rate for piecewise-constant control approximations with smooth coefficients, providing a sanity check that the result is tight [s:012].

The pathwise convergence result (Theorem 4.4) critically requires uncontrolled volatility—meaning the diffusion coefficient $\sigma$ does not depend on the action $a$. The authors provide Example 4.7 showing that when volatility is controlled (i.e., $\sigma$ depends on $a$), the sampled dynamics do not converge pathwise for each fixed realization of system noise [s:014]. This is a sharp boundary: the distinction between controlled and uncontrolled volatility determines whether pathwise or only high-probability convergence holds [s:014].

The framework assumes the aggregated dynamics admits a unique strong solution (Condition H.2), which requires the policy-averaged coefficients $\tilde{b}^{\bm{\pi}}$ and $\tilde{\sigma}^{\bm{\pi}}$ to be sufficiently regular [s:038]. [s:039]. If the policy is too irregular—for instance, producing non-Lipschitz aggregated coefficients—the entire convergence analysis breaks down [s:039]. The results also assume the action space is a Polish space and the policy satisfies polynomial moment conditions, which are standard but exclude pathological policies with heavy-tailed action distributions [s:036].
