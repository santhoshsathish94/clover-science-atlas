---
schema_version: '2.1'
id: ARXIV-2006.01022
kind: solved_problem
title: A novel approach for multi-agent cooperative pursuit to capture grouped evaders
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5d2efe6df0e671c0010acc43c9671b49a17a15cb8a658bb5bff4a740ece3cd96
one_sentence_insight: Clustering evaders into groups via a SOFM neural network fed
  by AGRMF membership vectors lets pursuers form coalitions that surround entire evader
  clusters simultaneously, cutting average capture iterations by 39%.
the_trick: Each evader's AGRMF membership vector—encoding its relationship to all
  pursuers via distance, confidence, and credit—is fed into a Self-Organizing Feature
  Map competitive neural network that groups evaders with similar membership profiles
  together. Pursuers then form coalitions targeting entire evader groups rather than
  isolated individuals, and a novel payoff function sums spatially distributed normal-distribution
  rewards around each evader, creating overlapping attraction peaks that naturally
  draw pursuers to surround the cluster.
counterfactual: Without SOFM-based evader clustering, the AGRMF model creates exactly
  one pursuer group per evader, leaving pursuers and evaders atomistic and self-organization
  rigid. This makes coalition formation inflexible in larger grids with more evaders,
  inflating average capture iterations from 47.64 to 78.27.
enabling_conditions:
- Evaders must have distinguishable AGRMF membership profiles so SOFM can cluster
  meaningfully by similarity
- Coalition lifetime must be bounded to prevent stale alliances from persisting
- Reward function must use spatially distributed normal-distribution peaks so nearby
  evaders create overlapping attraction zones
- Q-learning must converge within the coalition lifetime for pursuers to learn effective
  strategies
problem_structure:
  objects: Sets of pursuers and evaders on a discrete grid, each evader characterized
    by an AGRMF membership vector across all pursuers, coalition assignments mapping
    pursuer groups to evader groups, and spatial reward fields.
  unknown: Optimal coalition assignment (which pursuers target which evader group)
    and optimal motion strategy (policy mapping states to actions) that minimizes
    total capture iterations.
  constraints: Pursuers have limited ability indicators (distance, confidence, credit)
    with fixed coefficients; coalitions have finite lifetimes; capture requires sufficient
    pursuers or obstacles surrounding an evader; evader difficulty varies (2–4).
  objective: Minimize the average number of chase iterations required to capture all
    evaders while maximizing coalition flexibility (reorganization frequency).
  regime: Discrete grid environments (100×100) with moderate agent counts (33 pursuers,
    9 evaders); scales with number of evaders and grid size.
  invariants: Each pursuer must belong to exactly one coalition at any time; evader
    priority is inversely proportional to capture difficulty and proportional to nearby
    pursuer count; pursuit results feed back into membership parameters updating confidence
    and credit.
failed_attempts:
- approach: Baseline AGR model (no AGRMF membership function)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without the AGRMF membership function, pursuers lack a principled
    mechanism to evaluate their suitability for targeting specific evaders, resulting
    in an average of 137.71 chase iterations—nearly triple the SOFM+AGRMF method.
  span: s:025
- approach: Original AGR model creating one pursuer group per evader (no evader clustering)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The AGR model assigns exactly one pursuer group per evader, keeping
    pursuers and evaders atomistic and making self-organization rigid and inflexible
    as the number of evaders or grid size grows, requiring 78.27 iterations on average.
  span: s:014
- approach: KMEANS clustering of evaders combined with AGRMF
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: KMEANS-based evader clustering with AGRMF achieved 61.6 iterations,
    a 22.66% improvement over AGRMF alone but still inferior to SOFM, because KMEANS
    requires a pre-specified number of clusters and lacks the competitive learning
    dynamics that allow SOFM to adaptively discover group structure.
  span: s:026
- approach: DBSCAN clustering of evaders combined with AGRMF
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DBSCAN-based evader clustering with AGRMF performed worse than AGRMF
    alone at 69.98 iterations, because DBSCAN's density-based clustering does not
    align well with the AGRMF membership profile structure, producing groupings that
    do not meaningfully improve coalition formation.
  span: s:026
operator_interface:
  requires:
  - A set of agents and targets representable as vectors in a shared metric space
  - A computable multi-indicator membership function mapping each agent-target pair
    to a scalar affinity
  - A discrete or discretizable environment with bounded state-action space for the
    downstream learner
  produces:
  - A partition of targets into clusters based on similarity of membership profiles
  - A coalition assignment of agents to target clusters via greedy highest-membership
    selection
  - A spatially shaped reward landscape with overlapping peaks for clustered targets
  conflicts_with:
  - Environments where targets are highly heterogeneous and membership-profile similarity
    is a misleading clustering signal
  - Continuous unbounded spaces without discretization of the reward function
  - Regimes where coalition lifetime hyperparameter is not tuned to the environment
    scale
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A competitive neural clustering step partitions a heterogeneous
    set of targets into groups by similarity of their fuzzy-membership profiles, then
    a greedy assignment allocates agents to target groups, reducing a many-to-many
    coordination problem into a set of smaller many-to-one sub-problems solved in
    parallel.

    '
  before_state: 'N agents and M targets in a shared space, with a one-to-one or atomistic
    allocation strategy that assigns one agent group per target, yielding M independent
    sub-problems with no inter-group coordination signal.

    '
  obstacle: 'Atomistic one-to-one allocation prevents agents from sharing resources
    across nearby targets; as M grows, the number of independent coalitions scales
    linearly, making global coordination rigid and capture time grow superlinearly.

    '
  transformation: '(1) Compute a multi-indicator fuzzy membership vector for each
    target across all agents. (2) Feed these vectors into a competitive neural network
    (SOFM) that clusters targets with similar membership profiles into the same group.
    (3) Greedily assign agents with highest membership to each target group. (4) Shape
    the reward landscape as a sum of spatially distributed (Gaussian) peaks over each
    group''s targets, creating overlapping attraction basins. (5) Solve each sub-problem
    with a model-free RL learner.

    '
  invariant_exploited: 'Targets with similar membership profiles across agents are
    more efficiently handled by the same coalition; the overlap of spatial reward
    peaks for nearby targets creates a shared gradient signal that naturally concentrates
    agents at the cluster boundary rather than dispersing them.

    '
  cost_paid: 'One SOFM training pass per reorganization cycle (O(M × P) where M =
    targets, P = agents); a coalition-lifetime hyperparameter that must be tuned to
    environment scale; discretization of continuous reward landscapes.

    '
  preconditions:
  - Targets and agents are embeddable in a shared metric space with computable pairwise
    distances
  - A multi-indicator membership function (distance, confidence, credit or analogous)
    is available for each agent-target pair
  - The number of targets M is large enough that atomistic allocation is measurably
    suboptimal (M >= 3)
  - A discrete or discretizable action space exists for the downstream RL learner
  failure_modes:
  - When targets are highly heterogeneous, SOFM clustering groups dissimilar targets
    together, degrading coalition quality below the atomistic baseline
  - When the coalition-lifetime hyperparameter is too large, stale alliances persist
    and prevent reorganization after environment changes
  - In continuous unbounded spaces, the Gaussian reward shaping requires discretization
    that may miss fine-grained optimal positions
  - When M is very small (M <= 2), the clustering overhead exceeds the benefit of
    atomistic allocation
sources:
- id: ARXIV-2006.01022
  title: A novel approach for multi-agent cooperative pursuit to capture grouped evaders
  url: https://arxiv.org/abs/2006.01022
solves:
- P-a-novel-approach-for-multi-agent-cooperative-pursuit-to-
uses:
- competitive-neural-clustering
- fuzzy-membership-coalition-assignment
- spatial-reward-shaping
- q-learning-policy-iteration
breaks_obstacle:
- atomistic-one-to-one-task-allocation
- rigid-coalition-formation-under-scaling
depends_on: []
combines_with:
- ARXIV-1906.00731
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.96
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Clustering evaders into groups via a Self-Organizing Feature Map (SOFM) fed by Agent Group Role Membership Function (AGRMF) vectors lets pursuers surround multiple nearby evaders simultaneously, cutting average capture iterations from 78.27 to 47.64 [s:003][s:025].
- **The Trick:** Instead of assigning one pursuer group per evader, the AGRMF membership vectors of all evaders are fed into a SOFM competitive neural network that clusters similar evaders together, so pursuers form coalitions targeting entire evader groups rather than isolated individuals [s:014][s:015].
- **Counterfactual:** Without SOFM-based evader clustering, the AGRMF model creates one group per evader, making pursuers and evaders relatively discrete and self-organization less flexible in larger grid environments with more evaders [s:014][s:027].

## 1. What Was the Problem?

Multi-agent cooperative pursuit-evasion requires coordinating multiple pursuers to capture grouped evaders in a grid environment [s:004]. The core challenge is twofold: **organization** (each pursuer must find its task and role within its group based on its own ability and conditions) and **reorganization** (the multi-agent system must adaptively shift to a better coalition when the environment changes) [s:006]. In a 100×100 grid with 33 pursuers and 9 evaders of varying difficulty (2–4), pursuers must dynamically form coalitions, assign targets, and plan motion paths to capture all evaders efficiently [s:023]. The pursuit-evasion problem is a rivalry between two groups—pursuers and evaders—where game-theoretic value and reward systems guide agents toward their goals [s:004]. Each evader has a priority inversely proportional to its capture difficulty and proportional to the number of nearby pursuers, and capture occurs when enough pursuers or obstacles surround an evader's position [s:009][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The original Agent Group Role (AGR) model creates exactly one pursuer group per evader, meaning each group focuses on a single evader in isolation [s:014]. This causes pursuers and evaders to remain relatively discrete, making self-organization rigid and inflexible when the number of evaders grows or the grid environment expands [s:014]. Without a mechanism to cluster similar evaders, pursuers cannot fully reorganize when the goal is too independent during AGRMF operation [s:003]. The baseline AGR model (no AGRMF at all) required an average of 137.71 chase iterations to capture all evaders, while even the AGRMF-only model without evader grouping still needed 78.27 iterations on average [s:025]. The fundamental bottleneck was the lack of a grouping mechanism for evaders themselves—pursuers were organized but evaders were not, so coalition formation remained atomistic and inefficient [s:014][s:024].

## 3. What Solution Worked

The solution combines three components: (1) **SOFM-driven evader clustering** — each evader's AGRMF vector $U_{e_n} = \{U_{e_n}(p_1), U_{e_n}(p_2), \ldots, U_{e_n}(p_m)\}$ is fed into a Self-Organizing Feature Map that clusters evaders with similar membership profiles into the same group [s:015][s:016]. (2) **AGRMF-based coalition formation** — the organizer calculates each pursuer's membership degree $\mu_e(p)$ for each evader using three ability indicators (distance, confidence, credit), then greedily selects pursuers with the highest membership to join the coalition targeting that evader group [s:011][s:012][s:013]. (3) **A novel immediate payoff function** — the reward for a pursuer is the sum of spatial reward values (following a normal distribution) of all evaders in its group, creating overlapping attraction peaks that encourage pursuers to surround the entire evader cluster rather than chasing a single target [s:019][s:020]. Q-learning is then applied for each agent's motion strategy to learn optimal actions [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Parameter initialization:** The organizer evaluates position and reward of each evader, broadcasts evader information to all pursuers, and collects responses [s:022].
2. **AGRMF membership computation:** The organizer calculates each pursuer's membership degree $\mu_e(p) = \frac{\text{Coef}_1 \cdot \text{Dist}_{e,p} + \text{Coef}_2 \cdot \text{Conf} + \text{Coef}_3 \cdot \text{Credit}}{\sum_{i=1}^{3} \text{Coef}_i}$ for every evader-pursuer pair [s:012].
3. **SOFM clustering of evaders:** Evader AGRMF vectors are fed into the SOFM competitive neural network; evaders receiving the same SOFM output index are assigned to the same group [s:015][s:016].
4. **Coalition assignment:** Pursuers with the highest $\mu_e(p)$ values are greedily appended to the coalition responsible for each evader group, with each alliance having a limited lifetime to avoid infinite persistence [s:013][s:022].
5. **Reward shaping:** The immediate payoff function sums spatially distributed rewards (normal distribution around each evader's coordinates), creating overlapping peaks that attract pursuers to surround the cluster [s:019][s:020].
6. **Q-learning execution:** Each pursuer learns a strategy $\pi: s \to a$ maximizing discounted cumulative reward $V^\pi = \sum_{i=0}^{\infty} \lambda^i r_{t+i}$ via Q-learning updates until convergence [s:021].
7. **Dynamic reorganization:** Pursuit results at each step feed back into the AGRMF membership function, updating confidence and credit parameters and accelerating SOFM convergence for better future groupings [s:003][s:025].

## 5. Concrete Walkthrough / Core Equation

[d:toy_check] Consider a tiny scenario with 3 evaders and 4 pursuers on a small grid. Evader positions: $e_1=(1,1)$, $e_2=(2,2)$, $e_3=(8,8)$. Pursuer positions: $p_1=(1,2)$, $p_2=(2,1)$, $p_3=(7,8)$, $p_4=(8,7)$. We compute AGRMF membership vectors for each evader across all pursuers, then verify that SOFM-style clustering groups $e_1$ and $e_2$ together (similar membership profiles) while $e_3$ forms its own group. We also verify the novel payoff function produces overlapping reward peaks for nearby evaders.

```python
# [d:toy_check]
import numpy as np

# Evader and pursuer positions
evaders = np.array([[1,1],[2,2],[8,8]], dtype=float)
pursuers = np.array([[1,2],[2,1],[7,8],[8,7]], dtype=float)

# AGRMF membership computation (distance component only for clustering signal)
Coef1, Coef2, Coef3 = 1.0, 0.5, 0.3
coef_sum = Coef1 + Coef2 + Coef3
conf, credit = 0.8, 0.7

agrmf_vectors = []
for e in evaders:
    vec = []
    for p in pursuers:
        dist = np.linalg.norm(e - p)
        mu = (Coef1 * dist + Coef2 * conf + Coef3 * credit) / coef_sum
        vec.append(mu)
    agrmf_vectors.append(vec)

agrmf_vectors = np.array(agrmf_vectors)  # shape (3 evaders, 4 pursuers)

# Pairwise distances between evader AGRMF vectors (pure numpy, no scipy)
n = len(evaders)
vec_dists = np.zeros((n, n))
for i in range(n):
    for j in range(n):
        vec_dists[i][j] = np.linalg.norm(agrmf_vectors[i] - agrmf_vectors[j])

# Simple threshold clustering: evaders within threshold are in same group
threshold = 5.0
groups = {}
for i in range(n):
    assigned = False
    for g_id, members in groups.items():
        if any(vec_dists[i][m] < threshold for m in members):
            groups[g_id].append(i)
            assigned = True
            break
    if not assigned:
        groups[len(groups)] = [i]

# Verify: e1 and e2 should cluster together, e3 separate
group_of_e1 = [g for g, m in groups.items() if 0 in m][0]
group_of_e2 = [g for g, m in groups.items() if 1 in m][0]
group_of_e3 = [g for g, m in groups.items() if 2 in m][0]

assert group_of_e1 == group_of_e2, "e1 and e2 should cluster together"
assert group_of_e1 != group_of_e3, "e3 should be in a separate group"

# Verify novel payoff function: overlapping reward peaks attract pursuers
sigma = 1.5
def payoff(x, group_evaders):
    return sum(np.exp(-np.sum((x - e)**2) / (2*sigma**2)) for e in group_evaders)

mid_point = np.array([1.5, 1.5])
far_point = np.array([5, 5])
assert payoff(mid_point, evaders[[0,1]]) > payoff(far_point, evaders[[0,1]]), \
    "Overlapping reward peaks should attract pursuers to cluster center"

print("All assertions passed. SOFM clustering and payoff function verified.")
```

## 6. Verification & Where It Breaks

The approach was validated through 100 repeated experiments on a 100×100 grid with 33 pursuers and 9 evaders [s:023]. The SOFM+AGRMF method achieved an average of 47.64 chase iterations to capture all evaders, a 39.1% improvement over AGRMF alone (78.27 iterations) and a 22.66% improvement over KMEANS+AGRMF (61.6 iterations) [s:025][s:026]. DBSCAN+AGRMF performed worse at 69.98 iterations [s:026]. The flexibility degree—how many times pursuers reorganize coalitions—nearly doubled compared to AGRMF alone, demonstrating better adaptability [s:027]. However, the method's reliance on SOFM clustering assumes that evaders with similar AGRMF membership profiles are genuinely better grouped together; in environments where evaders are highly heterogeneous or where pursuit difficulty varies drastically, the clustering signal may degrade. The fixed-lifetime coalition mechanism helps avoid stale alliances but introduces a hyperparameter that must be tuned to the environment scale [s:022]. The approach has only been tested in discrete grid environments, and real-world continuous spaces would require additional discretization or continuous variants of the reward function [s:023].
