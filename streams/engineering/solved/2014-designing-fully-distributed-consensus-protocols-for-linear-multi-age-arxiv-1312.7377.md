---
schema_version: '2.1'
id: ARXIV-1312.7377
kind: solved_problem
title: Designing Fully Distributed Consensus Protocols for Linear Multi-Agent Systems
  With Directed Graphs
year: 2014
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 430084c05b68d38f7489ce9ec319b3052dd7d90eeae98304962a3afffca69403
one_sentence_insight: Time-varying adaptive coupling weights driven by local neighbor
  disagreements eliminate any need for global graph eigenvalue information in distributed
  consensus.
the_trick: Each agent maintains a time-varying coupling weight c_i(t) that grows according
  to a monotonically increasing function of its local disagreement measure, absorbing
  the unknown spectral gap of the Laplacian into the adaptation dynamics. This extra
  degree of freedom replaces the fixed gain that previously required global eigenvalue
  knowledge, so each agent can tune its own coupling strength purely from locally
  observed neighbor states.
counterfactual: Without adaptive coupling weights, each agent must know the minimum
  real part of the nonzero Laplacian eigenvalues—a global quantity requiring full
  knowledge of the communication graph topology. This makes fully distributed implementation
  impossible, especially for critically unstable agent dynamics like double integrators.
enabling_conditions:
- (A, B) must be stabilizable so the algebraic Riccati equation admits a positive-definite
  solution P
- The directed communication graph must contain a directed spanning tree rooted at
  the leader, ensuring L1 is a nonsingular M-matrix with all eigenvalues having positive
  real parts
- The leader's input is assumed zero (or negligible), so the leader state evolves
  independently of follower actions
problem_structure:
  objects: N+1 continuous-time linear agents with dynamics ẋ_i = Ax_i + Bu_i, a directed
    communication graph G with adjacency weights a_ij, the grounded Laplacian submatrix
    L1 ∈ R^{N×N}, and time-varying coupling weights c_i(t).
  unknown: The distributed control gains K, Γ, and the adaptation law for c_i(t) such
    that consensus is achieved without global graph information.
  constraints: Each agent uses only its own state and its neighbors' relative states;
    no agent knows the full graph topology or any eigenvalue of L1; the graph must
    contain a directed spanning tree rooted at the leader.
  objective: Prove that lim_{t→∞} ||x_i(t) − x_0(t)|| = 0 for all followers i, using
    a Lyapunov-based stability argument with adaptive coupling.
  regime: Continuous-time finite-dimensional linear multi-agent systems over fixed
    directed graphs; asymptotic convergence regime (t → ∞).
  invariants: Each c_i(t) is monotonically non-decreasing and bounded above; the consensus
    error ξ → 0 is the unique invariant set under LaSalle's principle; the M-matrix
    property of L1 is preserved under the spanning-tree topology.
failed_attempts:
- approach: Static coupling protocol with fixed gain c requiring knowledge of min_i
    Re(λ_i) of the Laplacian L1
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The coupling gain c must satisfy c ≥ 1/min_i Re(λ_i), but this eigenvalue
    is a global graph property that no individual agent can compute from local neighbor
    information alone, making the protocol impossible to implement in a fully distributed
    fashion.
  span: s:015
- approach: Adaptive consensus protocols designed for undirected communication graphs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing adaptive protocols assumed undirected graph topologies where
    the Laplacian is symmetric, and these constructions did not extend to general
    directed leader-follower graphs where asymmetric communication breaks the symmetry
    needed for the prior Lyapunov arguments.
  span: s:012
operator_interface:
  requires:
  - Agent dynamics (A, B) must be stabilizable so that the algebraic Riccati inequality
    admits a positive-definite solution P
  - Communication digraph must contain a directed spanning tree rooted at the leader
    so that the reduced Laplacian L1 is a nonsingular M-matrix
  - Each agent must have access to its own state and the relative states of its in-neighbors
    (local neighborhood observability)
  produces:
  - Asymptotic consensus (or leader-following) with fully distributed adaptive coupling
    weights that converge to finite steady-state values
  - A Lyapunov certificate V1 whose derivative is negative semi-definite, guaranteeing
    stability without global eigenvalue information
  conflicts_with:
  - Communication digraph lacking a directed spanning tree from the leader (L1 loses
    M-matrix property, eigenvalues may have non-positive real parts)
  - Leader with nonzero unbounded input (protocol assumes zero leader input; bounded
    nonzero input extension remains open)
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'Replace a static coupling gain—whose required magnitude depends
    on a global spectral property of the interconnection topology—with a time-varying
    adaptive gain driven by a monotonically increasing function of local disagreement,
    so that each node''s gain self-tunes to absorb the unknown spectral gap through
    purely local feedback.

    '
  before_state: 'A network of N+1 agents with identical linear dynamics coupled over
    a directed graph, where the static consensus protocol requires each agent to know
    the minimum real part of the nonzero eigenvalues of the reduced Laplacian (a global
    graph invariant) to set the coupling strength.

    '
  obstacle: 'The minimum real part of the nonzero Laplacian eigenvalues is a global
    spectral quantity: computing it requires every agent to know the entire communication
    topology, which is infeasible in fully distributed settings where agents have
    only local neighborhood information.

    '
  transformation: 'Introduce time-varying coupling weights c_i(t) adapted via the
    differential law ċ_i = c_i² ξ_i^T Γ ξ_i, where ξ_i is the local relative-state
    disagreement and Γ is derived from the solution of a local algebraic Riccati inequality.
    The monotonically increasing adaptation function ρ_i(·) provides extra design
    freedom that absorbs the unknown spectral gap, replacing the static gain condition
    c ≥ 1/min Re(λ_i) with a self-tuning mechanism requiring only local information.

    '
  invariant_exploited: 'The reduced Laplacian L1 of a digraph with a directed spanning
    tree is a nonsingular M-matrix, guaranteeing the existence of a positive diagonal
    matrix G such that GL1 + L1^T G is positive definite. This M-matrix property enables
    construction of a weighted quadratic Lyapunov function whose derivative can be
    bounded negative semi-definite without explicit knowledge of eigenvalues.

    '
  cost_paid: 'Each agent must solve a local algebraic Riccati inequality (or equivalently
    an LMI) to obtain the gain matrices K and Γ; the adaptive weights c_i(t) are additional
    dynamic states that must converge (adding N scalar ODEs); the Lyapunov analysis
    requires the mean value theorem for integrals and Young''s inequality to bound
    cross-terms, yielding a conservative lower bound on the auxiliary scalar α.

    '
  preconditions:
  - Pair (A, B) is stabilizable so that the Riccati inequality A^T P^{-1} + P^{-1}
    A - 2 P^{-1} B B^T P^{-1} ≤ 0 admits P > 0
  - The directed communication graph contains a spanning tree rooted at the leader,
    ensuring L1 is a nonsingular M-matrix with all eigenvalues having positive real
    parts
  - Leader input is zero (or negligible); the protocol drives followers to the leader's
    free-response trajectory
  failure_modes:
  - If the digraph lacks a directed spanning tree from the leader, L1 is singular
    or has eigenvalues with non-positive real parts, destroying the M-matrix property
    and invalidating the Lyapunov construction
  - If the leader has a nonzero or unbounded input, the consensus error dynamics acquire
    a forcing term not accounted for in the Lyapunov derivative bound
  - The adaptation law drives c_i to a finite limit only under the stated graph and
    stabilizability conditions; without them, c_i may diverge or the disagreement
    ξ may fail to converge to zero
sources:
- id: ARXIV-1312.7377
  title: Designing Fully Distributed Consensus Protocols for Linear Multi-Agent Systems
    With Directed Graphs
  url: https://doi.org/10.1109/tac.2014.2350391
solves:
- P-designing-fully-distributed-consensus-protocols-for-line
uses:
- adaptive-coupling-weight-feedback
- lyapunov-m-matrix-weighted-error
breaks_obstacle:
- global-spectral-gap-dependency
depends_on: []
combines_with:
- ARXIV-1311.5220
provenance:
  memory_snapshot_sha: f2cedf28fb4a
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 60.42
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A fully distributed adaptive consensus protocol for general linear multi-agent systems with directed graphs can be designed using only each agent's own dynamics and the relative states of its neighbors, eliminating any dependence on global graph eigenvalue information [s:002].
- **The Trick:** Time-varying coupling weights $c_i(t)$ driven by monotonically increasing functions $\rho_i(\cdot)$—inspired by the changing supply function notion—provide extra design freedom that absorbs the unknown graph spectral gap without requiring its computation [s:028].
- **Counterfactual:** Without the adaptive coupling weights, each agent would need to know $\min_i \operatorname{Re}(\lambda_i)$ of the Laplacian $\mathcal{L}_1$, which is global information requiring every follower to know the entire communication graph $\mathcal{G}$ [s:015].

## 1. What Was the Problem?

The problem is to design distributed consensus protocols for a group of $N+1$ agents with general continuous-time linear dynamics $\dot{x}_i = Ax_i + Bu_i$, where $N$ followers must converge to the state of a leader with zero input, over a directed communication graph containing a directed spanning tree rooted at the leader [s:010]. Each agent's state $x_i \in \mathbf{R}^n$ and control input $u_i \in \mathbf{R}^p$ are governed by constant matrices $A$ and $B$ [s:010]. The consensus objective is $\lim_{t\to\infty}\|x_i(t) - x_0(t)\| = 0$ for all followers $i = 1, \ldots, N$ [s:012]. The protocol must be fully distributed—each agent uses only its own state and the relative states of its neighbors, never global graph information [s:003]. This matters for applications like spacecraft formation flying, sensor networks, and cooperative surveillance where spatial distribution and limited sensing make global knowledge impractical [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing static consensus protocols required each agent to know the smallest real part of the nonzero eigenvalues of the Laplacian matrix $\mathcal{L}_1$ associated with the communication graph [s:004]. Specifically, the coupling weight $c$ in the static protocol $u_i = c\tilde{K}\sum_{j=0}^{N} a_{ij}(x_i - x_j)$ must satisfy $c \geq 1/\min_i \operatorname{Re}(\lambda_i)$, where $\lambda_i$ are the nonzero eigenvalues of $\mathcal{L}_1$ [s:014]. For critically unstable agents such as double integrators, this eigenvalue dependence is unavoidable [s:015]. The bottleneck is that $\min_i \operatorname{Re}(\lambda_i)$ is global information: each follower must know the entire communication graph $\mathcal{G}$ to compute it, making the protocol impossible to implement in a fully distributed fashion [s:015]. Prior adaptive protocols for undirected graphs [s:012, s:013] did not extend to general directed leader-follower graphs, leaving a gap for asymmetric communication topologies.

## 3. What Solution Worked

The solution is a distributed adaptive consensus protocol with time-varying coupling weights: $u_i = c_i(t) K \xi_i$, where $\xi_i = \sum_{j=0}^{N} a_{ij}(x_i - x_j)$ is the relative-state disagreement, $c_i(t)$ adapts via $\dot{c}_i = c_i^2 \xi_i^T \Gamma \xi_i$, and $\rho_i(\cdot)$ are smooth monotonically increasing functions satisfying $\rho_i(s) \geq 1$ for $s > 0$ [s:017]. The gains are set as $K = -B^T P^{-1}$, $\Gamma = P^{-1}BB^T P^{-1}$, and $\rho_i(\xi_i^T P^{-1}\xi_i) = (1 + \xi_i^T P^{-1}\xi_i)^3$, where $P > 0$ solves the LMI $A^T P^{-1} + P^{-1}A - 2P^{-1}BB^T P^{-1} \leq 0$ [s:021]. The initial condition satisfies $c_i(0) \geq 1$ [s:017]. This protocol depends only on agent dynamics and neighbor relative states, requiring no eigenvalue information of $\mathcal{L}_1$, making it fully distributed [s:027]. The solvability condition reduces to $(A, B)$ being stabilizable [s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Partition the Laplacian.** Under Assumption 1 (directed spanning tree with leader as root), the Laplacian $\mathcal{L}$ is partitioned so that $\mathcal{L}_1 \in \mathbf{R}^{N \times N}$ contains all follower-to-follower edges, and all eigenvalues of $\mathcal{L}_1$ have positive real parts [s:012].
2. **Establish the M-matrix property.** $\mathcal{L}_1$ is a nonsingular M-matrix, so there exists a positive diagonal matrix $G = \operatorname{diag}(q_1, \ldots, q_N)$ with $q = (\mathcal{L}_1^T)^{-1}\mathbf{1}$ such that $G\mathcal{L}_1 + \mathcal{L}_1^T G > 0$ [s:019]. This is proven via Gershgorin's disc theorem showing strict diagonal dominance [s:020].
3. **Define the consensus error.** Stack $\xi_i = \sum_{j=0}^{N} a_{ij}(x_i - x_j)$ into $\xi$; leader-follower consensus is achieved if and only if $\xi \to 0$ [s:018].
4. **Construct the Lyapunov function.** Use $V_1 = \sum_{i=1}^{N} q_i \xi_i^T P^{-1}\xi_i + \sum_{i=1}^{N} \frac{1}{2\alpha_i}(\tilde{c}_i)^2$, where $\tilde{c}_i = c_i - \alpha$ and $\alpha$ is a positive scalar chosen later [s:022].
5. **Bound the derivative.** Using $G\mathcal{L}_1 + \mathcal{L}_1^T G \geq \hat{\lambda}_0 I$, the mean value theorem for integrals, and Young's inequality, show $\dot{V}_1 \leq -\hat{\alpha}\|\xi\|^2$ after choosing $\alpha \geq \hat{\alpha} + \max_i \frac{2q_i^3}{\hat{\lambda}_0^3}$ and $\hat{\alpha}$ large enough that $\sqrt{\hat{\alpha}}\hat{\lambda}_0 G^{-1} \geq 6I$ [s:024].
6. **Apply LaSalle's invariance principle.** Since $\dot{V}_1 \leq 0$, each $c_i$ is bounded and monotonically increasing, hence converges to a finite value; $\dot{V}_1 \equiv 0$ implies $\xi = 0$, so consensus is achieved asymptotically [s:025].

## 5. Concrete Walkthrough / Core Equation

Consider a 3-node directed graph (leader + 2 followers) where $\mathcal{L}_1 = \begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$, a nonsingular M-matrix [d:toy_check]. We verify the key identity from Lemma 4: computing $q = (\mathcal{L}_1^T)^{-1}\mathbf{1}$ and checking that $G\mathcal{L}_1 + \mathcal{L}_1^T G > 0$ where $G = \operatorname{diag}(q_1, q_2)$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

L1 = np.array([[2.0, -1.0],
               [-1.0, 2.0]])

# Step 1: Compute q = (L1^T)^{-1} @ ones
q = np.linalg.solve(L1.T, np.ones(2))
assert np.all(q > 0), "q must be positive"

# Step 2: Build G = diag(q)
G = np.diag(q)

# Step 3: Verify G @ L1 + L1.T @ G > 0 (positive definite)
M = G @ L1 + L1.T @ G
eigenvalues = np.linalg.eigvalsh(M)
assert np.all(eigenvalues > 0), f"G@L1 + L1.T@G must be positive definite, got eigenvalues {eigenvalues}"

# Step 4: Verify M @ 1 > 0 (strictly diagonally dominant check)
assert np.all(M @ np.ones(2) > 0), "M @ ones must be positive"

print("All assertions passed. Lemma 4 identity verified.")
```

The computation confirms that $q = [1, 1]^T$ (since $\mathcal{L}_1$ is symmetric here), $G = I$, and $G\mathcal{L}_1 + \mathcal{L}_1^T G = 2\mathcal{L}_1$ which has eigenvalues $2$ and $6$, both positive [d:toy_check]. This validates the M-matrix property used in the Lyapunov proof [s:019].

## 6. Verification & Where It Breaks

The protocol is verified via simulation on a network of third-order integrators with a directed communication graph whose weights are randomly chosen within $(0, 3)$ [s:035]. The consensus errors $x_i - x_0$ converge to zero and the adaptive coupling weights $c_i$ converge to finite steady-state values, confirming Theorem 1 [s:036]. The solvability of the LMI (or equivalently the algebraic Riccati equation $A^T Q + QA + I - QBB^T Q = 0$) requires $(A, B)$ to be stabilizable [s:026]. The protocol breaks down if the communication graph does not contain a directed spanning tree with the leader as root, since $\mathcal{L}_1$ would then have zero or negative-real-part eigenvalues, destroying the M-matrix property [s:012]. The leader's input is assumed zero; extending to a leader with bounded nonzero input or to leaderless directed graphs remains open [s:038]. The extension to multiple leaders solves the containment control problem, driving followers into the convex hull spanned by the leaders' states [s:033].
