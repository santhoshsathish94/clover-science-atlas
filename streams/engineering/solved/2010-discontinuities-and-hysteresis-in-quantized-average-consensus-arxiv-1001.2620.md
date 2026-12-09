---
schema_version: '2.1'
id: ARXIV-1001.2620
kind: solved_problem
title: Discontinuities and hysteresis in quantized average consensus
year: 2010
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 6db3d34099ea7bc19e3e1757d4d97e0cd72cae6b70101b5adb22552815983ec3
one_sentence_insight: Replacing the discontinuous quantized-consensus ODE with a Krasowskii differential
  inclusion guarantees solution existence and boundedness, while a hysteretic quantizer eliminates chattering.
the_trick: The authors relax the piecewise-constant right-hand side of the quantized consensus dynamics
  into a set-valued Krasowskii map, defined as the intersection over shrinking neighborhoods of the closed
  convex hull of the vector field. This fills in the convex hull of limiting vector fields at quantization
  boundaries, guaranteeing that complete solutions always exist and remain bounded within the initial
  min/max envelope. A hysteretic quantizer is then layered on top to prevent rapid switching (chattering)
  at boundaries, analyzed via a hybrid-system framework.
counterfactual: Without the Krasowskii relaxation, explicit three-node examples exist where the vector
  field points into the discontinuity surface from both sides, meaning no Carathéodory solution exists
  at all and a positive-measure set of initial conditions yields incomplete solutions. Chattering also
  persists, demanding impractically large communication bandwidth.
enabling_conditions:
- Communication graph must be weakly connected and weight-balanced (Assumption A1)
- Uniform quantizer with fixed step size Delta applied element-wise to neighbor states
- Krasowskii set-valued map decomposes as a Cartesian product over agents, enabling per-agent analysis
problem_structure:
  objects: N real-valued agent states x(t) in R^N evolving over a weakly connected, weight-balanced communication
    graph; a uniform quantizer q_Delta mapping continuous states to a discrete lattice; the graph Laplacian
    L encoding topology and weights.
  unknown: Whether solutions to the discontinuous ODE exist, remain bounded, and converge to a well-defined
    equilibrium set (practical consensus), and whether chattering can be eliminated.
  constraints: The right-hand side -L q_Delta(x) is piecewise constant over open hypercubes of edge Delta,
    with discontinuity hyperplanes orthogonal to canonical basis vectors. The graph must satisfy Assumption
    A1 (weak connectivity and weight balance) for the Laplacian's spectral properties to hold.
  objective: Prove existence and boundedness of solutions, establish average preservation, characterize
    the practical-consensus equilibrium set, and demonstrate chattering elimination via hysteresis.
  regime: Continuous-time regime with finite quantizer resolution Delta > 0; no asymptotic or large-N
    limit is taken—the analysis holds for any fixed N and Delta.
  invariants: The average of agent states x_bar(t) = (1/N) 1^T x(t) is preserved by Krasowskii solutions.
    Solutions remain bounded within the initial min/max envelope [min_i x_i(t_0), max_i x_i(t_0)].
failed_attempts:
- approach: Discrete-time quantized consensus analysis
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Most prior work sidestepped the continuous-time discontinuity problem entirely by focusing
    on discrete-time dynamics, which requires all agents to sample synchronously with the same clock—a
    requirement difficult to satisfy in practice, and lack of synchronicity can disrupt convergence.
  span: s:013
- approach: Direct Carathéodory solution analysis of continuous-time quantized consensus
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: At a quantization boundary hyperplane, the perpendicular components of the vector field
    from either side can have opposite signs (e.g., f_perp_above < 0 and f_perp_below > 0), trapping trajectories
    with no valid classical exit; there exist weakly connected, weight-balanced graphs and initial conditions
    for which no Carathéodory solution exists, and a positive-measure set of initial conditions yields
    solutions that are not even complete.
  span: s:027
- approach: Sliding-mode analysis without hysteresis on discontinuity surfaces
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Even when generalized solutions exist, sliding modes on discontinuity surfaces induce
    chattering—fast information transmission that demands large bandwidth, making the algorithm impractical
    for real deployment.
  span: s:007
operator_interface:
  requires:
  - A piecewise-constant vector field defined on a finite partition of R^n into open cells separated by
    codimension-1 hyperplanes
  - A conserved linear functional (e.g., zero-row-sum matrix ensuring average preservation)
  - A boundedness certificate (e.g., min/max envelope invariance) to guarantee global existence
  produces:
  - Guaranteed existence of complete absolutely continuous solutions via set-valued convex-hull relaxation
  - Convergence to a bounded equilibrium set whose diameter scales with the partition cell size
  - Forward uniqueness and locally finite switching times when augmented with a hysteresis mechanism
  conflicts_with:
  - Communication topology that is not weakly connected or not weight-balanced (spectral properties of
    the coupling matrix fail)
  - Non-uniform or adaptive quantizer boundaries that destroy the Cartesian-product decomposition of the
    Krasowskii set
operator_card:
  operator_class: set_valued_or_filippov_relaxation
  proposed_operator_class: discontinuous_rhs_set_valued_relaxation
  abstract_form: 'Replace a discontinuous piecewise-constant vector field with its Krasowskii set-valued
    convex-hull relaxation at boundary hyperplanes, guaranteeing existence of complete solutions and convergence
    to a resolution-limited equilibrium set, then optionally augment with hysteresis to restore forward
    uniqueness and eliminate chattering.

    '
  before_state: 'A dynamical system on R^n whose right-hand side is piecewise constant over a finite partition
    into open cells, with discontinuity surfaces forming codimension-1 hyperplanes; classical (Carathéodory)
    solutions may fail to exist at boundaries where the perpendicular components of the vector field from
    either side point into the boundary.

    '
  obstacle: 'At a boundary hyperplane, the limiting vector fields from both sides can have perpendicular
    components of opposite sign, trapping trajectories with no valid classical exit; moreover, even when
    generalized solutions exist, sliding modes induce chattering (infinitely fast switching) that is physically
    unrealizable.

    '
  transformation: '(1) Define the Krasowskii differential inclusion by taking, at each boundary point,
    the intersection over all delta>0 of the closed convex hull of the vector field over a delta-ball,
    yielding a set-valued map that decomposes as a Cartesian product over coordinates. (2) Prove existence
    of complete solutions via measurability and local boundedness of the set-valued map. (3) Exploit a
    conserved linear functional (zero-row-sum structure) to establish average preservation and boundedness
    within the initial min/max envelope. (4) Optionally introduce a hysteretic quantizer to prevent rapid
    switching, analyzed via a hybrid-system framework ensuring forward uniqueness and locally finite switching
    times.

    '
  invariant_exploited: 'A linear functional of the state (the average, i.e., normalized sum) is preserved
    along all Krasowskii selections because the coupling matrix has zero row sum; additionally, the min/max
    envelope of the state is non-increasing/non-decreasing respectively, providing a boundedness certificate.

    '
  cost_paid: 'Loss of solution uniqueness (backward non-uniqueness due to sliding modes); convergence
    only to a practical-consensus equilibrium set whose diameter scales with the partition cell size Delta
    rather than to exact consensus; added complexity of hybrid-system analysis when hysteresis is introduced.

    '
  preconditions:
  - The coupling matrix must be positive semi-definite in its symmetric part with a simple zero eigenvalue
    (guaranteed by weak connectivity and weight balance of the underlying digraph)
  - The quantizer must be a uniform grid with fixed step size Delta, so that the Krasowskii set decomposes
    as a Cartesian product over coordinates
  - The vector field must be measurable and locally bounded away from the discontinuity surfaces
  failure_modes:
  - If the coupling topology is not weakly connected or not weight-balanced, the spectral properties underpinning
    boundedness and convergence fail
  - If the quantizer boundaries are non-uniform or adaptive, the Cartesian-product decomposition of the
    Krasowskii set may not hold
  - Without hysteresis, chattering persists on sliding surfaces, demanding infinite communication bandwidth
  - Exact consensus is unattainable under static uniform quantization; the equilibrium set has positive
    diameter proportional to Delta
sources:
- id: ARXIV-1001.2620
  title: Discontinuities and hysteresis in quantized average consensus
  url: https://arxiv.org/abs/1001.2620
solves:
- P-discontinuities-and-hysteresis-in-quantized-average-cons
uses:
- krasowskii_differential_inclusion_relaxation
- convex_hull_sliding_mode_selection
- hysteresis_chattering_elimination
breaks_obstacle:
- discontinuous_rhs_caratheodory_nonexistence
- chattering_from_sliding_modes
depends_on:
- id: W2107396783
  span: s:020
  reason: The paper's standing assumption A1 (weakly connected, weight-balanced digraph) and the Laplacian
    spectral properties underpinning all convergence arguments are exactly the consensus conditions established
    in that node.
combines_with:
- W2150593711
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 58.31
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When continuous-time average consensus agents communicate through uniform quantizers, the resulting discontinuous dynamics can be rigorously analyzed via Krasowskii solutions to guarantee convergence to "practical consensus," and chattering can be eliminated by introducing a hysteretic quantizer studied through a hybrid-system framework [s:003].
- **The Trick:** Replace the discontinuous right-hand side of the quantized consensus ODE with a Krasowskii differential inclusion—taking the intersection over shrinking neighborhoods of the closed convex hull of the vector field—so that solutions always exist and remain bounded, even at quantization boundaries where Carathéodory solutions fail [s:032][s:034].
- **Counterfactual:** Without the Krasowskii relaxation, one can construct explicit examples (e.g., a three-node chain with initial condition $\hat{x}=(\Delta,\frac{3}{2}\Delta,2\Delta)$) where no Carathéodory solution exists at all, because the vector field points into the discontinuity surface from both sides [s:031][s:030].

## 1. What Was the Problem?

The goal is continuous-time average consensus: a network of $N$ agents with states $x(t)\in\mathbb{R}^N$ should satisfy $\lim_{t\to\infty}x(t)=\bar{x}(0)\mathbf{1}$, where $\bar{x}(0)=N^{-1}\mathbf{1}^*x(0)$ [s:019]. In the ideal case, the control law $u=-Lx$ (with $L$ the graph Laplacian) achieves this whenever the communication graph is weakly connected and weight-balanced [s:020][s:021]. However, in real systems—such as robotic networks—agents communicate through finite-precision sensors or digital lossless channels, meaning the communicated neighbor states are quantized to a discrete set of symbols [s:004][s:022]. The quantized dynamics becomes $\dot{x}=-L\mathbf{q}_\Delta(x)$, where $\mathbf{q}_\Delta$ is a uniform quantizer with step size $\Delta$ [s:025]. The fundamental problem is that this right-hand side is discontinuous, so classical ODE solution concepts break down, and one must establish whether solutions exist, remain bounded, and converge to some notion of consensus [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Most prior work on quantized consensus focused on discrete-time dynamics, sidestepping the continuous-time discontinuity problem entirely [s:013]. One might try to study continuous-time quantized consensus by discretizing or sampling the dynamics, but this requires all agents to sample synchronously with the same clock—a requirement difficult to satisfy in practice, and lack of synchronicity can disrupt convergence [s:005]. When one instead works directly in continuous time, the natural solution concept (Carathéodory) fails: there exist weakly connected, weight-balanced graphs and initial conditions for which no Carathéodory solution exists, and a positive-measure set of initial conditions yields solutions that are not even complete [s:027]. The concrete mechanism is that at a quantization boundary hyperplane $S_j$, the perpendicular components of the vector field from either side can have opposite signs (e.g., $f^+_\perp<0$ and $f^-_\perp>0$), trapping trajectories with no valid classical exit [s:029][s:030]. Furthermore, even when generalized solutions exist, sliding modes on these discontinuity surfaces induce chattering—fast information transmission that demands large bandwidth, making the algorithm impractical [s:007][s:008].

## 3. What Solution Worked

The authors adopt a two-pronged solution. First, they define solutions in the Krasowskii sense: an absolutely continuous $x(t)$ is a Krasowskii solution if $\dot{x}\in\mathcal{K}(-L\mathbf{q}_\Delta(x))$ almost everywhere, where $\mathcal{K}$ takes the intersection over all $\delta>0$ of the closed convex hull of the vector field over a $\delta$-ball [s:032]. This guarantees existence of complete solutions for any initial condition [s:034], and solutions remain bounded within the initial min/max envelope [s:036][s:037]. The average of states is preserved by Krasowskii solutions [s:042], which is the key invariant enabling convergence proofs to "practical consensus"—a set of equilibria determined by the communication graph and quantizer resolution [s:010][s:012]. Second, to eliminate chattering, they introduce a hysteretic quantizer and study the resulting dynamics via a hybrid-system approach, proving well-posedness (existence, forward uniqueness, locally finite switching times) and estimating the required data rate [s:011][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model the quantized consensus as a discontinuous ODE.** The dynamics $\dot{x}=-L\mathbf{q}_\Delta(x)$ has a piecewise-constant right-hand side over open hypercubes of edge $\Delta$, with discontinuity surfaces as hyperplanes orthogonal to the canonical basis vectors [s:028][s:025].

2. **Show Carathéodory solutions can fail.** At a boundary $S_j$ where $x_j=(k+\frac{1}{2})\Delta$, compute $f^+_\perp$ and $f^-_\perp$. If these have opposite signs (e.g., $f^+_\perp=-\Delta<0$ and $f^-_\perp=+\Delta>0$), no classical solution can exit the surface in either direction [s:029][s:030][s:031].

3. **Relax to Krasowskii differential inclusion.** Define $\mathcal{K}(-L\mathbf{q}_\Delta(x))=\bigcap_{\delta>0}\overline{\text{co}}\,(-L\mathbf{q}_\Delta(B(x,\delta)))$, which fills in the convex hull of limiting vector fields at boundaries [s:032]. This set-valued map decomposes as a Cartesian product over agents [s:032, Eq. Kcartesianproduct].

4. **Prove existence and boundedness of Krasowskii solutions.** The right-hand side is measurable and locally bounded, guaranteeing local existence; boundedness follows from showing $\min_i x_i(t)\geq m(t_0)$ for all $t\geq t_0$ (and symmetrically for the max), using the fact that at the minimum agent, all Krasowskii selections give $\dot{x}_{\bar{i}}\geq 0$ [s:034][s:035][s:037].

5. **Establish average preservation.** The average $\bar{x}(t)=N^{-1}\mathbf{1}^*x(t)$ is preserved by Krasowskii solutions, which is a key step for all subsequent convergence results [s:042].

6. **Introduce hysteretic quantizer to kill chattering.** A hysteretic mechanism prevents rapid switching at boundaries; the hybrid-system formulation ensures forward uniqueness and locally finite switching times, yielding a practical data-rate estimate [s:011][s:008].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core mechanism on the three-node chain example from the paper: agents 1–2–3 with adjacency $A_{12}=A_{21}=1$, $A_{23}=A_{32}=1$, all other entries zero, and initial condition $\hat{x}=(\Delta,\frac{3}{2}\Delta,2\Delta)$ with $\Delta=1$ [s:031][s:041]. At $\hat{x}$, agent 2 sits exactly on the quantization boundary $x_2=\frac{3}{2}\Delta$. The quantizer gives $\mathbf{q}_\Delta(\hat{x})=(1,2,2)$ from above and $(1,1,2)$ from below. We compute the Krasowskii set $\mathcal{K}(-L\mathbf{q}_\Delta(\hat{x}))$ and verify that a valid sliding solution exists with $\dot{x}_1=\frac{\Delta}{2}$, $\dot{x}_2=0$, $\dot{x}_3=-\frac{\Delta}{2}$ [s:041].

```python
# [d:toy_check]
import numpy as np

Delta = 1.0
# Three-node chain: 1-2-3
A = np.array([[0, 1, 0],
              [1, 0, 1],
              [0, 1, 0]], dtype=float)
L = np.diag(A.sum(axis=1)) - A  # Laplacian

x_hat = np.array([Delta, 1.5 * Delta, 2.0 * Delta])

# Quantizer values from above and below boundary x_2 = 1.5*Delta
q_above = np.floor(x_hat / Delta + 0.5) * Delta  # (1, 2, 2)
q_below = q_above.copy()
q_below[1] = 1.0 * Delta  # just below boundary: q_2 = 1

f_above = -L @ q_above  # vector field from above
f_below = -L @ q_below  # vector field from below

# Perpendicular component at boundary (along e_2)
f_perp_above = f_above[1]  # should be -Delta
f_perp_below = f_below[1]  # should be +Delta

assert np.isclose(f_perp_above, -Delta), f"Expected -{Delta}, got {f_perp_above}"
assert np.isclose(f_perp_below, Delta), f"Expected {Delta}, got {f_perp_below}"

# Krasowskii sliding solution: convex combination lambda*f_above + (1-lambda)*f_below
# with lambda chosen so that the 2nd component is zero (sliding on boundary)
# lambda*(-Delta) + (1-lambda)*(Delta) = 0 => lambda = 0.5
lam = 0.5
v_sliding = lam * f_above + (1 - lam) * f_below
# Expected: (Delta/2, 0, -Delta/2)
assert np.isclose(v_sliding[0], Delta / 2), f"x1 dot: {v_sliding[0]}"
assert np.isclose(v_sliding[1], 0.0), f"x2 dot: {v_sliding[1]}"
assert np.isclose(v_sliding[2], -Delta / 2), f"x3 dot: {v_sliding[2]}"

# Verify average preservation: sum of sliding velocity is zero
assert np.isclose(v_sliding.sum(), 0.0), "Average not preserved!"
```

The assertion checks confirm: (1) the perpendicular components have opposite signs (proving no Carathéodory solution exists), (2) the Krasowskii sliding vector is $(\frac{\Delta}{2},0,-\frac{\Delta}{2})$ matching the paper's Example 2, and (3) the average is preserved along the sliding direction [s:041][s:042].

## 6. Verification & Where It Breaks

The Krasowskii framework guarantees existence of complete solutions and boundedness within the initial min/max envelope [s:034][s:036], but it does **not** guarantee uniqueness—solutions are not backward unique due to sliding modes on discontinuity surfaces [s:040]. Convergence is to "practical consensus," meaning the states converge to a set of equilibria whose size depends on the communication graph topology and the quantizer resolution $\Delta$; exact consensus is unattainable under static uniform quantization [s:012][s:010]. For symmetric graphs, this equilibrium set reduces to the set of true equilibria [s:010]. The hysteretic quantizer resolves the chattering problem and restores forward uniqueness with locally finite switching times, but introduces the complexity of a hybrid-system analysis [s:011]. The approach breaks down if the communication graph is not weakly connected or not weight-balanced, as the standing assumption $\mathcal{A}1$ is essential for the Laplacian's spectral properties (positive semi-definiteness of $\text{sym}(L)$ and the eigenvalue bound in Lemma 1) that underpin all convergence arguments [s:017][s:021].
