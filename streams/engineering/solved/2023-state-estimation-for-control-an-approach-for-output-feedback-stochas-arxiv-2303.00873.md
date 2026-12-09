---
schema_version: '2.1'
id: ARXIV-2303.00873
kind: solved_problem
title: 'State estimation for control: an approach for output-feedback stochastic MPC'
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 480dbedc287d3fb5dc2f2bbc4892b6268dce2e712205f77564f554f8164602d0
one_sentence_insight: Pick the best initial-state candidate from a particle filter
  by scoring each under a fixed nominal controller, sidestepping intractable stochastic
  dynamic programming.
the_trick: Instead of optimizing over control sequences directly, the method reparameterizes
  the decision as a choice of initial state x₀' fed into a given nominal feedback
  controller κ, letting the control law be determined indirectly through the state
  selection. Each candidate is then evaluated by rolling out both closed-loop and
  open-loop trajectories under κ and comparing their constraint-violation rates and
  expected cost, turning a stochastic optimal control problem into a simple selection
  problem over a finite particle set.
counterfactual: Without this decoupling, one must propagate full conditional densities
  at every time step via stochastic dynamic programming, which is computationally
  intractable in all but the simplest cases. The optimal control law becomes feedback-only
  and cannot be precomputed along a horizon because it depends on anticipated measurements
  and conditional density propagation.
enabling_conditions:
- A nominal full-state-feedback control law κ(x) is given, though not necessarily
  optimal or stabilizing
- The initial state is represented by a particle density (finite sample set) rather
  than a parametric distribution
- Disturbances are i.i.d. and their distribution is known or samplable
- An acceptable probabilistic constraint violation rate ε is specified, allowing statistical
  rather than hard feasibility
- The particle filter is sufficiently spread (accessible system) so that different
  candidates yield meaningfully different control sequences
problem_structure:
  objects: Discrete-time nonlinear state-space system with state x, input u, i.i.d.
    disturbance w; a finite particle set Ξ = {ξⁱ} representing the initial-state density;
    a nominal feedback controller κ; a finite prediction horizon N; M Monte Carlo
    sample realizations per candidate.
  unknown: A single candidate initial state x₀* selected from the particle set that
    yields finite-horizon feasibility and minimal expected open-loop cost under the
    nominal controller.
  constraints: State and input must satisfy hard constraints X and U with at most
    an acceptable violation rate ε; the selected candidate must belong to the statistically
    feasible set X₀ᵋ identified via sample-average violation rates; sample complexity
    M must satisfy M ≥ (1/(2(ε−α)²)) log(L/δ) for confidence 1−δ.
  objective: Minimize the expected open-loop cost J_c(x₀') = E[Σ ℓₖ(xₖ'', κ(xₖ'))]
    over the feasible candidate set X₀ᵋ, where cost is averaged over noise realizations
    and the initial-state distribution.
  regime: Finite-horizon, finite-particle regime with O(NL log L) per-step complexity;
    for linear-quadratic-polyhedral special cases the problem reduces exactly to a
    quadratic program in ℝʳˣ with no sampling needed.
  invariants: The closed-loop dynamics under κ are fixed once κ is given; the noise
    distribution W is i.i.d. and known; the particle set Ξ is the sole representation
    of initial-state uncertainty; the feasibility tolerance α is strictly less than
    ε.
failed_attempts:
- approach: Stochastic dynamic programming with full conditional density propagation
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Propagating full conditional densities at each time step via stochastic
    dynamic programming is computationally intractable in all but the simplest cases,
    because the optimal control law is feedback-only and depends on anticipated measurements
    and conditional density propagation that cannot be precomputed along a horizon.
  span: s:006
- approach: Open-loop MPC equivalence exploited in deterministic settings
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard MPC relies on open-loop optimization which is computationally
    manageable, but the equivalence between open-loop and closed-loop solutions breaks
    down under stochasticity, leaving open-loop formulations unable to capture the
    feedback structure required for robust constraint satisfaction.
  span: s:005
- approach: Wide-sense methods using moment approximations and explicit probing with
    variance-based cost terms
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approximate approaches do not cleanly separate the state-selection
    decision from the control decision, leaving a persistent gap between intractable
    optimality and convenient suboptimality without a principled mechanism to bridge
    the two.
  span: s:008
- approach: Scenario-based stochastic MPC that drops active learning to permit open-loop
    solutions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: By dropping active learning to permit open-loop solutions, these
    methods sacrifice the ability to adapt control actions to realized measurements,
    which is essential when the state is only partially observed and the optimal law
    is inherently feedback-dependent.
  span: s:008
operator_interface:
  requires:
  - A particle-based density representation of the uncertain initial state (finite
    sample set with known weights)
  - A nominal feedback controller (not necessarily optimal or stabilizing) defined
    over the state space
  - A known stochastic transition function and bounded constraint sets for state and
    input
  - A finite prediction horizon N and a specified acceptable violation tolerance ε
    ∈ [0,1)
  produces:
  - A single selected initial-state candidate from the particle set that is feasible
    with high probability and minimizes expected finite-horizon cost under the nominal
    controller
  - A probabilistic feasibility guarantee with sample complexity O(log L) for the
    number of noise realizations per candidate
  - In the linear-quadratic-polyhedral special case, an exact quadratic-program reduction
    with no sampling required
  conflicts_with:
  - Systems where the particle filter is too localized to span diverse feasible trajectories
  - Systems lacking accessibility from process noise, making control sequences insensitive
    to the initial-state choice
  - High-dimensional state spaces where the required particle count L grows prohibitively
  - Problems requiring true optimality rather than suboptimality relative to a given
    nominal controller
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a joint optimization over control sequences and state estimates
    with a single-level optimization over initial-state candidates, where each candidate
    is evaluated by rolling out a fixed nominal controller over a finite horizon and
    scoring the resulting trajectory ensemble.

    '
  before_state: 'A partially observed stochastic system with a particle-based initial-state
    density, a nominal feedback controller, and constraint sets on both state and
    input, requiring a decision that jointly accounts for state uncertainty and future
    control action.

    '
  obstacle: 'The optimal solution requires propagating full conditional densities
    at every time step via stochastic dynamic programming, which is computationally
    intractable; the standard equivalence between open-loop and closed-loop solutions
    breaks down under stochasticity, and no prior method cleanly separates the state-selection
    decision from the control decision.

    '
  transformation: 'For each candidate initial state drawn from the particle set, generate
    M closed-loop rollouts under the nominal controller to produce control sequences,
    then replay those control sequences from independently sampled initial states
    to obtain open-loop evaluation trajectories; compute sample-average constraint
    violation rates to identify a feasible subset, then select the candidate minimizing
    the expected open-loop cost over that subset.

    '
  invariant_exploited: 'The linearity of the expected cost in the initial-state candidate
    under linear dynamics and quadratic cost, which reduces the selection problem
    to a quadratic program; more generally, the concentration of sample-average constraint
    violation rates around their true probabilities (Hoeffding-type bound) ensures
    that O(log L) samples suffice for a high-probability feasibility guarantee.

    '
  cost_paid: 'Computational cost of O(N L log L) per time step (parallelizable over
    both particle index and sample index); inherent suboptimality because the method
    evaluates a given nominal controller rather than optimizing over all admissible
    control laws; dependence on particle-filter quality for the richness of the candidate
    set.

    '
  preconditions:
  - The initial-state uncertainty is representable as a finite weighted particle set
  - A nominal feedback controller is available (optimality, stability, and recursive
    feasibility are not required)
  - The transition function is known and disturbances are i.i.d. with known distribution
  - Constraint sets are bounded and the acceptable violation rate ε is specified a
    priori
  failure_modes:
  - Particle filter collapse or excessive localization prevents discovery of diverse
    feasible trajectories, starving the candidate set
  - Lack of system accessibility from process noise renders control sequences insensitive
    to the initial-state choice, making the selection uninformative
  - High-dimensional state spaces require exponential growth in particle count, making
    the approach computationally infeasible
  - The selected solution is inherently suboptimal relative to the true stochastic
    optimum because it is constrained to the nominal controller's feedback law
sources:
- id: ARXIV-2303.00873
  title: 'State estimation for control: an approach for output-feedback stochastic
    MPC'
  url: https://arxiv.org/abs/2303.00873
solves:
- P-state-estimation-for-control-an-approach-for-output-feed
uses:
- particle-filter-state-representation
- sample-average-constraint-verification
- closed-loop-rollout-evaluation
breaks_obstacle:
- intractable-stochastic-dynamic-programming
- open-loop-closed-loop-equivalence-breakdown
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-17
    box: BoxE
    port: '19017'
    tok_s: 59.47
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
    exec_on: eng-14
    box: BoxD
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
- **One-Sentence Insight:** Instead of solving the computationally intractable stochastic optimal control problem, select the single best initial-state candidate from a particle filter by evaluating how well each candidate performs under a given nominal feedback controller over a finite horizon [s:003][s:006].
- **The Trick:** Decouple the decision variable from the control: rather than optimizing over control sequences, optimize over the choice of initial state $x_0'$ fed into a fixed nominal controller $\kappa$, letting the control be determined indirectly through the state selection [s:009].
- **Counterfactual:** Without this trick, one would need to propagate full conditional densities at every time step via stochastic dynamic programming, which is computationally intractable in all but the simplest cases [s:006][s:007].

## 1. What Was the Problem?
The problem is state estimation for output-feedback stochastic Model Predictive Control (MPC) of nonlinear systems with partially observed states [s:002][s:004]. The system has discrete-time dynamics $x_{k+1}=f(x_k,u_k,w_k)$ with i.i.d. disturbance $w_k$, state and input constraints $\mathbb{X}$ and $\mathbb{U}$, and an acceptable probabilistic constraint violation rate $\epsilon\in[0,1)$ [s:013]. The initial state $x_0$ is not precisely known but is represented by a particle density $\Xi=\{\xi^i\}_{i=1}^L$ [s:013]. A nominal full-state-feedback control law $u_k=\kappa(x_k)$ is given, but it is not assumed to be optimal, stabilizing, or recursively feasible [s:013]. The goal is to select a single candidate state value $x_0^\star$ from the particle density that yields finite-horizon feasibility and favorable trajectory cost in ensemble average [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Stochastic optimal control with partially observed state requires propagating full conditional densities at each time step via stochastic dynamic programming, which is computationally intractable in all but the simplest cases [s:006][s:007]. The optimal control law is necessarily feedback-only and cannot be precomputed along a horizon because it depends on anticipated measurements and conditional density propagation [s:007]. Standard MPC relies on open-loop optimization, which is computationally manageable, but this equivalence between open-loop and closed-loop solutions breaks down under stochasticity [s:005][s:007]. Prior approximate approaches include wide-sense methods using moment approximations, explicit probing with variance-based cost terms, and scenario-based stochastic MPC that drops active learning to permit open-loop solutions [s:008]. None of these approaches cleanly separates the state-selection decision from the control decision, leaving a gap between intractable optimality and convenient suboptimality [s:006].

## 3. What Solution Worked
The **State Selection Algorithm** selects a single candidate state $x_0^\star$ from the particle set $\Xi$ by evaluating each candidate's finite-horizon performance under a given nominal controller $\kappa$ [s:016]. For each particle $x_0'=\xi^i$, the algorithm generates $M$ closed-loop state sequences via $x_{k+1,j}'=f(x_{k,j}',\kappa(x_{k,j}'),w_{k,j}')$ and $M$ open-loop-controlled sequences via $x_{k+1,j}''=f(x_{k,j}'',\kappa(x_{k,j}'),w_{k,j}'')$ [s:018]. It computes sample-average constraint violation rates $\hat\beta_k$ and $\hat\lambda_k$ to identify the feasible set $\mathbb{X}_0^\epsilon$, then selects $x_0^\star=\arg\min_{x_0'\in\mathbb{X}_0^\epsilon}J_c(x_0')$ where $J_c$ is the expected open-loop cost averaged over the particle density [s:022][s:020]. For linear-quadratic-polyhedral problems, this reduces to a quadratic program over $\mathbb{R}^{r_x}$ based on second-order moments, eliminating the need for Monte Carlo sampling [s:037][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize parameters:** Choose sample repetition number $M$ and statistical feasibility tolerance $\alpha\in[0,\epsilon)$ [s:016].
2. **Enumerate candidates:** For each particle $x_0'=\xi^i\in\Xi$, sample $M$ independent realizations of noise sequences $W'_j$, $W''_j$, and initial states $x_{0,j}''$ from $\mathcal{W}^N$ and $\Xi$ [s:017].
3. **Closed-loop rollout:** For each $j$, compute the $\kappa$-closed-loop state sequence $x_{k+1,j}'=f(x_{k,j}',\kappa(x_{k,j}'),w_{k,j}')$, generating $M$ closed-loop control sequences $\{\kappa(x_{k,j}')\}_{k=0}^{N-1}$ [s:018].
4. **Open-loop evaluation:** For each $j$, compute the open-loop-controlled state sequence $x_{k+1,j}''=f(x_{k,j}'',\kappa(x_{k,j}'),w_{k,j}'')$, using the closed-loop controls as inputs [s:018].
5. **Feasibility check:** Compute sample-average closed-loop control violation rate $\hat\beta_k(x_0')=\frac{1}{M}\sum_{j=1}^M\mathbbm{1}(\kappa(x_{k,j}')\in\mathbb{U})$ and open-loop state violation rate $\hat\lambda_k(x_0')$, then identify feasible set $\mathbb{X}_0^\epsilon$ [s:018][s:021].
6. **Cost minimization:** Compute $J_c(x_0')=\mathbb{E}_{x_0''}\mathbb{E}_{W'}\mathbb{E}_{W''}\left(\sum_{k=0}^N\ell_k(x_k'',\kappa(x_k'))\right)$ and select $x_0^\star=\arg\min_{x_0'\in\mathbb{X}_0^\epsilon}J_c(x_0')$ [s:020][s:022].
7. **Sample complexity guarantee:** Theorem 1 guarantees $\mathbb{P}(\mathbb{X}_0^{\alpha,M}\subseteq\mathbb{X}_0^\epsilon)\geq 1-\delta$ when $M\geq\frac{1}{2(\epsilon-\alpha)^2}\log\left(\frac{L}{\delta}\right)$, so $M=\mathcal{O}(\log L)$ suffices [s:033].
8. **Linear-quadratic specialization:** For linear dynamics, linear feedback, quadratic cost, and polyhedral constraints, $J_c$ is quadratic in $x_0'$ and constraints become polyhedral, reducing the problem to a quadratic program without sampling [s:037][s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a scalar linear system $x_{k+1}=0.5x_k+u_k+w_k$ with $F=0.5$, $G=1$, nominal gain $K=-0.3$, and zero-mean noise $w_k\sim\mathcal{N}(0,0.1^2)$ [d:toy_check]. The closed-loop dynamics are $x_{k+1}'=(F+GK)x_k'+w_k'=0.2x_k'+w_k'$, and the open-loop evaluation uses $x_{k+1}''=Fx_k''+GKx_k'+w_k''=0.2x_k''+w_k''$ [s:041]. With quadratic stage cost $\ell_k=(x_k'')^2+(Kx_k')^2$ and horizon $N=2$, the expected cost $J_c(x_0')$ is quadratic in $x_0'$ because both $x_k'$ and $x_k''$ are affine in $x_0'$ and the noise terms [s:041][s:042]. We verify that $J_c$ is indeed quadratic by computing it symbolically for a specific candidate.

```python
# [d:toy_check]
import numpy as np

# System parameters
F, G, K = 0.5, 1.0, -0.3
N = 2  # horizon
sigma_w = 0.1

# Closed-loop matrix
A_cl = F + G * K  # 0.2

# Compute expected cost J_c(x0') for a candidate x0'
# x'_k = A_cl^k * x0'  (deterministic part, noise has zero mean)
# x''_k follows x''_{k+1} = F*x''_k + G*K*x'_k + w''_k
# E[x''_k] is deterministic given x0' and x0'' ~ p0 with E[x0'']=mu0

# For simplicity, set mu0 = 0 (zero-mean initial distribution)
# Then E[x''_k] = sum_{j=0}^{k-1} F^{k-1-j} * G * K * A_cl^j * x0'

mu0 = 0.0  # E[x0'']

def compute_E_cost(x0_prime):
    """Compute E[J_c(x0')] for scalar linear system with N=2."""
    # Deterministic parts
    x_prime = [x0_prime]
    for k in range(N):
        x_prime.append(A_cl * x_prime[-1])
    
    # E[x''_k] with mu0=0
    x_dblprime_E = [mu0]
    for k in range(N):
        x_dblprime_E.append(F * x_dblprime_E[-1] + G * K * x_prime[k])
    
    # Stage cost: (x''_k)^2 + (K*x'_k)^2, plus terminal (x''_N)^2
    cost = 0.0
    for k in range(N):
        # E[(x''_k)^2] = (E[x''_k])^2 + Var(x''_k)
        # Var(x''_k) is independent of x0' (depends only on noise)
        # For quadratic verification, focus on the x0'-dependent part
        cost += x_dblprime_E[k]**2 + (K * x_prime[k])**2
    cost += x_dblprime_E[N]**2
    
    return cost

# Verify J_c is quadratic in x0': J_c(a*x) should equal a^2 * J_c(x) + const
# Test: J_c(x0') = c * (x0')^2 + d for some constants c, d
x0_test = 1.0
J1 = compute_E_cost(x0_test)
x0_test2 = 2.0
J2 = compute_E_cost(x0_test2)
x0_test3 = 0.0
J3 = compute_E_cost(x0_test3)

# If quadratic with no linear term: J2/J1 should equal 4 (since J(0)=d, J(a)=ca^2+d)
# J(a) - J(0) = c*a^2, so (J2-J3)/(J1-J3) should equal 4
ratio = (J2 - J3) / (J1 - J3)
assert abs(ratio - 4.0) < 1e-10, f"Expected ratio 4.0, got {ratio}"
print(f"Verified: J_c is quadratic in x0'. Ratio = {ratio:.6f}")
```

## 6. Verification & Where It Breaks
The algorithm's sample complexity is governed by Theorem 1: $M\geq\frac{1}{2(\epsilon-\alpha)^2}\log\left(\frac{L}{\delta}\right)$ guarantees $\mathbb{P}(\mathbb{X}_0^{\alpha,M}\subseteq\mathbb{X}_0^\epsilon)\geq 1-\delta$ [s:033]. In numerical examples, $M=135$ and $L=400$ were used, with computational complexity $\mathcal{O}(NL\log L)$ per time step, parallelizable across both the particle index $i$ and sample index $j$ [s:034][s:035]. For linear-quadratic-polyhedral problems, the method reduces exactly to a quadratic program, and when constraints are inactive, it returns the conditional mean, matching the certainty-equivalence optimal solution for unconstrained LQ problems [s:037][s:040]. The method breaks down or degrades when: (1) the particle filter is too localized, limiting the richness of feasible control sequences [s:026]; (2) the system lacks accessibility from process noise, making control sequences insensitive to the initial state [s:024]; or (3) the state dimension $r_x$ grows large, requiring a dramatic increase in particle count $L$ [s:036]. The approach is inherently suboptimal since it relies on a given nominal controller rather than optimizing over controls [s:006][s:009].
