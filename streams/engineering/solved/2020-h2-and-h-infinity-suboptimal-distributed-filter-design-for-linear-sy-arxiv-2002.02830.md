---
schema_version: '2.1'
id: ARXIV-2002.02830
kind: solved_problem
title: H2 and H-infinity Suboptimal Distributed Filter Design for Linear Systems
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f5b60cdc53136cae6638f42284d7c18196b5cc0d3bda9b820fb3b9718a5774ca
one_sentence_insight: A network of local filters exchanging estimates over a strongly
  connected graph can collectively reconstruct the full state with guaranteed suboptimal
  disturbance attenuation found via LMIs.
the_trick: The authors relax the non-convex optimal distributed filtering problem
  into a suboptimality version—find gains keeping the H2 or H-infinity norm below
  a pre-specified tolerance—making the problem tractable through convex LMI solvability
  conditions. For the H2 case, all LMIs except one are always solvable, giving a particularly
  constructive design procedure. The method exploits the detectability decomposition
  of the system pair and the spectral properties of the communication graph's Laplacian
  to structure the gains.
counterfactual: Without the suboptimality relaxation, the original optimal distributed
  filtering problem remains non-convex and intractable in general, leaving no systematic
  LMI-based design procedure for distributed filter gains with guaranteed disturbance
  attenuation bounds.
enabling_conditions:
- The communication graph must be strongly connected so the Laplacian has exactly
  one zero eigenvalue and all others in the open right half-plane, ensuring information
  propagates across the entire network.
- The system pair (C, A) must be detectable, meaning the undetectable subspace is
  trivial so no state components are fundamentally unobservable.
problem_structure:
  objects: A large-scale linear time-invariant system with N local filters, each receiving
    a portion of the measured output. Filters communicate over a fixed, strongly connected,
    weighted directed graph with Laplacian L. The system is described by matrices
    (A, C, E) for dynamics, output, and disturbance input respectively.
  unknown: Filter gain matrices for each local filter such that every filter's state
    estimate asymptotically tracks the true system state while keeping the H2 or H-infinity
    norm from disturbance to estimation error below a given upper bound.
  constraints: Each filter sees only a partial output due to physical sensor constraints.
    The communication graph must be strongly connected. The system pair (C, A) must
    be detectable. The system is linear and time-invariant in continuous time.
  objective: Suboptimal H2 or H-infinity disturbance attenuation—find gains ensuring
    the norm from disturbance input to output estimation error stays below a pre-specified
    tolerance bound, while achieving asymptotic state reconstruction at every local
    filter.
  regime: Finite-dimensional linear time-invariant continuous-time systems with a
    fixed number of distributed filters connected over a static strongly connected
    directed graph.
  invariants: The Laplacian of a strongly connected graph always has exactly one zero
    eigenvalue with eigenvector proportional to the all-ones vector, and all other
    eigenvalues lie in the open right half-plane. The detectability decomposition
    of (C, A) partitions the state into detectable and undetectable subspaces, with
    the undetectable subspace being trivial under the detectability assumption.
failed_attempts:
- approach: Distributed observer design via augmented-state observers, decentralized
    control, observability decompositions, or hybrid observers for time-varying graphs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches focused on convergence of state estimates without
    quantifying disturbance attenuation, leaving no guaranteed H2 or H-infinity performance
    bounds for the distributed filtering error.
  span: s:010
- approach: Distributed Kalman filtering using two-step Kalman state updates plus
    consensus-based data fusion, or dissipativity-based robust filtering
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods were formulated in stochastic or robust settings rather
    than providing deterministic H2/H-infinity performance guarantees, so they could
    not certify a specific disturbance attenuation bound for the estimation error.
  span: s:013
- approach: Direct solution of the optimal distributed filtering problem (minimizing
    H2 or H-infinity norm over all admissible distributed filter gains)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The true optimal distributed filtering problem is non-convex, making
    it difficult to solve in general and leaving no systematic LMI-based design procedure
    for deterministic suboptimal distributed filters with guaranteed disturbance attenuation
    bounds.
  span: s:019
operator_interface:
  requires:
  - A linear time-invariant system with a detectable output pair (C, A)
  - A strongly connected weighted directed communication graph among local estimators
  - A pre-specified suboptimality tolerance bound on the H2 or H-infinity norm
  produces:
  - Distributed filter gain matrices guaranteeing asymptotic state reconstruction
    by every local filter
  - A certified upper bound on the disturbance-to-estimation-error norm (H2 or H-infinity)
  conflicts_with:
  - Communication graph that is not strongly connected (isolated nodes cannot reconstruct
    full state)
  - System pair (C, A) with non-trivial undetectable subspace
  - Time-varying or nonlinear system dynamics (method is LTI continuous-time only)
operator_card:
  operator_class: convex_or_lagrangian_duality
  abstract_form: 'A network of local estimators, each observing only a partial projection
    of a linear system''s state, collectively reconstruct the full state with guaranteed
    disturbance attenuation by reformulating a non-convex optimal design problem into
    a suboptimality feasibility problem solvable via convex LMI conditions, exploiting
    the spectral structure of the communication graph''s Laplacian and the detectability
    decomposition of the observation pair.

    '
  before_state: 'A linear system observed by N local filters, each receiving only
    a partial output projection; no single filter can estimate the full state; the
    optimal distributed filter gain design problem is non-convex and intractable.

    '
  obstacle: 'The non-convexity of the optimal distributed filtering problem—minimizing
    the H2 or H-infinity norm over all admissible distributed filter gains—prevents
    direct solution via convex optimization, and prior methods either lacked disturbance-attenuation
    guarantees or were restricted to stochastic/robust formulations without deterministic
    performance bounds.

    '
  transformation: 'Relax the optimal problem to a suboptimality feasibility problem
    (find gains keeping the norm below a given tolerance), then express solvability
    as a set of LMIs by (1) decomposing the observation pair into detectable and undetectable
    subspaces via an orthogonal transform, and (2) exploiting the Laplacian spectral
    properties of the strongly connected graph (one zero eigenvalue, all others in
    the open right half-plane) to structure the gain conditions.

    '
  invariant_exploited: 'The Laplacian of a strongly connected directed graph has exactly
    one zero eigenvalue with eigenvector proportional to the all-ones vector, and
    all other eigenvalues have strictly positive real parts—ensuring information propagates
    across the entire network. Combined with the detectability decomposition, this
    guarantees that the LMI conditions encode both asymptotic consensus and disturbance
    attenuation in a jointly convex feasible set.

    '
  cost_paid: 'Suboptimality tolerance must be specified a priori (the true optimum
    is not found); the method requires solving a centralized LMI feasibility problem
    whose dimension scales with the system state dimension; the H-infinity case may
    face additional solvability constraints beyond the H2 case where all LMIs except
    one are always solvable.

    '
  preconditions:
  - The system pair (C, A) must be detectable (trivial undetectable subspace)
  - The communication graph among local filters must be strongly connected
  - The system must be linear time-invariant in continuous time
  failure_modes:
  - If the communication graph is not strongly connected, some filters become isolated
    and cannot reconstruct the full state regardless of gain design
  - If undetectable modes exist in (C, A), no filter can estimate those state components
    regardless of gain design
  - The method does not extend to time-varying or nonlinear system dynamics
  - The H-infinity LMI conditions may be infeasible for tight tolerance bounds, unlike
    the H2 case where most LMIs are always solvable
sources:
- id: ARXIV-2002.02830
  title: H2 and H-infinity Suboptimal Distributed Filter Design for Linear Systems
  url: https://arxiv.org/abs/2002.02830
solves:
- P-h2-and-h-infinity-suboptimal-distributed-filter-design-f
uses:
- suboptimality-relaxation-of-nonconvex-optimal
- detectability-subspace-decomposition
- laplacian-spectral-information-propagation
- lmi-feasibility-convexification
breaks_obstacle:
- nonconvex-optimal-distributed-filter-design
- no-lmi-procedure-for-deterministic-disturbance-attenuation
depends_on: []
combines_with:
- ARXIV-2311.17836
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 64.75
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-19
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A network of local filters, each seeing only a portion of the system output, can collectively reconstruct the full state and achieve suboptimal $\mathcal{H}_2$ or $\mathcal{H}_\infty$ disturbance attenuation by exchanging information over a strongly connected communication graph, with filter gains found by solving a set of LMIs. [s:005] [s:020]
- **The Trick:** Instead of solving the non-convex optimal distributed filtering problem directly, the authors reformulate it as a suboptimality problem—find gains that keep the $\mathcal{H}_2$ or $\mathcal{H}_\infty$ norm below a pre-specified tolerance—and show this is tractable via LMI solvability conditions, where for $\mathcal{H}_2$ all LMIs except one are always solvable. [s:019] [s:020]
- **Counterfactual:** Without the suboptimality relaxation, the original optimal distributed filtering problem remains non-convex and intractable in general, leaving no systematic LMI-based design procedure for distributed filter gains. [s:019]

## 1. What Was the Problem?
Consider a large-scale linear system monitored by a network of local filters, where each filter receives only a portion of the measured output due to physical sensor constraints. [s:004] [s:008] No single local filter can estimate the full system state from its own measurements alone—standard centralized estimation methods do not apply. [s:009] The filters communicate over a fixed, strongly connected, weighted directed graph, exchanging state estimates with neighbors. [s:004] The goal is to design filter gain matrices so that (a) every local filter's state estimate asymptotically tracks the true system state, and (b) the $\mathcal{H}_2$ or $\mathcal{H}_\infty$ norm from disturbance input to output estimation error stays below a given upper bound. [s:005] This problem arises in power grids, industrial plants, and wireless sensor networks where spatially distributed sensing is unavoidable. [s:007]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two main research directions existed before this work. The first—distributed observer design—used augmented-state observers cast as decentralized control problems, observability decompositions, or hybrid observers for time-varying graphs, but focused on convergence without quantifying disturbance attenuation. [s:010] [s:011] [s:012] The second—distributed Kalman filtering—employed a two-step strategy of Kalman state updates plus consensus-based data fusion, or dissipativity-based robust filtering, but these were stochastic or robust formulations rather than deterministic $\mathcal{H}_2$/$\mathcal{H}_\infty$ performance guarantees. [s:013] [s:014] [s:015] The core bottleneck is that the true optimal distributed filtering problem—minimizing the $\mathcal{H}_2$ or $\mathcal{H}_\infty$ norm over all admissible distributed filter gains—is non-convex, making it difficult to solve in general. [s:019] No prior method provided a systematic LMI-based design procedure for deterministic suboptimal distributed filters with guaranteed disturbance attenuation bounds.

## 3. What Solution Worked
The authors provide a centralized design method for constructing distributed filters that achieve suboptimal $\mathcal{H}_2$ or $\mathcal{H}_\infty$ performance. [s:006] The key idea is to relax the optimal problem to a suboptimality version: given a tolerance bound, find filter gains such that the $\mathcal{H}_2$ or $\mathcal{H}_\infty$ norm from disturbance to estimation error is smaller than that bound, while all local filters asymptotically reconstruct the full state. [s:019] [s:005] The existence conditions for suitable gains are expressed as solvability of LMIs. [s:020] For the $\mathcal{H}_2$ case, all LMIs except one are always solvable, making the design procedure particularly constructive. [s:020] The method leverages the detectability decomposition of the system pair $(C, A)$ and the spectral properties of the Laplacian matrix of the strongly connected communication graph to structure the filter gains. [s:036] [s:031]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the distributed filter network.** Each of $N$ local filters receives a portion of the system output and communicates with neighbors over a strongly connected weighted directed graph $\mathcal{G}$ with Laplacian $L$. [s:004] [s:027] [s:030]
2. **Define the performance objective.** Quantify disturbance influence via the $\mathcal{H}_2$ performance (integral of squared estimation error) or $\mathcal{H}_\infty$ performance, requiring the norm to be below a pre-specified upper bound. [s:018] [s:019]
3. **Relax to suboptimality.** Because the optimal problem is non-convex, reformulate as finding gains that keep performance below a given tolerance, making the problem amenable to convex LMI methods. [s:019]
4. **Exploit detectability decomposition.** Transform the system pair $(C, A)$ into detectability form using an orthogonal matrix $T$, separating the detectable subspace $\mathcal{S}^\perp$ from the undetectable subspace $\mathcal{S}$. [s:036] [s:037]
5. **Use Laplacian spectral properties.** For a strongly connected graph, the Laplacian has one zero eigenvalue (eigenvector $\mathbf{1}_N$) and all other eigenvalues in the open right half-plane, which ensures information propagates across the network. [s:031]
6. **Formulate LMI conditions.** Express the existence of suitable filter gains as solvability of LMIs involving a positive definite matrix $P$ satisfying conditions like $A^\top P + PA + C^\top C < 0$ and $\text{tr}(E^\top P E) < \gamma$ for $\mathcal{H}_2$ performance. [s:042] [s:020]
7. **Extract filter gains.** Solve the LMIs to obtain the centralized design, then distribute the resulting gains to each local filter, guaranteeing asymptotic state reconstruction and suboptimal disturbance attenuation. [s:006] [s:020]

## 5. Concrete Walkthrough / Core Equation
Let us verify the core $\mathcal{H}_2$ LMI condition from the paper on a tiny 2-state system. [d:toy_check] Consider a system with $A = \begin{pmatrix} -1 & 0.5 \\ 0 & -2 \end{pmatrix}$, $C = \begin{pmatrix} 1 & 0 \end{pmatrix}$, and disturbance input matrix $E = \begin{pmatrix} 1 \\ 0.5 \end{pmatrix}$. The LMI condition requires finding $P > 0$ such that $A^\top P + PA + C^\top C < 0$ and $\text{tr}(E^\top P E) < \gamma$. [d:toy_check] We pick $P = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ and check both conditions numerically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

A = np.array([[-1.0, 0.5],
              [ 0.0, -2.0]])
C = np.array([[1.0, 0.0]])
E = np.array([[1.0],
              [0.5]])
P = np.array([[2.0, 0.0],
              [0.0, 1.0]])

# Check P > 0 (positive definite)
eigvals_P = np.linalg.eigvalsh(P)
assert np.all(eigvals_P > 0), "P must be positive definite"

# Check LMI: A^T P + P A + C^T C < 0 (negative definite)
Q = A.T @ P + P @ A + C.T @ C
eigvals_Q = np.linalg.eigvalsh(Q)
assert np.all(eigvals_Q < 0), "A^T P + P A + C^T C must be negative definite"

# Check trace condition: tr(E^T P E) < gamma
gamma_bound = 5.0
tr_val = np.trace(E.T @ P @ E)
assert tr_val < gamma_bound, f"tr(E^T P E) = {tr_val} must be < gamma = {gamma_bound}"

print(f"All LMI conditions satisfied. tr(E^T P E) = {tr_val:.4f} < {gamma_bound}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The method's validity rests on two structural prerequisites. First, the communication graph must be strongly connected—this guarantees the Laplacian has exactly one zero eigenvalue and all others in the open right half-plane, which is essential for information to propagate across the entire filter network. [s:031] If the graph is not strongly connected, some filters become isolated from the rest and cannot reconstruct the full state. [s:029] Second, the system pair $(C, A)$ must be detectable—meaning the undetectable subspace $\mathcal{S}$ is trivial ($\mathcal{S} = \{0\}$). [s:035] If undetectable modes exist, no filter can estimate those state components regardless of the gain design. [s:036] The $\mathcal{H}_2$ LMI conditions are particularly well-behaved because all LMIs except one are always solvable, but the $\mathcal{H}_\infty$ case may face additional solvability constraints. [s:020] The method is also limited to linear time-invariant systems and continuous-time dynamics; extensions to time-varying or nonlinear settings are not addressed. [s:003] [s:016]
