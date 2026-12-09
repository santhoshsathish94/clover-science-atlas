---
schema_version: '2.1'
id: ARXIV-1903.03557
kind: solved_problem
title: A study of problems with multiple interdependent components - Part I
year: 2019
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: dc0dfe2504b7b7bbb9759a166393172a329755ad0202705b4c8d2eb169eb25ab
one_sentence_insight: A formal mapping from each component's solution to every other
  component's instance turns vague inter-component coupling into a typed directed
  dependency graph.
the_trick: Define an explicit instance-mapping function χ that takes the solution
  configurations of all other components and outputs a concrete problem instance for
  the target component, then test whether changing one component's solution alters
  that output. If it does, a dependency edge exists; its type — instance, fitness,
  or feasibility — is determined by whether the feasible solution set also changes
  across the altered instances.
counterfactual: Without the formal mapping χ, there is no algorithmic way to detect
  whether a dependency exists or classify its type, making it impossible to build
  a dependency graph or prove NP-completeness of the composite problem via weighted-sum
  reduction.
enabling_conditions:
- Each component has a well-defined instance space, solution space, and feasible subset
- The instance-mapping function χ is explicitly defined for every component
- Component objectives are expressible as a weighted sum of individual component objectives
- At least one component is NP-hard while all components are in NP (for the complexity
  result)
problem_structure:
  objects: A set of n components P = {P_1, ..., P_n}, each with an instance space
    I, a solution space S of N-bitstring configurations, a feasible subset F parameterised
    by instance, an instance-mapping function χ, and a component objective Z.
  unknown: The directed dependency graph G = (P, D) encoding which components depend
    on which and the type of each dependency (instance, fitness, feasibility, or time).
  constraints: Each component's feasible set F^{P_i}(x) is defined only for its own
    instance x; the instance-mapping χ^{P_i} must consume all other components' solutions;
    the overall objective is a weighted sum Z^P = Σ α_k Z^{P_k}.
  objective: Classify every inter-component link by dependency type and prove NP-completeness
    of the composite decision problem when at least one component is NP-hard.
  regime: Finite discrete optimisation with a fixed number of components; complexity
    analysis in the standard NP-completeness framework.
  invariants: The number and identity of components is fixed; dependency types are
    mutually exclusive (fitness-dependency requires identical feasible sets, feasibility-dependency
    requires differing feasible sets); zeroing all but one weight preserves the remaining
    component's hardness.
failed_attempts:
- approach: Informal multi-component problem formulations (Bonyadi et al. and predecessors)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Earlier formulations treated multi-component problems informally
    without precise mathematical definitions of how components interact, leaving no
    way to determine algorithmically whether a dependency exists or what type it is.
  span: s:001
- approach: Unstructured coupling without instance-mapping functions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a formal mapping from one component's solution to another's
    instance, practitioners could not distinguish a weak fitness-dependency from a
    stronger feasibility-dependency, and could not prove complexity results about
    the composite problem.
  span: s:008
- approach: Static decomposition ignoring temporal couplings
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The lack of formalism made it impossible to handle time-dependent
    couplings where one component's output feeds a data stream into another component
    across time windows.
  span: s:023
operator_interface:
  requires:
  - A problem decomposable into a finite set of named components, each with its own
    instance space, solution space, and feasible subset
  - A well-defined mapping function from other components' solution configurations
    to each component's concrete instance
  - A scalar objective per component that can be aggregated via weighted sum
  produces:
  - A directed dependency graph G=(P,D) with typed edges (instance-, fitness-, feasibility-,
    time-dependency)
  - A complexity classification (NP-completeness) of the composite problem when at
    least one component is NP-hard and all are in NP
  conflicts_with:
  - Problems where inter-component dependencies create emergent hardness not reducible
    to any single component's complexity class
  - Couplings that are purely temporal/streaming without a static instance-mapping
    function
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Decompose a composite problem into formally defined sub-problems
    connected by explicit

    instance-mapping functions, classify every inter-component link by dependency
    type, and

    reduce the composite complexity to the maximum of its parts via weighted-sum aggregation.

    '
  before_state: 'A composite problem with multiple interacting sub-problems whose
    couplings are informal,

    with no precise way to determine whether changing one sub-problem''s solution
    alters another''s

    instance, objective, or feasible set.

    '
  obstacle: 'Without a formal mapping from one sub-problem''s solution to another''s
    instance, dependency

    types cannot be distinguished algorithmically, no dependency graph can be constructed,
    and

    complexity results about the composite problem cannot be proved.

    '
  transformation: 'Define an instance-mapping function χ^{P_i} for each component
    P_i that takes all other

    components'' solution configurations and outputs P_i''s concrete instance; test
    whether varying

    P_j''s solution changes χ^{P_i}''s output (instance-dependency), whether feasible
    sets remain

    identical (fitness-dependency) or differ (feasibility-dependency); assemble a
    directed typed

    dependency graph G=(P,D); define the composite objective as a weighted sum; prove
    NP-completeness

    by zeroing all weights except one hard component''s.

    '
  invariant_exploited: 'The weighted-sum objective is linear in component weights,
    so setting all weights to zero

    except one isolates any single component, preserving its hardness as a lower bound
    on the

    composite — a reduction invariant that holds when all components are in NP.

    '
  cost_paid: 'The model is a structural classification framework, not a solver; it
    requires explicit

    specification of instance-mapping functions for every component pair, which may
    be

    non-trivial to define, and the NP-completeness proof does not capture emergent
    hardness

    arising purely from inter-component interaction.

    '
  preconditions:
  - The composite problem admits a finite decomposition into named components with
    well-defined instance and solution spaces
  - Each component's objective is a real-valued function of its own instance, its
    feasible solution, and other components' solutions
  - All components belong to NP and at least one is NP-hard (for the complexity result)
  failure_modes:
  - Dependencies that create novel computational hardness beyond any individual component's
    complexity class are not captured by the weighted-sum reduction
  - Time-dependent couplings (data streams, time windows) require additional structure
    beyond the static instance-mapping model
  - The exhaustive classification of dependency types into instance/fitness/feasibility
    is conjectured but not proven complete
sources:
- id: ARXIV-1903.03557
  title: A study of problems with multiple interdependent components - Part I
  url: https://arxiv.org/abs/1903.03557
solves:
- P-a-study-of-problems-with-multiple-interdependent-compone
uses:
- instance-mapping-function
- directed-dependency-graph
- weighted-sum-objective-aggregation
breaks_obstacle:
- informal-inter-component-coupling
- unclassifiable-dependency-types
depends_on: []
combines_with:
- W2150593711
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.36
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
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A problem with multiple interdependent components can be formally decomposed into component problems whose instances, feasible sets, and objective values are coupled through explicit mapping functions, enabling a directed dependency graph that classifies every inter-component link as instance-, fitness-, feasibility-, or time-dependency [s:001][s:012].
- **The Trick:** Define a mapping $\chi^{P_i}$ that takes solution configurations of all other components and produces the concrete instance for component $P_i$, then test whether changing a solution in $P_j$ alters that instance — if yes, a dependency edge exists, and its type is determined by whether the feasible set $F^{P_i}$ also changes [s:004][s:007][s:010].
- **Counterfactual:** Without this formal model, one cannot systematically distinguish fitness-dependency (objective values shift) from feasibility-dependency (feasible solution sets shift), making it impossible to construct a dependency graph or prove NP-completeness of the composite problem via weighted-sum reduction [s:008][s:019].

## 1. What Was the Problem?
Many real-world optimisation problems are composed of multiple sub-problems — called components — that cannot be solved in isolation [s:032]. Solving each component to optimality does not guarantee an optimal overall solution because the components interact [s:032]. Prior work by Bonyadi et al. introduced informal notions of such multi-component problems, but lacked a rigorous mathematical model to define and classify the different forms of dependency between components [s:001][s:029]. The concrete challenge was to formalise: (a) what it means for one component's solution to affect another component's instance, fitness, or feasibility; (b) how to represent these dependencies structurally; and (c) how to reason about the computational complexity of the overall problem given its component structure [s:030][s:022].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Earlier formulations treated multi-component problems informally, without precise definitions of how components interact [s:001]. Without a formal mapping from one component's solution to another's instance, there was no way to determine algorithmically whether a dependency exists or what type it is [s:007][s:010]. This meant practitioners could not build a dependency graph, could not distinguish a weak fitness-dependency from a stronger feasibility-dependency, and could not prove complexity results about the composite problem [s:008][s:019]. The lack of formalism also made it impossible to handle time-dependent couplings where one component's output feeds a data stream into another component across time windows [s:023][s:024].

## 3. What Solution Worked
The authors proposed a formal model built on Bonyadi et al.'s definitions but extended with precise mathematical objects: a set of components $P = \{P_1, \dots, P_n\}$, each with its own instance space $I^{P_i}$, solution space $\mathcal{S}^{P_i}$, feasible set $F^{P_i}(x)$, instance-mapping function $\chi^{P_i}$, and component objective $Z^{P_i}$ [s:002][s:003][s:004][s:005]. Three dependency types are formally defined: instance-dependency (changing $P_j$'s solution changes $P_i$'s instance), fitness-dependency (instance changes but feasible sets stay the same), and feasibility-dependency (instance changes and feasible sets differ) [s:007][s:009][s:010]. A fourth type, time-dependency, captures data-stream couplings across time windows [s:024]. These definitions yield a directed dependency graph $G = (P, D)$ that makes the structure of any multi-component problem explicit [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define component structure.** Each component $P_i$ has an instance set $I^{P_i}$, a solution set $\mathcal{S}^{P_i}$ of $N$-bitstring configurations, and a feasible subset $F^{P_i}(x)$ for each instance $x$ [s:002][s:003].
2. **Define the instance-mapping $\chi^{P_i}$.** This function takes solution configurations of all other $n{-}1$ components and maps them to a concrete instance of $P_i$, making inter-component coupling explicit [s:004].
3. **Define the component objective $Z^{P_i}$.** It maps an instance, a feasible solution, and all other components' solutions to a real number, capturing how each component's cost depends on the full configuration [s:005].
4. **Classify dependencies.** Instance-dependency holds when $\chi^{P_i}$ outputs differ for two solutions of $P_j$ [s:007]. Fitness-dependency adds the condition that feasible sets are identical across instances [s:009]. Feasibility-dependency requires that feasible sets differ [s:010].
5. **Build the dependency graph.** Nodes are components; directed edges encode dependency types, yielding $G = (P, D)$ [s:012].
6. **Define the overall objective** as a weighted sum $Z^P = \sum_k \alpha_k Z^{P_k}$, enabling complexity analysis [s:016].
7. **Prove NP-completeness.** If all components are in NP and at least one is NP-hard, the composite decision problem $\widetilde{P}$ is NP-complete, proved by setting $\alpha_j = 0$ for all $j \neq i$ to reduce the hard component [s:019][s:020][s:021].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny two-component problem: $P_1$ is a mini facility-location (FLP) with 3 candidate sites, $P_2$ is a mini vehicle-routing (VRP) with 4 clients [d:toy_check]. We model instance-dependency: the VRP instance (client-to-depot assignment) depends on which depot is chosen in FLP. We encode the instance-mapping $\chi^{P_2}$ as a function that, given the FLP solution (a depot assignment vector), produces a cost matrix for VRP. We then verify that changing the FLP solution changes the VRP instance, confirming instance-dependency per Definition [s:007].

```python
# [d:toy_check]
import numpy as np

# Toy: 2 depots, 4 clients, distances (client x depot)
dist = np.array([
    [10, 20],  # client 0 to depot 0, depot 1
    [15, 10],  # client 1
    [25, 30],  # client 2
    [30, 25],  # client 3
])

# FLP solution: assign each client to depot 0 or 1
flp_sol_A = np.array([0, 0, 1, 1])  # clients 0,1 -> depot 0; clients 2,3 -> depot 1
flp_sol_B = np.array([1, 0, 1, 0])  # clients 0,3 -> depot 1; clients 1,2 -> depot 0

# Instance-mapping chi: given FLP solution, produce VRP cost vector
def chi_vrp(flp_assignment, dist_matrix):
    """For each client, the VRP cost is the distance to its assigned depot."""
    return dist_matrix[np.arange(len(flp_assignment)), flp_assignment]

# Compute VRP instances under both FLP solutions
vrp_instance_A = chi_vrp(flp_sol_A, dist)
vrp_instance_B = chi_vrp(flp_sol_B, dist)

# Verify instance-dependency: chi outputs differ => P2 is instance-dependent on P1
assert not np.array_equal(vrp_instance_A, vrp_instance_B), \
    "chi should produce different VRP instances for different FLP solutions"

# Verify the specific values
# flp_sol_A: client0->depot0(10), client1->depot0(15), client2->depot1(30), client3->depot1(25)
assert np.array_equal(vrp_instance_A, [10, 15, 30, 25]), f"VRP instance A mismatch: got {vrp_instance_A}"
# flp_sol_B: client0->depot1(20), client1->depot0(15), client2->depot1(30), client3->depot0(30)
assert np.array_equal(vrp_instance_B, [20, 15, 30, 30]), f"VRP instance B mismatch: got {vrp_instance_B}"

# Confirm: client 0 and client 3 changed depot, so their costs differ
assert vrp_instance_A[1] == vrp_instance_B[1], "Client 1 unchanged"
assert vrp_instance_A[2] == vrp_instance_B[2], "Client 2 unchanged"
assert vrp_instance_A[0] != vrp_instance_B[0], "Client 0 should differ"
assert vrp_instance_A[3] != vrp_instance_B[3], "Client 3 should differ"
```

## 6. Verification & Where It Breaks
The model's NP-completeness proof relies on the weighted-sum objective and the ability to zero out all but one component's weight [s:019][s:021]. This works cleanly when components are in NP and at least one is NP-hard, but the proof does not extend to cases where dependencies create novel hardness beyond the components' individual complexity [s:018]. The dependency classification assumes that instance-dependency manifests only as fitness- or feasibility-dependency — the authors conjecture this but do not prove it exhaustively [s:008]. Time-dependency is defined at a high level and requires additional structure (data streams, time windows, sub-problem decomposition) that the static model does not fully capture [s:023][s:024]. The model also does not prescribe solution algorithms; it is a structural classification framework, not a solver [s:030].
