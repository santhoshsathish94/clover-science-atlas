---
schema_version: '2.1'
id: W2135194391
kind: solved_problem
title: An Introduction to MCMC for Machine Learning
year: 2003
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f5599db58fec300b688eb7c4e11b70830f27e284e3698b8cd8cb4135bc5fc729
one_sentence_insight: MCMC solves intractable high-dimensional integration and optimisation
  by constructing a Markov chain whose stationary distribution equals the target,
  eliminating the need to evaluate normalising constants.
the_trick: Design a stochastic transition kernel T that satisfies irreducibility,
  aperiodicity, and detailed balance with respect to the target p(x), guaranteeing
  convergence to p(x) as the chain's invariant distribution. The Metropolis-Hastings
  acceptance rule A(x, x*) = min{1, p(x*)q(x|x*) / p(x)q(x*|x)} automatically enforces
  detailed balance using only ratios of p, so the unknown normalising constant cancels
  out entirely.
counterfactual: Without MCMC, one must rely on rejection sampling (whose bounding
  constant M explodes in high dimensions, making acceptance probability 1/M vanishingly
  small) or importance sampling (whose proposal quality degrades catastrophically
  as dimensionality increases), both of which become infeasible for realistic high-dimensional
  problems.
enabling_conditions:
- The target distribution p(x) is known up to a proportionality constant (normalising
  constant cancels in acceptance ratios).
- The transition kernel T is irreducible and aperiodic, ensuring the chain converges
  to a unique invariant distribution.
- Detailed balance holds with respect to p(x), which the MH acceptance rule guarantees
  by construction.
- The proposal distribution q(x*|x) has support that includes the support of p(x),
  ensuring irreducibility.
problem_structure:
  objects: Probability distributions p(x) over high-dimensional state spaces X, Markov
    transition kernels T, proposal distributions q(x*|x), and auxiliary variables
    (momentum u for HMC, slice variable u for slice sampling).
  unknown: Posterior expectations, marginal likelihoods, or global optima of p(x)
    in high-dimensional spaces where direct integration or exhaustive search is intractable.
  constraints: The normalising constant of p(x) is unknown or intractable; p(x) is
    only available up to proportionality; the state space may be continuous, unbounded,
    or combinatorially large.
  objective: Generate samples whose empirical distribution converges to p(x), or concentrate
    on the set of global maxima of p(x) (for optimisation via simulated annealing).
  regime: High-dimensional spaces where classical sampling methods (rejection, importance
    sampling) break down; asymptotic regime where chain length tends to infinity for
    convergence guarantees.
  invariants: The detailed balance condition p(x) T(x'|x) = p(x') T(x|x') is the conserved
    quantity that guarantees p(x) remains the invariant distribution of the chain
    throughout its evolution.
failed_attempts:
- approach: Rejection sampling
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Rejection sampling requires finding a proposal q(x) and a constant
    M such that p(x) ≤ Mq(x) over the entire space; when M is too large the acceptance
    probability 1/M becomes impractically small, making the method infeasible in high-dimensional
    scenarios.
  span: s:006
- approach: Importance sampling
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Importance sampling rewrites integrals using weights w(x) = p(x)/q(x),
    but as the dimension of x increases it becomes progressively harder to find a
    suitable proposal q(x) from which to draw samples, causing weight degeneracy.
  span: s:008
- approach: Adaptive importance sampling
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even when one adapts parameters θ of a parameterised proposal q(x,
    θ) during simulation, it is often impossible to obtain proposal distributions
    that are simultaneously easy to sample from and good approximations of p(x).
  span: s:009
operator_interface:
  requires:
  - A target distribution known up to an unknown proportionality constant (unnormalised
    density evaluable pointwise)
  - A proposal kernel whose support covers the support of the target (irreducibility
    condition)
  - Ability to evaluate the target density at proposed states (no oracle needed for
    normalisation)
  produces:
  - Asymptotically correlated samples whose empirical distribution converges to the
    target distribution
  - A mechanism to convert intractable integrals into sample averages over chain states
  - Under a cooling schedule, concentration on the set of global optima of the target
  conflicts_with:
  - Proposal kernel variance too large (acceptance rate collapses to zero) or too
    small (chain mixes exponentially slowly)
  - Target support not covered by proposal support (irreducibility violated, chain
    trapped in subset)
  - Finite-space mixing guarantees do not extend to unbounded or continuous spaces
    without minorisation conditions
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: markov_chain_invariant_distribution_sampling
  abstract_form: 'Construct a stochastic transition kernel satisfying detailed balance
    with respect to an unnormalised target density, so that the kernel''s unique invariant
    distribution equals the target, enabling approximate sampling via long-run chain
    visits without ever computing the normalisation constant.

    '
  before_state: 'A target distribution p(x) over a high-dimensional space X, known
    only up to an unknown proportionality constant, for which direct sampling or exhaustive
    integration is infeasible.

    '
  obstacle: 'Classical sampling methods (rejection, importance) require either a globally
    bounding envelope M·q(x) ≥ p(x) or a globally well-matched proposal q(x); both
    degrade catastrophically as dimensionality increases, making the acceptance rate
    or effective sample size vanish exponentially.

    '
  transformation: 'Design a Markov transition kernel K(x''|x) = q(x''|x)·A(x,x'')
    where the acceptance ratio A(x,x'') = min{1, p(x'')q(x|x'') / [p(x)q(x''|x)]}
    cancels the unknown normalisation constant, guaranteeing detailed balance p(x)K(x''|x)
    = p(x'')K(x|x'') and hence p as the invariant distribution.

    '
  invariant_exploited: 'Detailed balance (a local reversibility condition) is sufficient
    to guarantee the global invariant distribution; the unknown normalisation constant
    cancels in the ratio A(x,x''), making the acceptance rule depend only on density
    ratios.

    '
  cost_paid: 'Sequential correlation between successive samples (effective sample
    size < nominal sample size); mixing time grows with dimensionality and depends
    critically on proposal scale; no finite-sample convergence guarantee without minorisation
    or spectral-gap conditions.

    '
  preconditions:
  - Target density evaluable pointwise (up to a constant) at any proposed state
  - Proposal kernel support must include the target support (irreducibility)
  - Aperiodicity ensured by non-zero rejection probability (automatic under MH)
  failure_modes:
  - Proposal variance too large yields near-zero acceptance rate; too small yields
    diffusive slow mixing (both observed with Gaussian proposals of varying scale)
  - Simulated annealing variant requires each temperature kernel to mix within its
    residence time; fails on multimodal or non-compact spaces without exponential
    mixing guarantees
  - Gradient-based extensions (HMC) face a step-size vs. trajectory-length tradeoff;
    large steps reject, small steps require many evaluations
  - Gibbs sampler sub-case requires closed-form full conditionals; when unavailable,
    must fall back to MH-within-Gibbs, reintroducing proposal tuning burden
sources:
- id: W2135194391
  title: An Introduction to MCMC for Machine Learning
  url: https://doi.org/10.1023/a:1020281327116
solves:
- P-an-introduction-to-mcmc-for-machine-learning
uses:
- markov-chain-detailed-balance-sampling
- stochastic-proposal-accept-rejection
breaks_obstacle:
- high-dimensional-intractable-normalisation
- global-envelope-or-proposal-failure
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bee6463f877f
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 63.18
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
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
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MCMC solves the intractable integration and optimisation problems that arise in Bayesian inference, physics, and machine learning by constructing a Markov chain whose invariant distribution equals the target distribution, so that samples drawn from the chain mimic samples drawn from the target [s:009][s:010].
- **The Trick:** Design a stochastic transition kernel $T$ that satisfies irreducibility, aperiodicity, and detailed balance with respect to the target $p(x)$, guaranteeing that the chain converges to $p(x)$ as its invariant distribution without ever needing to evaluate the normalising constant of $p(x)$ [s:010][s:013].
- **Counterfactual:** Without MCMC, one is forced to rely on rejection sampling (impractical in high dimensions because bounding $p(x)/q(x)$ with a finite constant $M$ becomes infeasible) or importance sampling (which degrades severely as dimensionality increases and a good proposal $q(x)$ becomes impossible to find) [s:006][s:009].

## 1. What Was the Problem?
MCMC techniques are applied to solve integration and optimisation problems in large-dimensional spaces, which play a fundamental role in machine learning, physics, statistics, econometrics, and decision analysis [s:003]. In Bayesian inference, one must compute posterior expectations and marginal likelihoods that involve integrals over high-dimensional parameter spaces where the normalising constant is unknown or intractable [s:003]. In optimisation, the goal is to extract the solution that minimises an objective function from a large, possibly continuous and unbounded, set of feasible solutions, which is too computationally expensive to solve by exhaustive comparison [s:004]. Penalised likelihood model selection compounds the difficulty because the initial set of candidate models can be very large, and many are of no interest, wasting computing resources [s:004]. The core challenge is that direct sampling from the target distribution $p(x)$ is often impossible when $p(x)$ is only known up to a proportionality constant, especially in high-dimensional spaces [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Rejection sampling requires finding a proposal $q(x)$ and a constant $M$ such that $p(x) \leq Mq(x)$ over the entire space $\mathcal{X}$. When $M$ is too large, the acceptance probability $\Pr(x \text{ accepted}) = 1/M$ becomes too small, making the method impractical in high-dimensional scenarios [s:006]. Importance sampling rewrites the integral using importance weights $w(x) = p(x)/q(x)$, but as the dimension of $x$ increases, it becomes harder to obtain a suitable $q(x)$ from which to draw samples [s:008]. Even with adaptive importance sampling—where one adapts parameters $\theta$ of a parameterised $q(x, \theta)$ during simulation—it is often impossible to obtain proposal distributions that are both easy to sample from and good approximations of $p(x)$ at the same time [s:009]. The fundamental bottleneck is that all classical methods require either a globally bounding envelope or a globally well-matched proposal, both of which fail catastrophically in high dimensions [s:006][s:009].

## 3. What Solution Worked
MCMC generates samples $x^{(i)}$ while exploring the state space $\mathcal{X}$ using a Markov chain mechanism constructed so that the chain spends more time in the most important regions, and the samples mimic draws from the target distribution [s:009]. The Metropolis-Hastings (MH) algorithm achieves this by proposing a candidate $x^\star$ from a proposal $q(x^\star \mid x^{(i)})$ and accepting it with probability $A(x^{(i)}, x^\star)$, which ensures detailed balance [s:012][s:013]. The Gibbs sampler is a special case where full conditionals $p(x_j \mid x_{-j})$ serve as proposals, yielding an acceptance probability of exactly 1 [s:018]. Simulated annealing modifies the MH kernel by introducing a cooling schedule $T_i \to 0$, so the invariant distribution concentrates on the set of global maxima of $p(x)$ [s:015]. Hybrid Monte Carlo introduces auxiliary momentum variables $u$ and uses gradient information $\Delta(x) = \partial \log p(x)/\partial x$ with "frog leap" dynamics to propose distant moves with high acceptance [s:021]. Slice sampling introduces an auxiliary variable $u \in \mathbb{R}$ to construct an extended target $p^\star(x, u)$ and samples uniformly from the region $\mathcal{A} = \{x; p(x) \geq u\}$ [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Construct a Markov chain with the target as its invariant distribution.** Choose a stochastic transition matrix $T$ that is irreducible (every state reachable from every other state) and aperiodic (no trapped cycles), and that satisfies detailed balance: $p(x^{(i)}) T(x^{(i)} \mid x^{(i-1)}) = p(x^{(i-1)}) T(x^{(i)} \mid x^{(i-1)})$ [s:010].
2. **Implement the Metropolis-Hastings acceptance rule.** Propose $x^\star \sim q(x^\star \mid x^{(i)})$, compute $A(x^{(i)}, x^\star) = \min\left\{1, \frac{p(x^\star) q(x^{(i)} \mid x^\star)}{p(x^{(i)}) q(x^\star \mid x^{(i)})}\right\}$, and accept or reject accordingly; by construction $K_{\text{MH}}$ satisfies detailed balance, so $p(x)$ is the invariant distribution [s:012][s:013].
3. **Ensure convergence conditions.** Aperiodicity follows automatically because rejection is always possible; irreducibility is ensured by requiring the support of $q(\cdot)$ to include the support of $p(\cdot)$, yielding asymptotic convergence [s:013].
4. **Specialise to Gibbs sampling when full conditionals are available.** Use $p(x_j \mid x_{-j})$ as the proposal for coordinate $x_j$; the acceptance probability collapses to 1, so every proposal is accepted [s:018].
5. **Extend to simulated annealing for global optimisation.** Replace the invariant distribution $p(x)$ with a sequence $p_i(x) \propto p(x)^{1/T_i}$ where $T_i \to 0$; under weak regularity assumptions, $p_\infty(x)$ concentrates on the set of global maxima [s:015].
6. **Use gradient-based proposals (HMC) for correlated targets.** Introduce momentum $u \sim \mathcal{N}(0, I_{n_x})$, take $L$ "frog leaps" using $\Delta(x) = \partial \log p(x)/\partial x$ and step-size $\rho$, then accept/reject via MH on the augmented density $p(x, u) = p(x)\mathcal{N}(u; 0, I_{n_x})$ [s:021].

## 5. Concrete Walkthrough / Core Equation
We verify the detailed balance condition for the Metropolis-Hastings acceptance probability on a concrete two-state discrete example. Consider a target distribution $p = (0.3, 0.7)$ over states $\{x_1, x_2\}$ and a symmetric proposal $q(x_j \mid x_i) = 0.5$ for all $i \neq j$. The MH acceptance probability from $x_1$ to $x_2$ is $A(x_1, x_2) = \min\{1, \frac{p(x_2) q(x_1 \mid x_2)}{p(x_1) q(x_2 \mid x_1)}\} = \min\{1, 0.7/0.3\} = 1$. The acceptance probability from $x_2$ to $x_1$ is $A(x_2, x_1) = \min\{1, \frac{p(x_1) q(x_2 \mid x_1)}{p(x_2) q(x_1 \mid x_2)}\} = \min\{1, 0.3/0.7\} = 3/7$. The transition kernel is $K(x_1, x_2) = q(x_2 \mid x_1) \cdot A(x_1, x_2) = 0.5 \cdot 1 = 0.5$ and $K(x_2, x_1) = q(x_1 \mid x_2) \cdot A(x_2, x_1) = 0.5 \cdot 3/7 = 3/14$. Detailed balance requires $p(x_1) K(x_1, x_2) = p(x_2) K(x_2, x_1)$, i.e., $0.3 \times 0.5 = 0.7 \times 3/14$, which gives $0.15 = 0.15$. ✓ [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Target distribution and symmetric proposal for a 2-state chain
p = np.array([0.3, 0.7])
q_sym = 0.5  # q(x_j | x_i) for i != j

# MH acceptance probabilities
A_12 = min(1.0, (p[1] * q_sym) / (p[0] * q_sym))  # from x1 to x2
A_21 = min(1.0, (p[0] * q_sym) / (p[1] * q_sym))  # from x2 to x1

# Transition kernel entries (off-diagonal)
K_12 = q_sym * A_12
K_21 = q_sym * A_21

# Verify detailed balance: p(x1)*K(x1,x2) == p(x2)*K(x2,x1)
lhs = p[0] * K_12
rhs = p[1] * K_21
assert np.isclose(lhs, rhs), f"Detailed balance violated: {lhs} != {rhs}"
# Both sides equal 0.15
assert np.isclose(lhs, 0.15), f"Expected 0.15, got {lhs}"
```

## 6. Verification & Where It Breaks
The MH algorithm's convergence to $p(x)$ is guaranteed asymptotically under irreducibility and aperiodicity, as proved via the detailed balance condition $p(x^{(i)}) K_{\text{MH}}(x^{(i+1)} \mid x^{(i)}) = p(x^{(i+1)}) K_{\text{MH}}(x^{(i)} \mid x^{(i+1)})$ [s:013]. For uniform (geometric) convergence, minorisation conditions can be applied when the space $\mathcal{X}$ is small, for example bounded in $\mathbb{R}^n$ [s:013]. The method breaks down in practice when the proposal distribution $q(x^\star \mid x)$ is poorly designed: if its variance is too large, acceptance rates collapse; if too small, the chain mixes extremely slowly, as illustrated by the three Gaussian proposals of different variances [s:014]. For simulated annealing, convergence to global maxima requires that for each $T_i$, the homogeneous Markov transition kernel mixes quickly enough, and most results are restricted to finite or compact continuous spaces [s:016]. In hybrid Monte Carlo, large step-sizes $\rho$ result in low acceptance rates, while small step-sizes require many leapfrog steps $L$, creating a simulation tradeoff [s:021]. The Gibbs sampler breaks down when full conditionals are not available in closed form, requiring MH steps to be embedded within the Gibbs algorithm [s:018].
