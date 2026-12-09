---
schema_version: '2.1'
id: ARXIV-1312.6421
kind: solved_problem
title: Output Synchronization of Nonlinear Systems under Input Disturbances
year: 2013
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2611155222c8ac6441d52e46361a080c4f453d96d289b797dcf2d99320474793
one_sentence_insight: Appending a single node-level internal model driven by aggregated
  neighbor output errors lets incrementally passive nonlinear systems achieve exact
  output synchronization under unknown constant or sinusoidal input disturbances.
the_trick: Each node maintains one internal model subsystem whose input is the aggregated
  neighbor output error (sum over all edges) rather than per-edge errors, so memory
  and communication costs stay independent of network degree. The internal model shares
  the same skew-symmetric matrix A that generates the disturbance dynamics, making
  it inherently passive, and its equilibrium is tuned via observability so that the
  composite Lyapunov derivative cancels the disturbance term exactly.
counterfactual: Without the internal model term, a proportional diffusive controller
  cannot cancel non-identical constant biases, and outputs diverge—as demonstrated
  in the Goodwin oscillator simulation where a disturbance vector of [0.26, 0.8, 0.05,
  0.55] destroys synchronization. An edge-based internal model could cancel disturbances
  but requires one subsystem per neighbor, making costs scale with network degree
  and becoming prohibitive in dense networks.
enabling_conditions:
- Each agent's dynamics must be incrementally passive with passivity shortage gamma
- Network algebraic connectivity mu_2 must satisfy gamma + mu_2 > 0
- Disturbance-generating matrix A must be known (skew-symmetric) though phases and
  magnitudes need not be
- Pair (A, B_i^T) must be observable for internal model design
- Closed-loop solutions must remain bounded
problem_structure:
  objects: N incrementally passive nonlinear subsystems diffusively coupled over a
    connected graph, each with local output y_i, control input u_i corrupted by unknown
    disturbance phi_i(t), and a distributed controller composed of proportional feedback
    and an internal model state zeta_i.
  unknown: A distributed control law bar_u_i such that all outputs y_i(t) converge
    asymptotically to their average (1/N) * 1_N^T y(t).
  constraints: Disturbances lie in the span of a known skew-symmetric exosystem matrix
    A (covering constants and sinusoids of known frequency). The internal model input
    must be the aggregated neighbor error, not per-edge errors. The equilibrium condition
    Pi*phi = L_I*lambda must be satisfiable, requiring Pi*phi to be orthogonal to
    the null space of L_I.
  objective: Asymptotic output synchronization—proving that output differences y_i
    - y_j converge to zero for all node pairs under distributed control with disturbances.
  regime: Continuous-time asymptotic regime on finite connected networks of arbitrary
    size with heterogeneous constant or sinusoidal disturbances of known frequency
    but unknown phase and magnitude.
  invariants: The average output (1/N)*1_N^T y(t) is preserved under the closed-loop
    dynamics. The composite Lyapunov function Z = V + W is non-increasing, and its
    derivative is bounded by -(gamma + mu_2) times a positive semi-definite quadratic
    form in the projected outputs.
failed_attempts:
- approach: Proportional diffusive control u_i = -sum p_ij(y_i - y_j) without disturbance
    compensation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The proportional controller reacts only to output differences and
    has no mechanism to cancel the common-mode disturbance component, so non-identical
    constant biases phi_i immediately break synchronization, as shown in the Goodwin
    oscillator example where phi = [0.26, 0.8, 0.05, 0.55] causes outputs to diverge.
  span: s:017
- approach: Edge-based internal model (one internal model subsystem per edge)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Defining a separate internal model for each edge requires each node
    to maintain one internal model subsystem per neighbor, making memory and communication
    costs scale with network degree, which becomes prohibitive in dense networks under
    processing and communication constraints.
  span: s:004
operator_interface:
  requires:
  - Each agent's dynamics are incrementally passive with known passivity shortage
    gamma
  - Disturbance-generating matrix A (skew-symmetric) is known; phases and magnitudes
    need not be
  - Pair (A, B_i^T) is observable for each agent's internal model design
  - Communication graph is undirected and connected (Laplacian has simple zero eigenvalue)
  - Algebraic connectivity mu_2 satisfies gamma + mu_2 > 0
  produces:
  - Asymptotic output synchronization y_i(t) -> (1/N) sum_j y_j(t) for all agents
  - Full compensation of the disagreement component Pi*phi of the disturbance vector
  - Exact waveform recovery when 1_N^T phi = 0 or a disturbance-free leader exists
  conflicts_with:
  - Unknown disturbance frequency matrix A (internal model cannot be constructed)
  - Directed or disconnected communication graphs (Laplacian structure breaks)
  - Non-incrementally-passive agent dynamics with gamma + mu_2 <= 0
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'Append a node-level internal-model subsystem driven by the aggregated
    neighbor disagreement signal to a proportional diffusive controller, so that the
    projection of an unknown exogenous disturbance onto the disagreement subspace
    is exactly cancelled while the common-mode component is projected out by the diffusive
    coupling.

    '
  before_state: 'A network of incrementally passive agents coupled through a graph
    Laplacian, each subject to a nonidentical persistent disturbance (constant or
    sinusoidal with known frequency but unknown phase and magnitude) that destroys
    output synchronization under proportional feedback alone.

    '
  obstacle: 'The proportional diffusive controller reacts only to pairwise output
    differences and has no mechanism to cancel the common-mode or nonidentical bias
    component of the disturbance; an edge-based internal model could cancel disturbances
    but scales memory and communication linearly with node degree, making it prohibitive
    in dense networks.

    '
  transformation: 'Augment each node with a single internal-model subsystem G_i whose
    dynamics matrix A matches the disturbance-generating exosystem and whose input
    is the aggregated neighbor output error sum_j n_ij(y_i - y_j) rather than per-edge
    errors. The control law becomes u_i = -L_p y_i - L_I eta_i where eta_i is the
    internal-model output. Choose initial conditions of an auxiliary copy system so
    that L_I lambda = Pi phi, cancelling the disturbance disagreement in the composite
    Lyapunov derivative.

    '
  invariant_exploited: 'The orthogonal decomposition R^N = range(1_N) ⊕ null(1_N^T)
    separates the disturbance into a common-mode component (absorbed by the diffusive
    coupling''s invariance under 1_N) and a disagreement component Pi phi (cancelled
    by the internal model). The skew-symmetry A = -A^T makes the internal model incrementally
    passive, so the composite storage function Z = V + W has a non-positive derivative.

    '
  cost_paid: 'One additional dynamic state of dimension dim(A) per node (independent
    of degree), requiring knowledge of the disturbance frequency matrix A, and the
    observability condition (A, B_i^T) must hold. The common-mode disturbance component
    1_N^T phi / N is not compensated, so synchronized outputs may drift from the nominal
    waveform unless this component vanishes or a leader node is designated.

    '
  preconditions:
  - Agent dynamics are incrementally passive with known passivity shortage gamma
  - Disturbance-generating matrix A is known and skew-symmetric
  - Pair (A, B_i^T) is observable for internal model construction
  - Communication graph is undirected and connected
  - gamma + mu_2 > 0 (connectivity exceeds passivity shortage)
  - Closed-loop solutions remain bounded
  failure_modes:
  - Unknown disturbance frequency A prevents internal model construction
  - Disconnected or directed graph topology breaks the Laplacian spectral structure
  - gamma + mu_2 <= 0 means insufficient connectivity to overcome passivity shortage
  - Nonzero common-mode disturbance 1_N^T phi / N causes synchronized outputs to deviate
    from nominal waveform (mitigated by a disturbance-free leader)
  - Unbounded closed-loop trajectories invalidate the Lyapunov argument
sources:
- id: ARXIV-1312.6421
  title: Output Synchronization of Nonlinear Systems under Input Disturbances
  url: https://arxiv.org/abs/1312.6421
solves:
- P-output-synchronization-of-nonlinear-systems-under-input-
uses:
- incremental-passivity-based-dissipation-inequality
- internal-model-principle-exosystem-compensation
- graph-laplacian-diffusive-coupling
- lyapunov-composite-energy-cancellation
breaks_obstacle:
- persistent-nonidentical-input-disturbance-destroys-diffusive-synchronization
- edge-based-internal-model-scales-linearly-with-degree
depends_on: []
combines_with:
- ARXIV-2002.02830
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 53.68
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** By appending a node-level internal model subsystem $G_i$ driven by local output differences to a proportional diffusive controller, incrementally passive nonlinear systems achieve exact output synchronization even under constant or sinusoidal input disturbances with unknown phases and magnitudes [s:003].
- **The Trick:** The internal model $G_i$ is driven by the *aggregated* neighbor output error $\sum_{(i,j)\in E} n_{ij}(y_i - y_j)$ rather than per-edge errors, so each node maintains only one internal model subsystem regardless of its degree, keeping communication and memory costs independent of network size [s:004][s:034].
- **Counterfactual:** Without the internal model term $-L_I\eta$, a constant disturbance $\phi_i$ destroys synchronization because the proportional feedback $u = \phi - L_p y$ cannot cancel non-identical biases, as demonstrated in the Goodwin oscillator simulation where outputs fail to synchronize under $\phi = [0.26, 0.8, 0.05, 0.55]^T$ [s:017][s:018].

## 1. What Was the Problem?
Synchronization of diffusively-coupled nonlinear systems is a well-studied problem with applications to multi-agent systems, power systems, oscillator circuits, and physiological processes [s:001]. Prior work typically assumed homogeneous agents with identical dynamics and no disturbances [s:002]. This paper tackles the harder case where each agent's control input $u_i$ is corrupted by an unknown disturbance $\phi_i(t)$, which can include constant biases (from sensor/actuator offsets) and sinusoidal signals (from vibrations) with unknown phases and magnitudes but known frequencies [s:003][s:020]. The disturbances are modeled as $\dot\xi_i = A\xi_i$, $\phi_i = C\xi_i$ with $A = -A^T$ and $(A,C)$ observable, so $\phi_i$ can represent both constants and sinusoids simultaneously [s:020]. The goal is to design a distributed control $\bar u_i$ such that outputs $y_i$ synchronize asymptotically despite these disturbances [s:021].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard proportional diffusive control $u_i = -\sum_{(i,j)\in E} p_{ij}(y_i - y_j)$ works when there are no disturbances, provided $\mu_2 > -\gamma$ where $\mu_2$ is the algebraic connectivity and $\gamma$ measures the passivity shortage [s:013]. However, adding a nonidentical constant disturbance $\phi_i$ to each input immediately breaks synchronization, as shown in the Goodwin oscillator example where $\phi = [0.26, 0.8, 0.05, 0.55]^T$ causes the outputs to diverge [s:017][s:018]. The proportional controller has no mechanism to cancel persistent biases because it only reacts to output differences, not to the common-mode disturbance component. An edge-based internal model approach (defining a separate internal model for each edge) could in principle cancel disturbances, but it requires each node to maintain one internal model subsystem per neighbor, making memory and communication scale with network degree [s:004][s:034]. This becomes prohibitive in dense networks under processing and communication constraints [s:004].

## 3. What Solution Worked
The control law combines two terms: the standard proportional feedback $-L_p y$ and a new internal-model-based term $-L_I\eta$, where $\eta_i = B_i^T\zeta_i$ and $\zeta_i$ evolves as $\dot\zeta_i = A\zeta_i + B_i\sum_{(i,j)\in E}n_{ij}(y_i - y_j)$ [s:021]. The matrix $A$ is the same skew-symmetric matrix that generates the disturbance dynamics, and $(A, B_i^T)$ is designed to be observable [s:021]. Crucially, the internal model input is the *aggregated* neighbor error, not per-edge errors, so each node needs only one internal model subsystem [s:034]. The key result (Theorem 1) states that if $\gamma + \mu_2 > 0$ and solutions are bounded, outputs synchronize asymptotically to their average [s:023]. The proof exploits incremental passivity of both $\mathcal{H}_i$ and $G_i$ (since $A = -A^T$ makes $G_i$ passive) and constructs a composite Lyapunov function $Z = V + W$ [s:025][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the orthogonal projection $\Pi = I_N - \frac{1}{N}1_N 1_N^T$ and the incremental storage function $V = \sum_i S(\delta x_i)$ projected through $\Pi$, yielding $\dot V \leq -\gamma y^T\Pi y + y^T\Pi u$ [s:025][s:026].
2. Substitute $u = \phi + \bar u = \phi - L_p y - L_I\eta$ to get $\dot V \leq -y^T(\gamma\Pi + L_p)y + y^T(\Pi\phi - L_I\eta)$ [s:027].
3. Introduce auxiliary systems $\dot z_i = Az_i$, $\lambda_i = B_i^T z_i$ and define $\delta_i = \zeta_i - z_i$ with storage $W = \frac{1}{2}\sum_i \delta_i^T\delta_i$, giving $\dot W = (\eta - \lambda)^T L_I y$ [s:028][s:033].
4. Choose $z_i(0)$ via observability matrices so that $\Pi\phi = L_I\lambda$, which cancels the disturbance term in $\dot Z = \dot V + \dot W$ [s:029][s:032][s:033].
5. The remaining bound $\dot Z \leq -(\gamma + \mu_2) y^T Q^T Q y \leq 0$ guarantees $y_i(t) \to \frac{1}{N}1_N^T y(t)$ for all $i$, i.e., output synchronization [s:033][s:023].

## 5. Concrete Walkthrough / Core Equation
Consider a 3-node cycle graph ($p_{ij} = 1$ for neighbors) with incrementally passive agents ($\gamma = 0$) and constant disturbances $\phi = [1, -1, 0]^T$. The internal model uses $A = 0$ (generating constants), $B_i = 1$, so $\dot\zeta_i = \sum_{j\in\mathcal{N}_i}(y_i - y_j)$ and $\eta_i = \zeta_i$. We verify that the equilibrium condition $\Pi\phi = L_I\lambda$ is satisfiable and that the closed-loop drives output differences to zero. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# 3-node cycle graph Laplacian
L_p = np.array([[2, -1, -1],
                 [-1, 2, -1],
                 [-1, -1, 2]], dtype=float)

# Same topology for internal model Laplacian
L_I = L_p.copy()

# Disturbance vector (constant)
phi = np.array([1.0, -1.0, 0.0])

# Projection matrix
N = 3
Pi = np.eye(N) - np.ones((N, N)) / N

# Check Pi * phi is in range(L_I): need Q^T phi_perp = 0 where Q spans null(1_N^T)
# Equivalently, Pi*phi should be orthogonal to null(L_I) = span(1_N)
assert np.allclose(np.ones(N) @ (Pi @ phi), 0.0), "Pi*phi must be orthogonal to 1_N"

# Construct lambda such that L_I @ lambda = Pi @ phi
# Use pseudoinverse
Gamma = np.linalg.pinv(L_I)
lam = Gamma @ (Pi @ phi)
assert np.allclose(L_I @ lam, Pi @ phi), "Equilibrium condition Pi*phi = L_I*lambda must hold"

# Simulate closed-loop: simple integrator dynamics y_dot = u = phi - L_p*y - L_I*eta
# with eta_dot = L_I*y (since A=0, B=1, aggregated input)
# State: [y1,y2,y3, eta1,eta2,eta3]
dt = 0.001
T = 5000
y = np.array([0.5, -0.3, 0.1])
eta = np.zeros(N)

for _ in range(T):
    y_dot = phi - L_p @ y - L_I @ eta
    eta_dot = L_I @ y
    y = y + dt * y_dot
    eta = eta + dt * eta_dot

# Check synchronization: outputs converge to average
y_avg = np.mean(y)
assert np.allclose(y, y_avg, atol=1e-3), f"Outputs should synchronize, got {y}"
print("Synchronization verified: outputs converge to average =", y_avg)
```

## 6. Verification & Where It Breaks
The simulation with four Goodwin oscillators confirms that the control law recovers synchronization under the same disturbance $\phi = [0.26, 0.8, 0.05, 0.55]^T$ that destroyed synchronization with proportional feedback alone [s:037][s:038]. However, the theorem only guarantees synchronization of outputs to their average, not recovery of the nominal oscillation waveform, because the internal model compensates only for $\Pi\phi$ (the deviation of $\phi$ from its average), leaving the common-mode component $\frac{1}{N}1_N 1_N^T\phi$ in the system [s:037]. When $1_N^T\phi = 0$, all disturbances are fully compensated and the synchronized outputs recover their nominal oscillations [s:039][s:040]. A practical workaround is to designate one disturbance-free node as a leader ($\phi_1 = 0$), which recovers both synchronization and the correct oscillation amplitude [s:040][s:041]. The approach requires that the disturbance frequency matrix $A$ is known (though phases and magnitudes need not be), and that $(A, B_i^T)$ is observable for the internal model design [s:020][s:021]. The condition $\gamma + \mu_2 > 0$ must hold, meaning the network connectivity must be sufficient to overcome any passivity shortage in the node dynamics [s:023].
