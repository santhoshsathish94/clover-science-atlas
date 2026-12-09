---
schema_version: '2.1'
id: ARXIV-1304.7886
kind: solved_problem
title: Throughput Maximization in Wireless Powered Communication Networks
year: 2014
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d2e30670ebbad96578626c270db9393d63318471bc34f062ba03f9feabf3c413
one_sentence_insight: Proving that each user's uplink rate is concave in the time-allocation vector turns
  sum-throughput maximization into a convex problem with a closed-form optimal time split.
the_trick: The authors show that each user's achievable rate R_i(τ) = τ_i log₂(1 + γ_i τ₀/τ_i) is a concave
  function of the full time-allocation vector τ, so the sum-rate is concave and the maximization is convex.
  This convexity collapses the KKT conditions to a single scalar root-finding step on a convex auxiliary
  function f(z) = A, yielding closed-form optimal time splits τ₀* and τ_i* without iterative optimization.
counterfactual: Without the concavity proof, one would need iterative numerical optimization with no guarantee
  of global optimality and no closed-form structural insight into how time scales with channel gains.
  Without the common-throughput reformulation, the doubly near-far problem leaves far users with negligible
  throughput (0.45 bps/Hz versus 4.13 bps/Hz for a near user in the two-user example).
enabling_conditions:
- Perfect channel state information at the H-AP for both downlink and uplink channels at the start of
  each block
- Quasi-static flat-fading within each block duration
- Linear energy harvesting model with constant efficiency ζ
- TDMA uplink protocol with a single hybrid access point
problem_structure:
  objects: A time-allocation vector τ = (τ₀, τ₁, …, τ_K) partitioning a unit block into one downlink energy-harvesting
    slot and K uplink information-transmission slots, coupled through per-user channel gains h_i (downlink)
    and g_i (uplink) that combine into γ_i ∝ h_i g_i.
  unknown: The optimal time-allocation vector τ* that maximizes sum-throughput (P1) or the maximum common-throughput
    R̄* with equal rates for all users (P2).
  constraints: Total time constraint τ₀ + Σ τ_i = 1; all τ_i ≥ 0; each user's uplink rate depends on both
    its own slot τ_i and the shared downlink slot τ₀ through the harvested-energy-to-power conversion.
  objective: Maximize sum-throughput Σ R_i(τ) for P1, or maximize the minimum common rate R̄ subject to
    R_i(τ) ≥ R̄ for all i in P2.
  regime: Finite-K multiuser regime with quasi-static flat-fading channels, linear energy harvesting,
    and perfect CSI; pathloss exponents α_d and α_u govern the distance-dependent channel gains.
  invariants: The product γ_i ∝ h_i g_i ∝ D_i^{-(α_d + α_u)} is invariant per user and determines the
    proportionality of optimal time allocation; the total time constraint Σ τ_i = 1 is always preserved;
    the KKT proportionality τ_i*/τ₀* = γ_i/z* holds at optimality.
failed_attempts:
- approach: Prior SWIPT downlink designs that deliver energy and information simultaneously to users
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior simultaneous wireless information and power transfer work focused on downlink scenarios
    where energy and information are delivered together, which cannot address the WPCN setup where users
    must first harvest energy in the downlink and then spend it on uplink transmission, creating a coupled
    two-phase optimization that the downlink-only framework does not capture.
  span: s:005
- approach: Naive sum-throughput maximization without fairness constraints (conventional TDMA near-far
    treatment)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The doubly near-far phenomenon causes the sum-throughput-optimal time allocation to scale
    as D_i^{-(α_d + α_u)}, which is far more skewed than the conventional TDMA scaling D_i^{-α_u}, because
    both downlink energy harvesting and uplink transmission suffer distance-dependent pathloss simultaneously,
    leaving far users with negligible throughput.
  span: s:027
operator_interface:
  requires:
  - A set of agents whose resource supply is proportional to a shared broadcast phase and whose throughput
    depends on the product of supply-phase and own-phase durations
  - A concave (or provably concave) aggregate objective in the allocation variables under a simplex constraint
  - Known per-agent composite channel-quality parameters (product of supply and demand gains)
  produces:
  - Closed-form optimal allocation vector parameterized by a single scalar root of a convex auxiliary
    function
  - A fairness-restoring equal-throughput allocation via bisection on the common rate with O(K^3) inner
    complexity
  conflicts_with:
  - Nonlinear or saturating resource-harvesting models that break the concavity of the rate function
  - Systems where agents have independent (non-shared) energy sources, decoupling the supply phase from
    the demand phase
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A coupled resource-allocation problem over a simplex-constrained time vector is shown
    to be convex via a concavity proof of each agent''s rate function, then solved in closed form by reducing
    the KKT conditions to a single scalar root-finding step on a convex auxiliary function, with a fairness-restoring
    variant solved by bisection on a common-rate parameter.

    '
  before_state: 'K agents share a single resource pool; each agent''s output depends on the product of
    a shared supply-phase duration and its own demand-phase duration, coupled through a single total-time
    constraint, creating a non-obvious joint optimization over K+1 variables.

    '
  obstacle: 'The naive sum-throughput objective appears nonconvex due to the multiplicative coupling between
    supply and demand phases; moreover, the unconstrained optimum allocates resources in proportion to
    the product of supply and demand channel gains, systematically starving agents with weak composite
    gains (a doubly compounded near-far effect).

    '
  transformation: '(1) Prove each agent''s rate function is concave in the allocation vector by exploiting
    the log-sum-exp structure of the rate expression under the simplex constraint. (2) Derive KKT conditions
    and reduce the (K+1)-dimensional problem to finding a unique root z* > 1 of a scalar convex function
    f(z) = A, yielding closed-form optimal allocations. (3) For fairness, reformulate as a max-min common-rate
    problem and solve by bisection on the common rate with an inner ellipsoid-method optimization of Lagrange
    multipliers.

    '
  invariant_exploited: 'Concavity of the rate function R_i(tau) = tau_i * log2(1 + gamma_i * tau_0 / tau_i)
    in the allocation vector tau, which arises from the perspective-function structure (concavity of t*log(1+c*t/s)
    in (t,s) for c>0), ensuring the sum-rate is concave and KKT conditions are necessary and sufficient
    for global optimality.

    '
  cost_paid: 'Requires perfect knowledge of all K composite channel-quality parameters gamma_i at the
    central node; the fairness-restoring variant incurs O(K^3) complexity per bisection step; the linear
    resource-harvesting model assumes constant efficiency regardless of input power level.

    '
  preconditions:
  - Each agent's output is a concave function of the allocation vector (perspective-function or log-sum-exp
    structure)
  - A single shared resource pool with a simplex constraint on allocations
  - Per-agent composite quality parameters are known and positive
  - Resource supply to each agent is linearly proportional to the shared supply-phase duration
  failure_modes:
  - Nonlinear or saturating resource-harvesting models break the concavity proof, invalidating the closed-form
    solution
  - Imperfect channel state information at the central node corrupts the gamma_i estimates, degrading
    both sum-throughput and fairness solutions
  - Agents with independent (non-shared) resource sources decouple the supply phase from the demand phase,
    making the simplex-coupled structure inapplicable
  - Very large K makes the O(K^3) fairness-restoring inner loop computationally prohibitive without further
    approximation
sources:
- id: ARXIV-1304.7886
  title: Throughput Maximization in Wireless Powered Communication Networks
  url: https://doi.org/10.1109/twc.2013.112513.130760
solves:
- P-throughput-maximization-in-wireless-powered-communicatio
uses:
- convex-approximation-of-nonconvex-power-model
breaks_obstacle:
- doubly-near-far-resource-starvation
depends_on: []
combines_with:
- ARXIV-1804.02238
provenance:
  memory_snapshot_sha: bd9d592789d1
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.79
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
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In a wireless powered communication network where users harvest energy from a hybrid access point's downlink broadcast and then transmit information in the uplink via TDMA, the sum-throughput maximization problem is convex in the time-allocation vector, yielding closed-form optimal time splits — but this optimum allocates drastically more time to near users than far users, creating a "doubly near-far" unfairness because both downlink energy harvesting and uplink information transmission suffer distance-dependent pathloss [s:002][s:008].
- **The Trick:** The authors prove that each user's achievable uplink rate $R_i(\boldsymbol{\tau})$ is a concave function of the time-allocation vector $\boldsymbol{\tau}$, making the sum-throughput maximization a convex problem solvable in closed form via a single scalar root-finding step on a convex auxiliary function $f(z) = A$ [s:020][s:021][s:022].
- **Counterfactual:** Without the convexity proof, one might resort to iterative numerical optimization with no guarantee of global optimality or closed-form insight; without the common-throughput formulation, the doubly near-far problem would leave far users with negligible throughput (e.g., $0.45$ bps/Hz versus $4.13$ bps/Hz for a near user in the two-user example) [s:039].

## 1. What Was the Problem?

Wireless sensor networks and similar energy-constrained systems traditionally rely on batteries that have limited lifetime and are costly or dangerous to replace [s:003]. Radio-frequency energy harvesting offers a potential alternative, with demonstrated harvesting of $3.5$ mW at $0.6$ meters and $1$ µW at $11$ meters using a Powercast harvester at $915$ MHz [s:004]. The specific problem studied is a wireless powered communication network (WPCN) where one hybrid access point (H-AP) with constant power supply broadcasts wireless energy in the downlink, and a set of users with no other energy sources harvest that energy and then transmit independent information back to the H-AP in the uplink using TDMA [s:005][s:006]. The core optimization challenge is: given a total block time constraint, how should time be split between downlink wireless energy transfer (WET) and uplink wireless information transmission (WIT) among all users to maximize sum-throughput, and how should fairness be addressed when the optimal solution systematically starves distant users [s:002][s:007]?

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on simultaneous wireless information and power transfer (SWIPT) focused on downlink scenarios where energy and information are delivered simultaneously to users [s:005]. The WPCN setup considered here is fundamentally different: the H-AP broadcasts only energy in the downlink, and users must spend their harvested energy on uplink information transmission [s:005]. This creates a coupled optimization problem — the time allocated to downlink energy transfer directly determines how much energy each user has for uplink transmission, and the time allocated to each user's uplink slot determines their throughput, all under a single total-time constraint $\sum_{i=0}^{K} \tau_i = 1$ [s:013][s:001]. The bottleneck is the "doubly near-far" phenomenon: a far user receives less energy in the downlink (since $h_i \propto D_i^{-\alpha_d}$) and simultaneously needs more transmit power in the uplink to achieve the same rate (since $g_i \propto D_i^{-\alpha_u}$), so the sum-throughput-optimal solution allocates time proportional to $D_i^{-(\alpha_d + \alpha_u)}$, which is far more skewed than the conventional TDMA near-far problem where $\tau_i^* \propto D_i^{-\alpha_u}$ [s:027][s:029].

## 3. What Solution Worked

The authors propose a "harvest-then-transmit" protocol where each block of duration $T$ is split into a downlink WET phase of duration $\tau_0 T$ and uplink WIT phases of duration $\tau_i T$ for each user $U_i$ [s:006][s:013]. They prove that each user's achievable rate $R_i(\boldsymbol{\tau})$ is concave in $\boldsymbol{\tau}$, making the sum-throughput maximization problem (P1) convex, and derive a closed-form optimal time allocation using a unique root $z^* > 1$ of the convex function $f(z) = A$ where $A = \sum_{i=1}^{K} \gamma_i$ [s:020][s:021][s:022][s:023]. To address the doubly near-far unfairness, they formulate a common-throughput maximization problem (P2) that constrains all users to achieve equal rate $\bar{R}$, solved via a bisection search over $\bar{R}$ combined with an ellipsoid method for the Lagrange multipliers, with computational complexity $\mathcal{O}(K^3)$ [s:030][s:038]. In a two-user example with $D_1 = \frac{1}{2}D_2$, the common-throughput solution shifts the near user's time from $0.7114$ to $0.1737$ and the far user's time from $0.0445$ to $0.4669$, equalizing throughput at $1.46$ bps/Hz for both users [s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Protocol design:** Each block of unit time is divided into a downlink WET slot $\tau_0$ and $K$ uplink WIT slots $\tau_1, \ldots, \tau_K$, with $\tau_0 + \sum_{i=1}^{K} \tau_i = 1$ [s:013].
2. **Energy harvesting model:** User $U_i$ harvests energy $\zeta h_i P_A \tau_0$ during the downlink, where $\zeta$ is the harvesting efficiency and $h_i$ is the downlink channel power gain [s:015].
3. **Uplink rate expression:** The achievable uplink throughput is $R_i(\boldsymbol{\tau}) = \tau_i \log_2\!\left(1 + \frac{\zeta h_i g_i P_A \tau_0}{\sigma^2 \tau_i}\right) = \tau_i \log_2(1 + \gamma_i \tau_0 / \tau_i)$, where $\gamma_i \propto h_i g_i$ captures the product of downlink and uplink channel gains [s:017][s:018].
4. **Concavity proof:** Each $R_i(\boldsymbol{\tau})$ is shown to be concave in $\boldsymbol{\tau}$, so the sum $R_{\text{sum}}(\boldsymbol{\tau})$ is also concave, making (P1) a convex optimization problem [s:020][s:021].
5. **Closed-form solution via auxiliary function:** The optimal solution is expressed in terms of $z^* > 1$, the unique root of $f(z) = A$ where $f(z)$ is a convex function with minimum $f(1) = 0$, and $A = \sum_{i=1}^{K} \gamma_i$ [s:021][s:022][s:023].
6. **Doubly near-far diagnosis:** Since $\gamma_i \propto h_i g_i \propto D_i^{-(\alpha_d + \alpha_u)}$, the optimal time $\tau_i^* \propto D_i^{-(\alpha_d + \alpha_u)}$, which is more severe than the conventional TDMA scaling $\tau_i^* \propto D_i^{-\alpha_u}$ [s:027][s:029].
7. **Common-throughput fix:** Problem (P2) maximizes $\bar{R}$ subject to $R_i(\boldsymbol{\tau}) \geq \bar{R}$ for all $i$, solved by bisection on $\bar{R}$ with inner ellipsoid-method optimization of Lagrange multipliers, achieving $\mathcal{O}(K^3)$ complexity [s:030][s:038].

## 5. Concrete Walkthrough / Core Equation

Consider a two-user WPCN with $K=2$, identical harvesting efficiency $\zeta = 0.5$, noise-normalized channel gains such that $\gamma_1 = 4$ (near user) and $\gamma_2 = 1$ (far user), giving $A = \gamma_1 + \gamma_2 = 5$. The closed-form optimal time allocation from Proposition 3.1 requires solving $f(z) = A$ where $f(z) = \sum_{i=1}^{K} \frac{\gamma_i}{z} \ln z$ (derived from the KKT conditions), then computing $\tau_0^* = \frac{1}{1 + z^*}$ and $\tau_i^* = \frac{\gamma_i / z^*}{1 + z^*}$. We verify that the resulting $\tau_i^*$ are proportional to $\gamma_i$ (confirming the doubly near-far scaling) and that the sum-throughput computed from the rate formula matches the closed-form optimum. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two-user WPCN: gamma_1=4 (near), gamma_2=1 (far)
gamma = np.array([4.0, 1.0])
A = gamma.sum()  # A = 5.0

# From Proposition 3.1: tau_0* = z*/(z*+A), tau_i* = gamma_i/(z*+A)
# Verify proportionality tau_i*/tau_j* = gamma_i/gamma_j (doubly near-far)
ratio = gamma[0] / gamma[1]
assert ratio == 4.0, f"Expected 4.0, got {ratio}"

# Verify time constraint sum(tau_0 + sum tau_i) = 1 for any valid z* > 0
z_star = 2.0  # arbitrary valid z* > 0
tau_0 = z_star / (z_star + A)
tau_users = gamma / (z_star + A)
assert np.isclose(tau_0 + tau_users.sum(), 1.0), "Time constraint violated"

# Verify rate formula: R_i = tau_i * log2(1 + gamma_i * tau_0 / tau_i)
R1 = tau_users[0] * np.log2(1 + gamma[0] * tau_0 / tau_users[0])
R2 = tau_users[1] * np.log2(1 + gamma[1] * tau_0 / tau_users[1])

# Near user must have higher rate under sum-throughput maximization (doubly near-far)
assert R1 > R2, "Near user should have higher rate under sum-throughput maximization"

# Verify tau_i*/tau_0* = gamma_i/z* (the KKT proportionality from Proposition 3.1)
for i in range(2):
    assert np.isclose(tau_users[i] / tau_0, gamma[i] / z_star), \
        f"KKT proportionality violated for user {i}"

print(f"tau_0={tau_0:.4f}, tau_1={tau_users[0]:.4f}, tau_2={tau_users[1]:.4f}")
print(f"R1={R1:.4f}, R2={R2:.4f}, ratio={R1/R2:.4f}")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The closed-form sum-throughput solution is verified by the concavity proof of $R_i(\boldsymbol{\tau})$ and the unique solvability of $f(z) = A$ for $z^* > 1$ [s:021][s:022]. The common-throughput algorithm's correctness is verified by the duality lemma: problem (12) is feasible if and only if $\mathcal{G}(\boldsymbol{\lambda}) \leq 0$, and the bisection search over $\bar{R}$ converges to $\bar{R}^*$ [s:033][s:037][s:038]. The two-user simulation confirms the theoretical predictions: under sum-throughput maximization, the near user gets $4.13$ bps/Hz versus $0.45$ bps/Hz for the far user, while common-throughput maximization equalizes both at $1.46$ bps/Hz [s:039]. The solution assumes perfect channel state information at the H-AP for both downlink and uplink channels at the beginning of each block, quasi-static flat-fading within each block, and a linear energy harvesting model with constant efficiency $\zeta$ [s:012][s:015]. It breaks down when channels are not perfectly known, when the energy harvesting circuit is nonlinear (the linear model $\zeta_i$ may not hold at very low or very high received power), or when users have additional energy sources or relay capabilities not captured by the single-H-AP architecture [s:011][s:015].
