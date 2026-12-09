---
schema_version: '2.1'
id: ARXIV-2211.07412
kind: solved_problem
title: Model of spatial competition on discrete markets
year: 2022
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: db2a1eed8e601de05657bd870061c5b1258462bac7645e0fd917bd7fc935f510
one_sentence_insight: Coupling buyer random walks on a graph to adaptive seller pricing
  reproduces Hotelling fixed prices, Edgeworth cycles, and a measurable competition
  dimension from topology alone.
the_trick: The authors couple a Markov-chain buyer distribution to a price-adaptive
  game so that the spatial topology of the market enters the equilibrium conditions,
  turning graph structure into a measurable economic variable. Buyers are random walkers
  whose transition matrix depends on delivered prices; their stationary distribution
  feeds back into sellers' payoff calculations and price updates, creating a closed
  dynamical loop. This feedback—prices shape buyer flows, buyer flows shape payoffs,
  payoffs drive price changes—generates both fixed-point and cyclic equilibria from
  a single mechanism.
counterfactual: Without the feedback loop between buyer distribution and prices, the
  model would collapse to a static Hotelling setup with no capacity for cycles, bounded
  rationality, or topology-dependent competition scaling. Buyer locations would remain
  fixed or exogenous, so the model could never capture how prices attract or repel
  buyers who then change the competitive landscape.
enabling_conditions:
- Buyers modeled as random walkers on an undirected graph with a transition matrix
  dependent on delivered prices
- A bounded-rationality parameter w controlling the fraction of fully informed buyers
  versus lazy walkers gated by a price-difference threshold
- Aperiodicity of the Markov chain on a connected graph guaranteeing a unique stationary
  distribution
- Two price-update rules (One-Step and Best Response) enabling both convergence and
  cyclic dynamics
- Normalized seller distance d'' as a control parameter governing regime transitions
  between fixed-point and cyclic equilibria
problem_structure:
  objects: An undirected graph with sellers placed at nodes, buyers as random walkers
    on the same graph, a price-dependent transition matrix Pi, delivered prices P_{i,alpha}
    = d_{i,alpha} + p_alpha, and a stationary buyer distribution phi*.
  unknown: The equilibrium price vector and buyer distribution on arbitrary graph
    topologies, including whether the system converges to fixed prices or enters cyclic
    (Edgeworth) oscillations, and the scaling exponent m_d of average price with market
    size.
  constraints: The Markov chain must be aperiodic on a connected graph to guarantee
    a unique stationary distribution. Sellers are restricted to two competitors. Buyer
    information level w and price-difference threshold Delta_p_T bound the rationality
    regime. Seller positions are fixed on the graph.
  objective: Identify the dynamical equilibrium (fixed-point or cyclic) of coupled
    price-buyer dynamics as a function of graph topology, seller distance, and buyer
    rationality, and extract a measurable competition dimension m_d from price scaling.
  regime: Finite discrete graphs of arbitrary topology, ranging from simple chains
    to real city street networks, with market size N controlling the asymptotic scaling
    regime.
  invariants: The stationary distribution phi* is unique for a given transition matrix
    on a connected aperiodic graph. The normalized seller distance d'' is invariant
    under rescaling and governs regime membership. The delivered-price ordering determines
    buyer flow direction at each node.
failed_attempts:
- approach: Hotelling linear-city model with continuous space and perfect rationality
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Hotelling model's continuous-space assumption locks it to simple
    geometries and cannot represent real street networks or feature-similarity graphs,
    and it cannot handle bounded-rational buyers or dynamic price adjustment.
  span: s:003
- approach: Bertrand's original paradox predicting zero profit with two sellers
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Bertrand's original paradox predicted zero profit even with two sellers,
    and Edgeworth's capacity-constrained fix introduced cycles but remained abstract
    without a mechanism to connect topology to equilibrium structure.
  span: s:003
- approach: Integrating bounded rationality and information costs into the Hotelling
    framework
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Incorporating bounded rationality and information costs into the
    Hotelling framework proved extremely difficult and was explicitly flagged as challenging
    to integrate within the existing continuous-space paradigm.
  span: s:004
- approach: Static or exogenous buyer-location models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Buyer locations were treated as fixed or exogenous, so the model
    could never capture how prices attract or repel buyers who then change the competitive
    landscape, and no prior approach offered a single dynamical mechanism producing
    both convergence and cycles.
  span: s:005
operator_interface:
  requires:
  - An undirected connected graph with a well-defined shortest-path metric
  - A tunable information parameter w ∈ [0,1] controlling agent rationality
  - A price-update rule (one-step or best-response) with bounded step size or unrestricted
  produces:
  - A unique stationary agent distribution φ* on the graph nodes
  - Equilibrium prices (fixed-point or cyclic) determined by graph topology and w
  - A measurable competition-dimension exponent m_d from price-vs-size scaling
  conflicts_with:
  - More than two competing agents without extension or verification
  - Simultaneous co-evolution of agent positions and prices (no fixed topology)
  - Disconnected or periodic graphs where the Markov chain lacks a unique stationary
    distribution
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'Couple a Markov-chain agent distribution on a graph to a price-adaptive
    game so that

    the stationary distribution feeds back into payoff-driven strategy updates, producing

    fixed-point or cyclic equilibria controlled by graph topology and an information
    parameter.

    '
  before_state: 'A static spatial competition model with fixed agent positions on
    a continuous or

    regular geometry, exogenous agent locations, and no dynamical price-formation
    process;

    equilibria are unique Nash prices but cannot represent arbitrary network structure,

    bounded rationality, or cyclic behavior.

    '
  obstacle: 'Buyer locations are treated as fixed or exogenous, so the model cannot
    capture how

    strategy-driven agent flows reshape the competitive landscape; incorporating bounded

    rationality and arbitrary topology into a single dynamical mechanism was structurally

    blocked.

    '
  transformation: 'Replace exogenous agent locations with random walkers whose transition
    matrix Π depends

    on delivered cost (distance + price); iterate the Markov chain to its unique stationary

    distribution φ*; compute agent payoffs from φ* and update strategies via a bounded
    or

    unbounded rule; close the feedback loop so that strategy changes reshape Π, which

    reshapes φ*, which reshapes payoffs.

    '
  invariant_exploited: 'Aperiodicity of the lazy random walk on a connected graph
    guarantees a unique stationary

    distribution φ* by the Perron–Frobenius theorem, providing a well-defined fixed
    point

    at each strategy-update step even though the full coupled system may oscillate.

    '
  cost_paid: 'Power-iteration to compute φ* at every strategy-update step (O(|E|)
    per iteration);

    restriction to two competing agents for analytical tractability; discrete graph

    approximation of continuous space; no guarantee of convergence to a fixed point

    (cyclic regimes are intrinsic).

    '
  preconditions:
  - The underlying graph must be connected and undirected so the Markov chain is aperiodic
    and irreducible
  - A well-defined shortest-path metric d_{ij} must exist on the graph
  - The information parameter w and price-difference threshold Δp_T must be specified
    to determine the rational vs. bounded-rational agent mix
  failure_modes:
  - When competing agents occupy adjacent nodes on the same side of the graph, no
    stable fixed point exists
  - Extension to more than two competing agents is untested and may not preserve uniqueness
    of φ* under coupled updates
  - Simultaneous co-evolution of agent positions and prices breaks the fixed-graph
    assumption underlying the Markov-chain stationary distribution
  - For w below a critical threshold w_c = 1 − 2/(2 + Δp_T), the system enters a cyclic
    regime with no convergent equilibrium
sources:
- id: ARXIV-2211.07412
  title: Model of spatial competition on discrete markets
  url: https://arxiv.org/abs/2211.07412
solves:
- P-model-of-spatial-competition-on-discrete-markets
uses:
- markov_chain_stationary_distribution
- coupled_dynamical_system_feedback
- graph_topology_as_equilibrium_parameter
breaks_obstacle:
- static_spatial_oligopoly_no_topology
- bounded_rationality_incompatible_with_spatial_competition
- no_unified_dynamics_for_fixed_and_cyclic_equilibria
depends_on: []
combines_with:
- ARXIV-2410.14904
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 59.4
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A dynamical model where buyers are random walkers on a graph—whose stationary distribution feeds back into sellers' price updates—reproduces Hotelling fixed prices, Edgeworth cycles, and a new scaling measure of market competition, all controlled by seller positions and buyer information level [s:005][s:002].
- **The Trick:** Couple a Markov-chain buyer distribution to a price-adaptive game so that the spatial topology of the market enters the equilibrium conditions, turning graph structure into a measurable economic variable [s:005][s:009].
- **Counterfactual:** Without the feedback loop between buyer distribution and prices, the model would collapse to a static Hotelling setup with no capacity for cycles, bounded rationality, or topology-dependent competition scaling [s:004][s:006].

## 1. What Was the Problem?
How do prices form in a spatial market where sellers compete for buyers distributed across a network? Classical oligopoly theory—dating from Bertrand's Paradox through Hotelling's 1929 linear-city model—treats market structure as fixed and ignores the spatial topology of real markets [s:003]. The Hotelling model assumes a continuous line and perfect rationality, yielding a unique Nash equilibrium price, but it cannot handle arbitrary graph topologies, bounded-rational buyers, or dynamic price adjustment [s:004]. The bottleneck is that no existing framework simultaneously incorporates: (1) arbitrary network structure, (2) buyers with limited information, and (3) a dynamical price-formation process that can produce both fixed-point and cyclic equilibria [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Hotelling model's continuous-space assumption locks it to simple geometries and cannot represent real street networks or feature-similarity graphs [s:003]. Bertrand's original paradox predicted zero profit even with two sellers, and Edgeworth's capacity-constrained fix introduced cycles but remained abstract [s:003]. Crucially, incorporating bounded rationality and information costs into the Hotelling framework proved extremely difficult—these aspects were explicitly flagged as challenging to integrate [s:004]. The deeper structural problem is that buyer locations were treated as fixed or exogenous, so the model could never capture how prices attract or repel buyers who then change the competitive landscape [s:005]. No prior approach offered a single dynamical mechanism that naturally produces both convergence to Hotelling prices and Edgeworth cycles depending on parameters.

## 3. What Solution Worked
The authors build a coupled dynamical system on an undirected graph: sellers sit at nodes with prices $p_\alpha, p_\beta$, and buyers are random walkers whose transition matrix $\Pi$ depends on delivered prices $\mathcal{P}_{i\alpha} = d_{i\alpha} + p_\alpha$ [s:009][s:010]. With probability $w$, a buyer is fully informed and moves toward the cheaper seller; with probability $1-w$, the buyer is a lazy random walker constrained by a price-difference threshold $\Delta p_T$ [s:011]. The buyer distribution $\bm{\phi}$ evolves as $\bm{\phi}(t) = \bm{\phi}(t-1)\Pi$ until reaching a unique stationary distribution $\bm{\phi}^*$, at which point sellers compute payoffs $\pi_\alpha = \phi^*_\alpha p_\alpha$ and update prices via either a One-Step (OS) or Best Response (BR) rule [s:013]. This feedback loop—prices shape buyer flows, buyer flows shape payoffs, payoffs drive price changes—generates the full zoo of equilibria [s:005][s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Graph setup:** Place two sellers $\alpha, \beta$ on nodes of an undirected graph; buyers are random walkers on the same graph [s:009].
2. **Buyer transition matrix:** Construct $\Pi$ with informed component (probability $w$, moves along shortest paths to cheaper seller via delivered price $\mathcal{P}_{i\alpha} = d_{i\alpha} + p_\alpha$) and bounded-rational component (probability $1-w$, lazy random walk gated by threshold $\Delta p_T$) [s:010][s:011][s:012].
3. **Stationary distribution:** Because the Markov chain is aperiodic on a connected graph, a unique $\bm{\phi}^*$ exists and is found by power iteration [s:013].
4. **Payoff and price update:** Sellers compute $\pi_\alpha = \phi^*_\alpha p_\alpha$; a randomly chosen seller adjusts price by OS ($\pm \Delta_p$) or BR (unrestricted) to increase payoff [s:013].
5. **Dynamics emerge:** On a chain with $w=1$, OS converges to Hotelling fixed prices $p^H_\alpha = N + (a-b)/3$; BR produces Edgeworth cycles whose period and amplitude depend on normalized seller distance $d''_{\alpha\beta}$ [s:014][s:015][s:016][s:017].
6. **Four regimes:** For $d'' < 0.25$: Edgeworth cycles grow; $0.25 < d'' < 0.5$: cycles shrink; $d'' \approx 0.5$: reverse Edgeworth cycles; $d'' > 0.5$: Hotelling fixed points or irregular oscillations [s:020][s:021][s:022][s:023][s:024].
7. **Competition dimension:** On real city street networks, average equilibrium price scales as $\langle p^*_\alpha \rangle \sim N^{1/m_d}$, defining a measurable "market competition dimension" $m_d$ [s:029][s:030].
8. **Hotelling centrality:** Average payoff of a seller at each node (averaged over opponent positions) defines a new centrality measure that can differ from closeness centrality under BR dynamics [s:031][s:032].

## 5. Concrete Walkthrough / Core Equation
Consider a chain of $N=5$ nodes with sellers at positions $n_\alpha=1$ and $n_\beta=4$, so $a=1$, $b=2$ (distances from the closer extremity), and $d_{\alpha\beta}=3$. The Hotelling equilibrium prices are $p^H_\alpha = N + (a-b)/3 = 5 + (1-2)/3 = 5 - 1/3 = 14/3$ and $p^H_\beta = N - (a-b)/3 = 5 + 1/3 = 16/3$ [s:015]. We verify these satisfy the formula exactly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

N = 5
a, b = 1, 2  # distances from closer extremity

p_alpha_hotelling = N + (a - b) / 3
p_beta_hotelling  = N - (a - b) / 3

# Verify against exact formula from [s:015]
assert np.isclose(p_alpha_hotelling, 14/3), f"Expected 14/3, got {p_alpha_hotelling}"
assert np.isclose(p_beta_hotelling, 16/3),  f"Expected 16/3, got {p_beta_hotelling}"

# Verify delivered price ordering: buyer at node 3 should prefer beta
# P_{3,alpha} = d_{3,alpha} + p_alpha = 2 + 14/3 = 20/3
# P_{3,beta}  = d_{3,beta}  + p_beta  = 1 + 16/3 = 19/3
d_3_alpha = 2  # |3 - 1|
d_3_beta  = 1  # |3 - 4|
P_3_alpha = d_3_alpha + p_alpha_hotelling
P_3_beta  = d_3_beta  + p_beta_hotelling
assert P_3_beta < P_3_alpha, "Buyer at node 3 should prefer beta (lower delivered price)"

print(f"p_alpha^H = {p_alpha_hotelling:.4f}, p_beta^H = {p_beta_hotelling:.4f}")
print(f"P(3,alpha) = {P_3_alpha:.4f}, P(3,beta) = {P_3_beta:.4f}")
print("All checks passed.")
```

## 6. Verification & Where It Breaks
The model recovers Hotelling fixed prices in the continuous limit when $N$ and $d_{\alpha\beta}$ are sufficiently large and buyers are fully informed ($w=1$) under OS updates [s:014][s:016]. Fixed prices hold for all seller positions except when sellers are too close and both on the same side of the chain [s:016]. The Edgeworth cycle regime requires BR updates—OS always converges [s:016]. For bounded rationality ($w < w_c = 1 - 2/(2+\Delta p_T)$), cycles exist with analytically determined min/max prices [s:028]. The competition-dimension scaling $\langle p^*_\alpha \rangle \sim N^{1/m_d}$ is robust to update rule (OS vs. BR give the same scaling) but depends on network topology [s:029]. The model breaks down or requires extension when: sellers are too close on the same side (no stable fixed point), more than two sellers are present (model extends but is untested in the paper), or positions and prices change simultaneously [s:016][s:034].
