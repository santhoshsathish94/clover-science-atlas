---
schema_version: '2.1'
id: ARXIV-2106.07202
kind: solved_problem
title: Optimal transport in multilayer networks for traffic flow optimization
year: 2021
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: b63145aa43ef90caff8518baece380bfd67621ad1ec31b8f7ff9ddafed67fa0d
one_sentence_insight: A conductivity-dynamics feedback loop on an augmented multilayer
  graph finds optimal passenger flows by minimizing a layer-weighted cost with per-layer
  congestion exponents.
the_trick: Replace the two-tensor multilayer adjacency with a single augmented adjacency
  matrix by introducing auxiliary super nodes that star-connect all layer-instances
  of a shared station, collapsing inter-layer edges into intra-layer edges so the
  entire problem reduces to one linear Kirchhoff solve per iteration. Layer-specific
  congestion exponents β_α then tune flux consolidation or spreading independently
  per transport mode, which a single shared exponent cannot do.
counterfactual: Without per-layer β_α, all layers share one cost function, forcing
  either shortest-path behaviour or uniform congestion sensitivity, which misrepresents
  real multimodal networks where rail is congestion-insensitive but road has wider
  coverage. Without the super-node trick, inter-layer switching at shared stations
  remains a combinatorial assignment problem rather than a single linear solve.
enabling_conditions:
- Each layer has its own topology, edge weights, and congestion-sensitivity exponent
  β_α ∈ (0,2)
- Shared stations across layers are identified and can be replaced by auxiliary super
  nodes
- Flux follows a pressure-driven linear constitutive law F_e = (μ_e / ℓ_e)(p_u − p_v)
- Layer weight w_α ∈ [0,1] scales edge lengths to encode different travel speeds per
  mode
- The conductivity dynamics ṁ_e has a computable fixed point that corresponds to a
  stationary point of J_β
problem_structure:
  objects: A multilayer directed graph with L layers, each layer α having its own
    node set, edge set E_α, edge lengths ℓ_e, and congestion exponent β_α. Shared
    stations across layers are augmented with auxiliary super nodes connected by star-shaped
    inter-super edges, yielding a single adjacency matrix A of size N = N₀ + N_super.
  unknown: The optimal flux distribution F_e for each edge e across all layers, equivalently
    the stationary conductivities μ_e that minimize the multilayer cost J_β.
  constraints: 'Kirchhoff''s current law must hold at every node for each passenger
    type a: Σ_e B_ve F_e^a = S_v^a. Conductivities must remain positive. The cost
    J_β is not strictly convex, so multiple initializations are needed to avoid local
    optima.'
  objective: Minimize the layer-weighted cost J_β = Σ_α Σ_{e∈E_α} ℓ_e ‖F_e‖₂^{Γ(β_α)}
    where Γ(β_α) = 2(2−β_α)/(3−β_α), which interpolates between shortest-path (β→1)
    and congestion-spreading (β→0) regimes per layer.
  regime: Finite multilayer networks with moderate to large edge counts (thousands
    of edges per layer), multiple passenger types, and a small number of inter-layer
    coupling layers (typically 2–3 transport modes).
  invariants: 'Total flux conservation: for each passenger type a, inflow equals outflow
    at every non-source, non-sink node. The stationary point of the conductivity dynamics
    preserves the total cost J_β at convergence. The super-node construction preserves
    the original multilayer connectivity structure.'
failed_attempts:
- approach: Shortest-path minimization on multilayer networks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Shortest-path methods assume all layers share the same cost function,
    which is unrealistic because rail networks are less sensitive to congestion while
    road networks have wider coverage, and they are insensitive to traffic congestion
    so they do not reflect real passenger behaviour.
  span: s:006
- approach: Multi-commodity optimal transport extended to single-layer networks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Optimal transport theory had been extended to multi-commodity settings
    but only for single-layer networks, so no existing formalism could handle distinct
    cost structures, inter-layer edges, and shared-node ambiguities that arise in
    genuinely multilayer transportation networks.
  span: s:007
operator_interface:
  requires:
  - A graph decomposed into layers with per-layer adjacency, edge weights, and a layer-specific
    congestion exponent β_α ∈ (0,2)
  - Shared nodes across layers identified so that super-node augmentation can be applied
  - Source and sink demand vectors specified per commodity (passenger type)
  produces:
  - Steady-state flux distribution F_e on every edge of the augmented graph, minimizing
    a layer-weighted cost J_β
  - Per-edge conductivities μ_e encoding effective transport capacity
  - Pressure field p solving discrete Kirchhoff conservation on the augmented graph
  conflicts_with:
  - Cost functionals requiring strict convexity in flux variables (J_β is not strictly
    convex; multiple initializations needed)
  - Networks where inter-layer coupling cannot be star-decomposed (e.g., hyperedges
    spanning >2 layers)
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A regularized optimal transport problem on a multi-component graph
    is reformulated as minimization of a layer-weighted energy functional J_β over
    flux distributions, solved by a conductivity-dynamics fixed-point iteration that
    alternates a linear Kirchhoff solve with a nonlinear conductance update until
    the energy gradient vanishes.

    '
  before_state: 'A multi-component graph where each component has its own topology,
    edge weights, and congestion-sensitivity exponent, with shared nodes creating
    inter-component coupling that prevents a single-graph formulation.

    '
  obstacle: 'The cost functional couples heterogeneous layers through shared nodes,
    and the objective is non-strictly convex, so direct minimization over the joint
    flux space is ill-posed and shortest-path heuristics cannot capture layer-specific
    congestion sensitivity.

    '
  transformation: '(1) Augment the multi-component graph by replacing inter-component
    edges between shared nodes with auxiliary super-nodes connected by star-shaped
    edges, collapsing the problem to a single adjacency matrix. (2) Assign layer-dependent
    effective edge lengths ℓ_e = w_α · l_e. (3) Iterate: solve the linear Kirchhoff
    system for pressures given current conductivities, then update conductivities
    via a power-law dynamics whose fixed point is the stationary condition of J_β
    = Σ_α Σ_e ℓ_e ‖F_e‖^{Γ(β_α)}.

    '
  invariant_exploited: 'Kirchhoff''s current law (flux conservation at every node)
    is a linear constraint that allows the pressure solve to be a single sparse linear
    system regardless of the number of commodities; the conductivity dynamics is constructed
    so that its fixed point coincides with the stationarity condition of J_β, exploiting
    the identity ∂J_β/∂μ_e = 0 ⟺ μ_e^{β_α} (Δp)²/ℓ_e² = μ_e.

    '
  cost_paid: '(1) N_super auxiliary nodes added to the graph (proportional to number
    of shared stations). (2) Multiple random initializations required because J_β
    is not strictly convex, multiplying wall-clock by the number of restarts. (3)
    Each iteration requires one sparse linear solve of size N × N_commodities plus
    a pointwise conductance update.

    '
  preconditions:
  - Each layer must have a well-defined edge set with positive lengths and a scalar
    congestion exponent β_α ∈ (0,2)
  - Shared nodes must be identifiable so that star-augmentation is well-defined
  - Demand (source/sink) vectors must be specified per commodity on the augmented
    graph
  failure_modes:
  - Non-strict convexity of J_β allows convergence to local minima; without multiple
    restarts the solution may be suboptimal
  - The linear constitutive law (flux proportional to pressure gradient times conductivity)
    cannot capture nonlinear congestion effects beyond what the scalar β_α encodes
  - Super-node augmentation scales linearly with the number of shared stations; extremely
    dense inter-layer connectivity inflates graph size
sources:
- id: ARXIV-2106.07202
  title: Optimal transport in multilayer networks for traffic flow optimization
  url: https://arxiv.org/abs/2106.07202
solves:
- P-optimal-transport-in-multilayer-networks-for-traffic-flo
uses:
- kirchhoff_laplacian_flux_solver
- conductivity_dynamics_fixed_point
- super_node_graph_augmentation
- layer_weighted_cost_functional
breaks_obstacle:
- multilayer_inter_layer_coupling
- shared_node_ambiguity
- heterogeneous_layer_cost_structures
depends_on: []
combines_with:
- ARXIV-2310.17832
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 54.47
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
- **One-Sentence Insight:** Optimal transport on multilayer networks can be solved by a conductivity-dynamics feedback loop whose stationary point minimizes a layer-weighted cost $J_\beta$, where each layer $\alpha$ carries its own congestion-sensitivity exponent $\beta_\alpha$ [s:003][s:025].
- **The Trick:** Replace the two-tensor multilayer adjacency with a single augmented adjacency matrix by introducing auxiliary *super nodes* that star-connect all layer-instances of a shared station, collapsing inter-layer edges into intra-layer edges and reducing the problem to one linear solve per iteration [s:014][s:016].
- **Counterfactual:** Without per-layer $\beta_\alpha$, all layers share the same cost function, forcing either shortest-path behaviour ($\beta=1$) or uniform congestion sensitivity, which misrepresents real multimodal networks where, e.g., rail is congestion-insensitive but road has wider coverage [s:006][s:004].

## 1. What Was the Problem?
Passengers in a city travel across multiple transport modes—bus, tram, subway—each with different speeds, costs, and congestion sensitivities [s:004]. Existing optimal-transport models for network flows were designed exclusively for single-layer networks and could not account for inter-layer switching or layer-specific cost structures [s:007]. The core challenge is to find optimal passenger trajectories and flow distributions on a multilayer network where each layer has its own topology, edge weights, and sensitivity to traffic congestion [s:003][s:010]. Additionally, stations shared across layers create ambiguity: a passenger entering a multi-modal hub could belong to any layer instance, and the model must allocate flow without arbitrarily choosing an entrance [s:014][s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work relied on shortest-path minimization to extract passenger trajectories on multilayer networks [s:006]. This approach has two fundamental limitations. First, it assumes all layers share the same cost function to be minimized, which is unrealistic because, for example, rail networks are less sensitive to congestion while road networks have wider coverage [s:004][s:006]. Second, shortest-path methods are insensitive to traffic congestion and may not reflect real passenger behaviour—empirical studies indicate passengers do not necessarily choose shortest paths [s:006]. Optimal transport theory had been extended to multi-commodity settings for single-layer networks [s:007], but no existing formalism could handle the distinct cost structures, inter-layer edges, and shared-node ambiguities that arise in genuinely multilayer transportation networks [s:007][s:010].

## 3. What Solution Worked
The authors propose a regularized Monge-Kantorovich optimal transport model adapted to multilayer networks [s:007]. The key ingredients are: (1) a super-node construction that replaces inter-layer edges with star-shaped inter-super edges, yielding a single adjacency matrix $A$ instead of two tensors [s:014][s:016]; (2) a layer-dependent weight $w_\alpha \in [0,1]$ that scales edge lengths to control inter-layer coupling [s:018][s:019]; (3) a layer-specific parameter $\beta_\alpha \in (0,2)$ that tunes whether fluxes consolidate ($\beta_\alpha > 1$) or spread out ($\beta_\alpha < 1$) within each layer [s:027]; and (4) a conductivity dynamics $\dot{\mu}_e$ whose stationary point minimizes the multilayer cost $J_\beta = \sum_\alpha \sum_{e \in \mathcal{E}_\alpha} \ell_e \|F_e\|_2^{\Gamma(\beta_\alpha)}$ with $\Gamma(\beta_\alpha) = 2(2-\beta_\alpha)/(3-\beta_\alpha)$ [s:024][s:025][s:026]. The algorithm iterates between solving Kirchhoff's law for pressures and updating conductivities until convergence [s:030][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Build the augmented graph.** Remove inter-layer edges between shared stations and replace them with auxiliary super nodes connected by star-shaped inter-super edges, so the entire multilayer network is described by a single adjacency matrix $A$ with $N = N_0 + N_{\text{super}}$ nodes [s:014][s:016].
2. **Assign layer-dependent edge lengths.** Multiply each edge's physical length $l_e$ by a layer weight $w_{q_e}$ to get effective length $\ell_e = w_{q_e} l_e$, encoding different travel speeds per layer [s:018][s:019].
3. **Initialize conductivities** $\mu_e > 0$ randomly (e.g., i.i.d. uniform on $[0,1]$) [s:031].
4. **Solve Kirchhoff's law** at each iteration: given current $\mu_e$, compute fluxes $F_e^a = (\mu_e / \ell_e)(p_u^a - p_v^a)$ and solve the linear system $\sum_e B_{ve} F_e^a = S_v^a$ for pressures $p_u^a$ [s:021][s:023][s:031].
5. **Update conductivities** via the dynamics $\dot{\mu}_e = \mu_e^{\beta_{q_e}} \frac{\sum_a (p_u^a - p_v^a)^2}{\ell_e^2} - \mu_e$, discretized by finite differences [s:024][s:030].
6. **Iterate until convergence**, measured by $|J_\beta^{(t+1)} - J_\beta^{(t)}|$ falling below a threshold; since $J_\beta$ is not strictly convex, run multiple random initializations and keep the solution with lowest $J_\beta$ [s:030].
7. **Extract optimal fluxes** $\|F_e\|_2$ at convergence, which give the total passenger flow along each edge [s:031][s:032].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny 3-node, single-layer network with edges $e_1=(1,2)$, $e_2=(2,3)$, and one passenger type entering at node 1 ($g^1=1$) and exiting at node 3 ($h_3^1=1$) [d:toy_check]. Set $\ell_{e_1}=\ell_{e_2}=1$, $\beta=1$ (shortest-path regime), and initial conductivities $\mu_{e_1}=\mu_{e_2}=1$ [d:toy_check]. Kirchhoff's law gives $F_{e_1}^1 = F_{e_2}^1 = 1$ (all flow must pass through both edges). The pressure difference across each edge is $p_1 - p_2 = F_{e_1}^1 \ell_{e_1}/\mu_{e_1} = 1$ and $p_2 - p_3 = 1$, so $p_1=2, p_2=1, p_3=0$ [d:toy_check]. The conductivity update at steady state requires $\dot{\mu}_e = 0$, giving $\mu_e^{\beta} \cdot (\Delta p)^2 / \ell_e^2 = \mu_e$, i.e., $\mu_e^{\beta} = 1$ when $\Delta p = 1, \ell_e = 1$. For $\beta=1$, $\mu_e = 1$ is already the fixed point, confirming consistency [d:toy_check]. The cost $J_\beta = \sum_e \ell_e \|F_e\|_2^{\Gamma(\beta)}$ with $\Gamma(1) = 2(2-1)/(3-1) = 1$ yields $J_1 = 1\cdot1^1 + 1\cdot1^1 = 2$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# 3-node chain: 1-2-3, single passenger type, g=1 at node 1, h=1 at node 3
# Edges: e1=(1,2), e2=(2,3), lengths=1, beta=1, mu=1
beta = 1.0
l_e = np.array([1.0, 1.0])
mu = np.array([1.0, 1.0])

# Incidence matrix B (3 nodes x 2 edges)
B = np.array([[ 1,  0],
              [-1,  1],
              [ 0, -1]], dtype=float)

# Source vector: +1 at node 1, -1 at node 3
S = np.array([1.0, 0.0, -1.0])

# Solve B^T diag(mu/l) B p = S for pressures p (gauge: p[2]=0)
conductance = mu / l_e
L = B @ np.diag(conductance) @ B.T  # weighted Laplacian
# Fix gauge by removing last row/col
L_reduced = L[:2, :2]
S_reduced = S[:2]
p_reduced = np.linalg.solve(L_reduced, S_reduced)
p = np.array([p_reduced[0], p_reduced[1], 0.0])

# Compute fluxes
F = np.array([conductance[i] * (p[B[:, i] != 0][0] - p[B[:, i] != 0][1])
              for i in range(2)])

# Verify flux conservation: B @ F == S
assert np.allclose(B @ F, S), "Kirchhoff's law violated"

# Verify fluxes equal 1 (single path, unit demand)
assert np.allclose(F, 1.0), "Flux should be 1 on both edges"

# Verify conductivity fixed point: mu^beta * (dp)^2 / l^2 == mu
dp = np.array([p[0] - p[1], p[1] - p[2]])
assert np.allclose(mu**beta * dp**2 / l_e**2, mu), "Conductivity not at fixed point"

# Verify cost J_beta
Gamma = 2 * (2 - beta) / (3 - beta)
J = np.sum(l_e * np.abs(F)**Gamma)
assert np.isclose(J, 2.0), f"Expected J=2.0, got {J}"
```

## 6. Verification & Where It Breaks
On synthetic 2-layer planar networks (Delaunay triangulations), the model reproduces expected behaviour: the Gini coefficient of flux distribution increases with $\beta_2$, indicating more hierarchical (consolidated) flow, and decreases when $w_2$ is higher (tram less fast than bus) [s:037][s:038]. On real data from the Bordeaux bus-tram network ($E_1=2347$ bus edges, $E_2=112$ tram edges), with $\beta_1=0.5$, $\beta_2=1.5$, $w_2=0.2$, the tram layer absorbs $f_2=17\%$ of total flow despite having far fewer edges [s:040][s:041]. The cost $J_\beta$ is **not strictly convex** in general, so the algorithm may converge to a local optimum; the authors recommend multiple random initializations and selecting the solution with the lowest $J_\beta$ [s:030]. The model assumes fluxes follow a pressure-driven linear constitutive law (Eq. flux), which may not capture nonlinear congestion effects beyond what $\beta$ encodes [s:021][s:024]. The super-node construction adds $N_{\text{super}}$ auxiliary nodes, increasing graph size, though this is the number of multi-modal stations only [s:016].
