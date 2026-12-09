---
schema_version: '2.1'
id: ARXIV-1605.03651
kind: solved_problem
title: Minimum-Rank Dynamic Output Consensus Design for Heterogeneous Nonlinear Multi-Agent Systems
year: 2016
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: d6439662388dee58556fb7f01e7d11aa570eceb1a50cb9022f5cd142d4d9c520
one_sentence_insight: Feedback-linearizing each heterogeneous nonlinear agent and reshaping the linearized
  subsystems to share a single pole at the origin collapses the Riccati equation to a scalar, yielding
  a rank-1 consensus controller valid for any positive.
the_trick: Choose the feedback-linearization free parameters b_2 through b_r so the common matrix A has
  exactly one eigenvalue at zero and all others strictly in the open left half-plane, then set the Riccati
  weighting Q_1 equal to nu q_1 nu^T, a rank-1 outer product built from the left eigenvector nu of A for
  eigenvalue zero. This makes the algebraic Riccati equation rank-1 and solvable in closed form, eliminating
  numerical iteration and removing any lower bound on the coupling gain mu.
counterfactual: Without the rank-1 Q_1 construction, one must solve a full r-by-r Riccati equation numerically
  for each agent, which becomes computationally expensive for high relative-degree agents. Without the
  feedback-linearization step, heterogeneous agents with different vector relative degrees cannot be mapped
  to a common linear form, and no static consensus controller exists.
enabling_conditions:
- Each agent's internal dynamics eta_i must be Input-to-State Stable (ISS) so bounded xi_i guarantees
  bounded eta_i.
- The directed communication graph must contain a spanning tree so all nonzero Laplacian eigenvalues have
  positive real parts.
- The observability condition (Q_1^{1/2}, A) must hold so the Riccati solution P_1 is positive definite.
- Exact knowledge of the nonlinearities alpha_i and beta_i is required for exact feedback-linearization
  cancellation.
problem_structure:
  objects: N heterogeneous MIMO nonlinear agents with distinct state dimensions, relative degrees, and
    nonlinear functions, communicating over a directed (possibly switching) graph with adjacency weights
    a_ij.
  unknown: A distributed cooperative control law v_i for each agent such that all agent outputs y_i(t)
    asymptotically converge to a common trajectory using only local neighbor information.
  constraints: Agents are heterogeneous (different n_i, r_i, f_i, g_i, h_i); the graph is directed and
    may switch randomly; component subgraphs need not be balanced; internal dynamics must be ISS; exact
    model knowledge of alpha_i and beta_i is assumed.
  objective: Prove that lim_{t to infinity} |y_i(t) - y_j(t)| = 0 for all agent pairs i, j under the designed
    rank-1 cooperative controller with any mu > 0.
  regime: Finite-agent, finite-dimensional nonlinear multi-agent systems with arbitrary (but bounded)
    relative degrees r_i and directed communication topologies possessing a spanning tree.
  invariants: The augmented linearized subsystems share an identical matrix pair (A, B) with exactly one
    eigenvalue at the origin; the left eigenvector nu of A for eigenvalue zero defines the rank-1 structure;
    the spanning-tree property guarantees all nonzero Laplacian eigenvalues have positive real parts.
failed_attempts:
- approach: Passivity-based and internal-model-principle consensus designs for nonlinear multi-agent systems.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These methods required restrictive assumptions such as passive agent dynamics, relative
    degree one or two, or SISO affine structure, making them inapplicable to MIMO nonlinear agents with
    arbitrary relative degrees.
  span: s:007
- approach: LQR-based linear consensus controllers requiring undirected fixed topologies or yielding only
    sub-optimal solutions.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing LQR-based consensus methods either produced only sub-optimal controllers or
    required undirected, fixed communication topologies, and could not guarantee rank-1 structure for
    the cooperative control input matrix.
  span: s:006
- approach: Coupling-strength designs demanding mu >= 1/Re(lambda_min(L)) with adaptive estimation for
    unknown graph parameters.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The required lower bound on mu is a global quantity that grows large for sparse graphs
    with many agents, making the design conservative and necessitating adaptive estimation that adds significant
    complexity.
  span: s:038
operator_interface:
  requires:
  - Each agent's nonlinear dynamics must be input-output feedback-linearizable via a known diffeomorphism
    with ISS internal dynamics
  - The directed communication graph must contain a spanning tree (guaranteeing all nonzero Laplacian
    eigenvalues have positive real part)
  - All agents must share a common output dimension and be augmented to a common relative degree r
  produces:
  - A rank-1 cooperative control law guaranteeing output consensus for any positive coupling strength
    mu > 0
  - A fully analytical (non-iterative) Riccati solution parameterized by a single scalar q1
  conflicts_with:
  - Agents whose internal dynamics are not Input-to-State Stable (feedback linearization invalid)
  - Communication graphs lacking a spanning tree (nonzero Laplacian eigenvalues may have non-positive
    real part)
  - Systems with significant model uncertainty in the nonlinearities alpha_i, beta_i (exact cancellation
    fails)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Heterogeneous nonlinear subsystems with distinct dimensions and relative degrees are
    transformed via feedback linearization and dynamic augmentation into identical linear subsystems sharing
    a single marginally stable mode, then reduced to a rank-1 cooperative control law by exploiting the
    left eigenvector of the zero eigenvalue to collapse a matrix Riccati equation to a scalar.

    '
  before_state: 'N heterogeneous nonlinear MIMO subsystems with distinct state dimensions, distinct relative
    degrees, and distinct nonlinear dynamics, coupled over a directed graph, with no common linear representation
    and no known static consensus protocol.

    '
  obstacle: 'Heterogeneity in relative degrees and nonlinear structure prevents mapping all agents to
    a common linear form; even after linearization, the resulting Riccati equation is full-rank and computationally
    expensive, and prior coupling-strength conditions depend on global graph quantities (minimum Laplacian
    eigenvalue real part) that scale poorly.

    '
  transformation: '(1) Apply input-output feedback linearization to each agent, cancelling nonlinearities
    and extracting a chain-of-integrators normal form with ISS internal dynamics. (2) Augment each agent
    with a dynamic compensator of order r - r_i so all augmented subsystems share identical (A, B) with
    exactly one eigenvalue at the origin. (3) Choose the state-cost matrix Q1 as the rank-1 outer product
    of the left eigenvector nu of A for eigenvalue 0, reducing the algebraic Riccati equation to a scalar
    equation solvable analytically. (4) Set the cooperative gain as v_i = -mu * sqrt(q1 * r_hat) * nu^T
    * sum_j a_ij (xi_i - xi_j), valid for any mu > 0.

    '
  invariant_exploited: 'The left eigenvector nu of A for eigenvalue 0 satisfies nu^T A = 0, so the rank-1
    cost Q1 = nu * q1 * nu^T commutes with the zero-eigenvalue structure of A, collapsing the Riccati
    equation to a scalar fixed point; additionally, the spanning-tree condition guarantees Re(lambda_k)
    > 0 for all nonzero Laplacian eigenvalues, ensuring that the single marginally stable mode is stabilized
    for any positive coupling strength.

    '
  cost_paid: 'Requires exact knowledge of the nonlinear functions alpha_i and beta_i for feedback linearization
    (no robustness to model uncertainty); requires ISS of internal dynamics (zero-dynamics stability);
    requires augmentation to the maximum relative degree r, increasing controller dimension for agents
    with lower relative degree; requires computation of the left eigenvector nu of A (cheap, but non-trivial
    for high r).

    '
  preconditions:
  - Each agent's nonlinear dynamics are input-output feedback-linearizable with known diffeomorphism and
    known alpha_i, beta_i
  - Internal (zero) dynamics of each agent are Input-to-State Stable
  - The directed communication graph contains a spanning tree
  - All agents share the same output dimension
  failure_modes:
  - Internal dynamics are not ISS, so bounded input-output states do not guarantee bounded internal states,
    invalidating the feedback linearization
  - Communication graph lacks a spanning tree, allowing nonzero Laplacian eigenvalues with non-positive
    real part, destroying the stability argument for arbitrary mu > 0
  - Observability of (Q1^{1/2}, A) fails, preventing a positive-definite Riccati solution
  - Significant model uncertainty in alpha_i or beta_i degrades or breaks the exact nonlinear cancellation
sources:
- id: ARXIV-1605.03651
  title: Minimum-Rank Dynamic Output Consensus Design for Heterogeneous Nonlinear Multi-Agent Systems
  url: https://arxiv.org/abs/1605.03651
solves:
- P-minimum-rank-dynamic-output-consensus-design-for-heterog
uses:
- input-output-feedback-linearization
- dynamic-compensator-augmentation
- rank-one-riccati-reduction
- laplacian-eigenvalue-stability-shifting
breaks_obstacle:
- heterogeneous-nonlinear-agents-block-static-consensus
- full-rank-riccati-computationally-expensive
- coupling-strength-requires-global-graph-quantity
depends_on: []
combines_with:
- W2107396783
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 48.43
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By input-output feedback linearizing each heterogeneous nonlinear agent and then reshaping the linearized subsystems so they all share an identical closed-loop dynamics with a single pole at the origin, the consensus problem reduces to a rank-1 cooperative control law whose coupling strength $\mu$ can be any positive number [s:003].
- **The Trick:** Choose the feedback-linearization parameters $b_2,\ldots,b_r$ so the common matrix $A$ has exactly one eigenvalue at zero and all others in the open left half-plane, then set $Q_1 = \nu\, q_1\, \nu^T$ (a rank-1 matrix built from the left eigenvector $\nu$ of $A$), collapsing the Riccati equation to a scalar and yielding a fully analytical rank-1 controller [s:041].
- **Counterfactual:** Without this rank-1 trick, one must solve a full $r\times r$ Riccati equation for each agent, which becomes computationally expensive for high relative-degree agents; without the feedback linearization step, heterogeneous agents with different vector relative degrees cannot be mapped to a common linear form, and no static consensus controller exists [s:040] [s:032].

## 1. What Was the Problem?

The problem is to design a distributed output consensus controller for a network of $N$ heterogeneous multi-input multi-output (MIMO) general nonlinear agents communicating over a directed graph, such that all agent outputs $y_i(t)$ converge to a common value [s:003] [s:025]. Each agent $i$ has its own nonlinear dynamics $\dot{x}_i = f_i(x_i) + g_i(x_i)u_i$, $y_i = h_i(x_i)$, with distinct state dimensions $n_i$, distinct relative degrees $r_i$, and distinct nonlinear functions $f_i, g_i, h_i$ [s:023]. The communication topology is directed and may be randomly switching, with component graphs that need not be balanced [s:010]. The goal is to achieve $\lim_{t\to\infty}|y_i(t) - y_j(t)| = 0$ for all agent pairs using only local information exchange along the directed edges [s:025] [s:026].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior consensus designs for nonlinear MASs relied heavily on passivity theory and the internal model principle, but these methods required restrictive assumptions such as passive agent dynamics, relative degree one or two, or SISO affine structure [s:007]. Extensions to MIMO nonlinear agents with arbitrary relative degrees remained out of reach [s:007] [s:008]. On the linear side, existing LQR-based consensus methods either produced only sub-optimal controllers or required undirected, fixed communication topologies [s:006] [s:009]. A critical bottleneck was the coupling strength: most prior works demanded $\mu \geq 1/\mathrm{Re}(\lambda_{\min}(\mathcal{L}))$, a global quantity that grows large for sparse graphs with many agents, making the design conservative and requiring adaptive estimation that adds complexity [s:038]. Furthermore, prior linear consensus controllers could not guarantee rank-1 structure, meaning the cooperative control input matrix had unnecessarily high rank [s:009].

## 3. What Solution Worked

The solution proceeds in two stages. First, input-output feedback linearization is applied to each nonlinear agent via a diffeomorphism $\Phi_i(x_i) = [\xi_i^T, \eta_i^T]^T$, converting the nonlinear dynamics into a normal form where the $\xi_i$-subsystem is a chain of integrators driven by $\alpha_i + \beta_i u_i$, and the $\eta_i$-internal dynamics are assumed Input-to-State Stable (ISS) [s:003] [s:029]. Second, a local dynamic controller of dimension $r - r_i$ (where $r = \max_i r_i$) is appended to each agent so that all linearized subsystems become identical with a common matrix pair $(A, B)$ having a single pole at the origin and the rest in the open left half-plane [s:032] [s:041]. The cooperative control input is then designed via an LQR-based Riccati equation, but by choosing $Q_1 = \nu\, q_1\, \nu^T$ (rank-1), the Riccati equation reduces to a scalar, yielding a fully analytical rank-1 controller $v_i = -\mu\sqrt{q_1\hat{r}}\,\nu^T \sum_{j\in\mathcal{N}_i} a_{ij}(\hat{\xi}_i - \hat{\xi}_j)$ valid for any $\mu > 0$ [s:041] [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Feedback linearization.** Each agent's nonlinear model is transformed via diffeomorphism $\Phi_i$ into normal form, separating the input-output chain $\xi_i$ from the internal dynamics $\eta_i$; the ISS assumption on $\eta_i$ guarantees that bounded $\xi_i$ keeps $\eta_i$ bounded [s:029] [s:030].
2. **Exact input transformation.** The control input is set as $u_i = \frac{1}{\beta_i}[-\alpha_i + \hat{u}_i]$, cancelling the nonlinearities and leaving a pure integrator chain for $\hat{u}_i$ [s:031].
3. **Dynamic controller augmentation.** Since agents have different relative degrees $r_i$, a dynamic compensator of order $r - r_i$ is appended so every agent's augmented linearized subsystem has the same dimension $r$ and the same $(A, B)$ structure [s:032].
4. **Pole placement via $b_2,\ldots,b_r$.** The free parameters $b_2,\ldots,b_r$ in matrix $A$ are chosen so $A$ has exactly one eigenvalue at zero and the remaining $r-1$ eigenvalues in the open left half-plane [s:041].
5. **Rank-1 Riccati reduction.** Setting $Q_1 = \nu\, q_1\, \nu^T$ where $\nu$ is the left eigenvector of $A$ for eigenvalue $0$ makes the Riccati equation rank-1, solvable analytically without numerical iteration [s:041].
6. **Consensus via LQR shift.** Because $A$'s only unstable eigenvalue is at the origin and $\mathrm{Re}(\lambda_k) > 0$ for all nonzero Laplacian eigenvalues (guaranteed by the spanning tree), the gain $\mu\lambda_k B^T P_1$ shifts all closed-loop eigenvalues into the open left half-plane for any $\mu > 0$ [s:019] [s:020] [s:035].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with $r = 3$ (relative degree 3) and a 3-node directed graph with a spanning tree [d:toy_check]. We construct matrix $A$ with one eigenvalue at zero and two in the open left half-plane, compute the left eigenvector $\nu$, form the rank-1 $Q_1$, solve the algebraic Riccati equation via a fixed-point iteration (no scipy needed), and verify that the closed-loop matrix $A - \mu\lambda_k B R B^T P_1$ is stable for any $\mu > 0$ and any nonzero Laplacian eigenvalue $\lambda_k$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Construct A with eigenvalues at 0, -1, -2
# char poly: s(s+1)(s+2) = s^3 + 3s^2 + 2s
A = np.array([[0.0, 1.0, 0.0],
              [0.0, 0.0, 1.0],
              [0.0, -2.0, -3.0]])
eigvals = np.linalg.eigvals(A)
assert abs(eigvals[0]) < 1e-12, f"Expected eigenvalue at 0, got {eigvals}"
assert all(e.real < 0 for e in eigvals if abs(e) > 1e-12), f"Other eigenvalues not in LHP: {eigvals}"

# B = [0, 0, 1]^T (standard controllable form)
B = np.array([[0.0], [0.0], [1.0]])

# Left eigenvector nu for eigenvalue 0: nu^T A = 0
eigvals_w, eigvecs_w = np.linalg.eig(A.T)
idx = np.argmin(np.abs(eigvals_w))
nu = eigvecs_w[:, idx].real
nu = nu / np.linalg.norm(nu)
assert np.allclose(nu @ A, 0, atol=1e-10), f"nu is not left eigenvector: {nu @ A}"

# Rank-1 Q1 = nu * q1 * nu^T
q1 = 1.0
Q1 = q1 * np.outer(nu, nu)
r_hat = 1.0

# Solve algebraic Riccati A^T P + P A + Q1 - r_hat * P B B^T P = 0
# via fixed-point iteration: P_{k+1} solves A_cl^T P + P A_cl = -(Q1 - r_hat K^T K)
# where A_cl = A - B K, K = r_hat B^T P_k
# Use vectorized Kronecker solve with proper 2D RHS
n = 3
P1 = np.zeros((n, n))
for iteration in range(2000):
    K_iter = r_hat * (B.T @ P1).flatten()
    A_cl = A - np.outer(B.flatten(), K_iter)
    # Kronecker form: (I kron A_cl^T + A_cl^T kron I) vec(P) = vec(RHS)
    # Note: vec(A^T P + P A) = (I kron A^T + A^T kron I) vec(P)
    M = np.kron(np.eye(n), A_cl.T) + np.kron(A_cl.T, np.eye(n))
    RHS = -(Q1 - r_hat * np.outer(K_iter, K_iter))
    # Solve M @ vec(P_new) = vec(RHS), then reshape
    P_new = np.linalg.solve(M, RHS.flatten()).reshape(n, n)
    if np.allclose(P_new, P1, atol=1e-12):
        break
    P1 = P_new

# Verify Riccati equation residual
residual = A.T @ P1 + P1 @ A + Q1 - r_hat * P1 @ B @ B.T @ P1
assert np.allclose(residual, 0, atol=1e-8), f"Riccati residual not zero: {residual}"

# Verify P1 is positive definite
eig_P = np.linalg.eigvalsh((P1 + P1.T) / 2)
assert all(eig_P > 0), f"P1 not positive definite: eigenvalues {eig_P}"

# Verify consensus: 3-node directed graph with spanning tree
L = np.array([[1.0, -1.0, 0.0],
              [0.0, 1.0, 0.0],
              [0.0, -1.0, 1.0]])
lap_eigs = np.linalg.eigvals(L)
nonzero_eigs = [e for e in lap_eigs if abs(e) > 1e-10]
assert all(e.real > 0 for e in nonzero_eigs), f"Laplacian eigs not positive real: {lap_eigs}"

# For any mu > 0, A - mu * lambda_k * B @ (r_hat * B^T @ P1) should be stable
R = r_hat  # scalar R for SISO
K = R * (B.T @ P1).flatten()
for mu in [0.01, 0.5, 1.0, 10.0]:
    for lk in nonzero_eigs:
        A_cl = A - mu * lk * np.outer(B.flatten(), K)
        cl_eigs = np.linalg.eigvals(A_cl)
        assert all(e.real < 0 for e in cl_eigs), \
            f"Unstable closed-loop for mu={mu}, lambda_k={lk}: {cl_eigs}"

print("All assertions passed: rank-1 Riccati consensus works for any mu > 0.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The design is verified by confirming that for any $\mu > 0$ and any nonzero Laplacian eigenvalue $\lambda_k$ (which has positive real part when the directed graph has a spanning tree), the closed-loop matrix $A - \mu\lambda_k B R B^T P_1$ has all eigenvalues in the open left half-plane [s:020] [s:035]. The key structural requirement is that $A$'s only eigenvalue on the imaginary axis is at the origin, which is guaranteed by the choice of $b_2,\ldots,b_r$ [s:041]. The method breaks down if: (1) the internal dynamics $\eta_i$ are not ISS, because then bounded $\xi_i$ does not guarantee bounded $\eta_i$ and the feedback linearization is invalid [s:003] [s:030]; (2) the communication graph lacks a spanning tree, because then some nonzero Laplacian eigenvalues may have non-positive real parts, destroying the stability argument [s:015] [s:018]; or (3) the observability condition $(Q_1^{1/2}, A)$ fails, because then the Riccati solution $P_1$ may not be positive definite [s:034] [s:041]. Additionally, the method requires exact knowledge of $\alpha_i$ and $\beta_i$ for feedback linearization; model uncertainty in these nonlinear functions would degrade or break the exact cancellation [s:031].
