---
schema_version: '2.1'
id: ARXIV-2202.06105
kind: solved_problem
title: On Federated Learning with Energy Harvesting Clients
year: 2022
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9837e8464b77822e49b4bba39836cd45ae6e700fafceb67189c4049d007c9be3
one_sentence_insight: Scaling the SGD learning rate as the square root of the number
  of available clients per round recovers optimal convergence despite random energy-harvesting-driven
  client availability.
the_trick: Derive a convergence upper bound as an explicit function of both the learning
  rate η_t and the time-varying client count n_t, then minimize that bound over η_t
  to discover the optimal scaling law η_t ∝ √n_t. For local SGD, enhance the perturbed
  iterate framework with a virtual model sequence that decouples the K local steps,
  enabling a non-trivial (n_t, η_t)-dependent bound despite biased gradient estimates.
counterfactual: Without the √n_t scaling, a scheduler producing highly variable client
  counts degrades the convergence coefficient by a factor of √(n_max/n_min), making
  uniform client scheduling essential for matching constant-client parallel SGD rates.
enabling_conditions:
- IID local datasets across all clients
- L-smooth loss with bounded stochastic gradient variance σ²
- Battery energy queue with finite capacity E_max and IID Bernoulli arrivals of mean
  λ_i
- Fixed duration between consecutive FL rounds with normalized unit energy cost per
  participation
- Ability to schedule or select clients to maximize n_min (e.g., via myopic queue-length
  policy)
problem_structure:
  objects: A global model x in R^d, M energy-harvesting clients each with a stochastic
    battery queue E_i(t), a time-varying set of available clients N_t, and a learning
    rate schedule {η_t}.
  unknown: The optimal learning rate schedule η_t as a function of n_t that minimizes
    the convergence upper bound on (1/T) Σ E‖∇f(x_t)‖² for non-convex losses.
  constraints: Client availability N_t is exogenously determined by stochastic energy
    arrivals and battery dynamics, creating temporally correlated variation in n_t;
    energy causality and finite battery capacity E_max impose hard feasibility constraints
    on participation.
  objective: Minimize the convergence upper bound on the average expected squared
    gradient norm, expressed as a function of η_t and n_t, over all admissible learning
    rate schedules.
  regime: Finite-horizon T-round federated learning with non-convex losses, arbitrary
    (non-IID in time) client availability sequences, and n_min growing with T.
  invariants: The convergence coefficient depends on n_max/n_min rather than the full
    distribution of n_t, making the ratio of extreme client counts the key invariant
    governing degradation.
failed_attempts:
- approach: Standard FL convergence analysis assuming a fixed or known number of participating
    clients per round
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior FL convergence analyses assumed a fixed number of participating
    clients per round, so they could not handle the case where n_t varies arbitrarily
    over time due to stochastic energy harvesting, breaking the uniform-participation
    assumption underlying their bounds.
  span: s:017
- approach: Standard perturbation-based analysis for local SGD with uniform client
    participation
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: For local SGD, gradient estimates after the first local step become
    biased, and having a varying n_t means different rounds are heterogeneous in averaging
    these biased SGD steps with varying variances, which cannot be easily handled
    when bounding the convergence rate using standard perturbation techniques.
  span: s:030
operator_interface:
  requires:
  - A distributed optimization process where the number of active participants per
    round varies stochastically over time
  - A parameterized convergence upper bound expressible as a function of both step
    size and participant count
  - Smoothness (L-Lipschitz gradient) and bounded-variance assumptions on the per-participant
    objective
  produces:
  - An optimal step-size schedule eta_t proportional to sqrt(n_t) that recovers O(1/sqrt(n_min
    * T)) convergence
  - A scheduling principle that maximizing n_min (uniform participation) minimizes
    the convergence coefficient sqrt(n_max / n_min)
  conflicts_with:
  - Non-IID local data distributions across participants (IID assumption required)
  - Systems where the minimum participant count n_min is unbounded away from zero
    (coefficient degrades)
  - Local SGD with large K where the additional sqrt(30)*K*L*eta^2*n_min constant
    term dominates
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Derive a convergence upper bound as a joint function of step size
    and a time-varying resource-availability parameter, then minimize over the step-size
    schedule to obtain an optimal scaling law that ties step size to the square root
    of availability.

    '
  before_state: 'A distributed iterative optimization process where the number of
    active contributors per round fluctuates stochastically and is temporally correlated,
    with no known convergence guarantee under arbitrary availability sequences.

    '
  obstacle: 'Standard convergence analyses assume a fixed or known number of contributors
    per round; when the count varies arbitrarily, gradient estimates become biased
    and heterogeneous across rounds, breaking uniform perturbation-based bounding
    techniques.

    '
  transformation: 'Parameterize the convergence bound as an explicit function of both
    the step-size schedule {eta_t} and the availability sequence {n_t}, then analytically
    minimize this bound over {eta_t} to discover the optimal scaling eta_t ~ sqrt(n_t
    / T), which equalizes the contribution of each round to the overall convergence
    rate.

    '
  invariant_exploited: 'The smoothness and bounded-variance structure of the objective
    ensures that the convergence bound decomposes additively into terms that are monotone
    in eta_t and in 1/(eta_t * n_t), creating a convex trade-off whose minimum is
    found by setting the two terms equal—yielding the sqrt(n_t) scaling.

    '
  cost_paid: 'Requires knowledge of n_t at each round (the current availability count
    must be observable before setting the step size); the bound carries constants
    involving the local-step count K and smoothness L that can tighten the guarantee;
    the analysis assumes IID data across contributors.

    '
  preconditions:
  - The number of active contributors n_t is observable at the start of each round
  - Per-contributor objectives satisfy L-smoothness and bounded gradient variance
    sigma^2
  - The availability sequence {n_t} is arbitrary (no stationarity or mixing-time assumption
    needed)
  - For local SGD, the number of local steps K is fixed and known
  failure_modes:
  - Non-IID data distributions across contributors invalidate the unbiased-gradient
    assumption in the bound derivation
  - If n_min is very small relative to n_max, the sqrt(n_max/n_min) coefficient degrades
    convergence despite the optimal step-size scaling
  - For large K in local SGD, the additional KL-dependent constant in the denominator
    can dominate, requiring careful joint tuning of eta and K
  - The framework assumes unit energy cost per participation and fixed inter-round
    duration; variable costs or irregular timing break the availability model
sources:
- id: ARXIV-2202.06105
  title: On Federated Learning with Energy Harvesting Clients
  url: https://arxiv.org/abs/2202.06105
solves:
- P-on-federated-learning-with-energy-harvesting-clients
uses:
- perturbed-iterate-analysis
- stochastic-approximation-with-varying-participation
- bound-minimization-over-schedule
breaks_obstacle:
- heterogeneous-participant-count-convergence
- temporally-correlated-stochastic-availability
depends_on: []
combines_with:
- W2912934387
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.17
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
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
- **One-Sentence Insight:** When federated learning clients are powered by random energy harvesting, tying the SGD learning rate to the square root of the number of available clients per round—$\eta_t = \eta\sqrt{n_t / T}$—recovers the same $\mathcal{O}(1/\sqrt{n_{\min} T})$ convergence rate as constant-client parallel SGD [s:025].
- **The Trick:** Derive a convergence upper bound as a general function of both the learning rate $\eta_t$ and the time-varying client count $n_t$, then minimize over $\eta_t$ to discover the optimal scaling law $\eta_t \sim \mathcal{O}(\sqrt{n_t})$ [s:025].
- **Counterfactual:** Without this scaling, a scheduler that produces highly variable client counts (large $n_{\max}/n_{\min}$ ratio) degrades the convergence coefficient by a factor of $\sqrt{n_{\max}/n_{\min}}$, making uniform client scheduling essential [s:026].

## 1. What Was the Problem?

Federated learning (FL) trains a global model across many distributed edge clients by solving an empirical risk minimization problem $\min_{x} \sum_{i=1}^{M} \frac{D_i}{D} f_i(x)$ [s:009][s:010]. When these clients are powered by energy harvesting (EH) from ambient sources like solar or wind, their availability to participate in any FL round is no longer guaranteed—it depends on whether they have stored enough energy in their battery queues [s:004][s:007]. The energy queue at each client evolves stochastically: $E_i(t+1) = \min\{(E_i(t) - \mathbb{1}\{i \in \mathcal{N}_t\}) + A_i(t),\, E_{\max}\}$, where $A_i(t)$ is an IID Bernoulli arrival with mean $\lambda_i$ [s:016]. This means the set of participating clients $\mathcal{N}_t$ changes every round in a temporally correlated way, because clients that just consumed energy are less likely to have enough for the next round [s:005][s:007]. The core problem is that standard FL convergence theory assumes a fixed or known set of participants, and cannot handle this exogenous, stochastic, and temporally coupled variation in client availability [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is the **coupled temporal correlation** between the FL learning process and the EH process [s:005]. FL cannot focus on each round in isolation; it must account for how the sequence of available clients across all rounds collectively determines the final model quality [s:005]. Prior FL convergence analyses assumed a fixed or known set of participants, so they could not handle the case where $n_t$ varies arbitrarily over time [s:017]. For local SGD specifically, the gradient estimates after the first local step become **biased**—they no longer represent true gradients in expectation—and having a varying $n_t$ means different rounds are heterogeneous in terms of averaging these biased SGD steps with varying variances, which cannot be easily handled when bounding the convergence rate [s:030]. This heterogeneity breaks standard perturbation-based analysis techniques that assume uniform client participation [s:030].

## 3. What Solution Worked

The authors derive novel convergence bounds for both parallel SGD and local SGD under non-convex loss functions with an **arbitrary** sequence of available clients $\{\mathcal{N}_1, \cdots, \mathcal{N}_T\}$ [s:017]. The key result is that setting the learning rate as $\eta_t = \eta\sqrt{n_t / T}$—proportional to the square root of the number of available clients—achieves $\mathcal{O}(1/\sqrt{n_{\min} T})$ convergence for both parallel SGD (Theorem 1) [s:023][s:024] and local SGD with $K$ local steps (Theorem 2) [s:028][s:029]. For local SGD, the proof enhances the perturbed iterate framework by constructing a virtual model sequence that decouples the impact of each additional SGD step, enabling a non-trivial $(n_t, \eta_t)$-dependent bound [s:030]. The unified principle that emerges is that a **uniform client scheduling** maximizing $n_{\min}$ throughout the FL process is desirable, since the convergence coefficient scales as $\sqrt{n_{\max}/n_{\min}}$ [s:026][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the energy queue dynamics.** Each client $i$ has a battery with capacity $E_{\max}$, replenished by IID Bernoulli arrivals $A_i(t)$ with mean $\lambda_i$, and consumes one unit per FL participation [s:015][s:016].
2. **Establish smoothness and bounded-variance assumptions.** The loss $l(x,\xi)$ is $L$-smooth, stochastic gradients are unbiased with variance at most $\sigma^2$ [s:019][s:020].
3. **Derive a convergence bound parameterized by both $\eta_t$ and $n_t$.** For parallel SGD, the bound on $\frac{1}{T}\sum_{t=0}^{T-1}\mathbb{E}\|\nabla f(x_t)\|^2$ is expressed as a function of the learning rate schedule and the minimum/maximum client counts [s:023][s:024].
4. **Minimize the bound over $\eta_t$.** Minimizing the derived upper bound yields the optimal scaling $\eta_t = \eta\sqrt{n_t/T}$, which ties the step size to client availability [s:025].
5. **Extend to local SGD via enhanced perturbed iterate analysis.** A virtual model sequence decouples the $K$ local SGD steps, handling the bias from varying $n_t$ across rounds [s:030].
6. **Extract the scheduling principle.** The convergence coefficient $\sqrt{n_{\max}/n_{\min}}$ shows that maximizing $n_{\min}$ (i.e., uniform scheduling) is optimal [s:026][s:032].
7. **Validate with a myopic EH scheduler.** A queue-length-based myopic policy that selects clients with the longest energy queues achieves $|\mathcal{N}_t| = \Lambda$ in almost every round, and empirically outperforms Round Robin and Greedy baselines on CIFAR-10 [s:034][s:037].

## 5. Concrete Walkthrough / Core Equation

Consider a toy scenario with $M = 4$ clients, $T = 100$ rounds, $L = 1$, and $\sigma^2 = 0.5$. Two scheduling strategies are compared: a **uniform** schedule where $n_t = 3$ for all rounds ($n_{\min} = n_{\max} = 3$), and an **unbalanced** schedule where $n_t$ oscillates between 1 and 5 ($n_{\min} = 1$, $n_{\max} = 5$). The convergence bound scales as $\mathcal{O}\!\left(\sqrt{n_{\max}/n_{\min}} \cdot 1/\sqrt{T}\right)$ [s:026]. For the uniform schedule, the coefficient is $\sqrt{3/3} = 1$. For the unbalanced schedule, it is $\sqrt{5/1} = \sqrt{5}$. The optimal learning rate for each round under the scaling law is $\eta_t = \eta\sqrt{n_t/T}$ [s:023]. We verify that the ratio of convergence coefficients matches $\sqrt{n_{\max}/n_{\min}}$ and that the learning rate scaling is consistent. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy parameters
M = 4
T = 100
L = 1.0
sigma2 = 0.5

# Uniform schedule: n_t = 3 for all t
n_uniform = 3
n_min_u, n_max_u = n_uniform, n_uniform

# Unbalanced schedule: n_t oscillates between 1 and 5
n_unbalanced = [1, 5] * (T // 2)
n_min_ub = min(n_unbalanced)  # 1
n_max_ub = max(n_unbalanced)  # 5

# Convergence coefficient scales as sqrt(n_max / n_min) [s:026]
coeff_uniform = np.sqrt(n_max_u / n_min_u)
coeff_unbalanced = np.sqrt(n_max_ub / n_min_ub)

# Verify: uniform schedule has coefficient 1, unbalanced has sqrt(5)
assert np.isclose(coeff_uniform, 1.0), f"Expected 1.0, got {coeff_uniform}"
assert np.isclose(coeff_unbalanced, np.sqrt(5.0)), f"Expected sqrt(5), got {coeff_unbalanced}"

# Verify learning rate scaling: eta_t = eta * sqrt(n_t / T) [s:023]
eta_base = (1.0 / L) * np.sqrt(T / n_max_ub)  # chosen as 1/L * sqrt(T/n_max) [s:026]
eta_t_uniform = eta_base * np.sqrt(n_uniform / T)
eta_t_unbalanced_low = eta_base * np.sqrt(1 / T)
eta_t_unbalanced_high = eta_base * np.sqrt(5 / T)

# The minimum learning rate in the unbalanced case
eta_min_unbalanced = eta_t_unbalanced_low
# The minimum learning rate in the uniform case
eta_min_uniform = eta_t_uniform

# Verify that eta_min_uniform > eta_min_unbalanced (uniform allows larger min step size)
assert eta_min_uniform > eta_min_unbalanced, "Uniform schedule should allow larger minimum step size"

# Verify the ratio of convergence coefficients
ratio = coeff_unbalanced / coeff_uniform
assert np.isclose(ratio, np.sqrt(5.0)), f"Ratio should be sqrt(5), got {ratio}"

print("All checks passed. Uniform scheduling minimizes the convergence coefficient.")
```

## 6. Verification & Where It Breaks

The theoretical results are verified through numerical experiments on the standard CIFAR-10 classification task with $M = 10$ clients, $K = 5$ local SGD steps, and mini-batch size 50 [s:036]. The myopic EH scheduler—which selects clients with the longest energy queues to maintain $|\mathcal{N}_t| = \Lambda$ in almost every round—achieves the best convergence among three tested schedulers, while Round Robin performs worst [s:037]. However, the analysis has important limitations. First, it assumes **IID local datasets** across clients; extending to non-IID data distributions remains an open problem [s:027]. Second, strictly maintaining a constant number of clients is very challenging in practice due to stochastic energy arrivals, energy causality constraints, and heterogeneous EH rates across clients [s:032]. Third, the convergence guarantee for local SGD carries additional constants involving $K$ and $L$ (specifically $\sqrt{30}KL\eta^2 n_{\min}$ in the denominator), which can tighten the bound and require careful tuning of $\eta$ [s:028][s:029]. The framework also assumes a fixed duration between consecutive rounds and a normalized energy unit of one per participation [s:015], which may not hold in all practical deployments.
