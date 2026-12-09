---
schema_version: '2.1'
id: ARXIV-2006.00581
kind: solved_problem
title: 'Shared value economics: an axiomatic approach'
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 36e6d107efe940abad7731c5f0d3d6c6cfce41660da9d7b23e4e9ae61a44ecab
one_sentence_insight: Shared value becomes rigorous when formalized as a coalition-formation
  problem whose value functions encode both economic and social utility under multiple-criteria
  rational optimization.
the_trick: 'Replace the vague managerial slogan with three formal axioms—coalition
  formation, sustainability, and consistency—drawn from multiagent systems, utility
  theory, and multiple-criteria decision making. This converts shared-value claims
  into testable logical deductions: a model qualifies as shared-value only if it contains
  a connected coalition, a value function combining at least one economic and one
  social utility, and a rational method for resolving trade-offs.'
counterfactual: Without these axioms, shared value remains a broad concept whose definition,
  measurement, and conflict-resolution rules are unclear, making it impossible to
  classify economic models as shared-value or non-shared-value through logical deduction.
enabling_conditions:
- Agents and their relationships are representable as an undirected graph with well-defined
  feasible coalitions.
- Agent preferences can be decomposed into distinct economic and social utility functions.
- A rational multiple-criteria decision-making method exists to combine conflicting
  objectives within a coalition.
- Coalition value is defined through a characteristic function evaluated over connected
  agent sets.
problem_structure:
  objects: Agents (firms, suppliers, communities, environment), undirected relationship
    graphs, feasible coalitions (connected subsets of agents), characteristic functions
    mapping coalitions to scalar values, economic and social utility functions, and
    multiple-criteria aggregation operators.
  unknown: Whether a given economic model qualifies as a shared-value model, and how
    to compute or bound coalition value under simultaneous economic and social criteria.
  constraints: Coalitions must contain at least two connected agents (no singletons).
    Coalition value must include at least one economic utility and at least one social
    utility (sustainability axiom). Conclusions must be internally derivable by logical
    deduction and externally testable (consistency axiom). Agents must be connected
    in the relationship graph to form feasible coalitions.
  objective: Classify economic models as shared-value or non-shared-value through
    axiom-based logical deduction, and estimate the impact of shared-value policies
    in economic terms.
  regime: Finite-agent coalition-formation regime with multiple simultaneous criteria;
    no asymptotic or large-sample assumptions required.
  invariants: Every valid shared-value coalition must be connected, must include at
    least two agents, and must encode both economic and social utility in its characteristic
    function. Rational utility maximization within the coalition structure is preserved
    across all feasible coalition structures.
failed_attempts:
- approach: Porter and Kramer's original broad formulation allowing policies and operating
    practices to refer to almost any action
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The original formulation was too broad in scope, covering almost
    any business action, which made the concept unfalsifiable and unable to distinguish
    genuine shared-value cases from ordinary aligned-benefit cases.
  span: s:015
- approach: Citing examples where organizational and social benefits were merely aligned
    (e.g., reducing packaging costs while reducing environmental impact)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Aligned-benefit examples do not demonstrate how to decide when economic
    and social criteria genuinely conflict and pull in different directions, leaving
    the hard trade-off cases unaddressed.
  span: s:015
- approach: Existing literature lacking quantitative techniques for measuring economic
    and societal benefits
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without quantitative measurement techniques, shared-value claims
    could not be empirically verified or compared, leaving the concept disconnected
    from testable economic analysis.
  span: s:008
- approach: Vague and inconsistently defined conceptualizations overlapping with many
    related concepts
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Shared-value conceptualization was inconsistently defined and operationalized,
    overlapping with numerous related concepts, which made it impossible to identify
    when a model truly constitutes a shared-value model versus a related but distinct
    idea.
  span: s:006
operator_interface:
  requires:
  - A set of agents with pairwise connectivity defining feasible coalitions
  - At least two distinct utility dimensions (one economic, one social) per coalition
    member
  - A rational aggregation rule over multiple criteria for coalition value
  produces:
  - A testable classification of whether a given model satisfies or violates the shared-value
    axioms
  - A coalition characteristic function v(S) = g(u_e, u_s) amenable to empirical estimation
  conflicts_with:
  - Singleton coalitions (size-one) violate the coalition-formation axiom
  - Value functions containing only one utility dimension violate the sustainability
    axiom
  - Disconnected agent pairs in the relationship graph cannot form feasible coalitions
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Replace an informally defined multi-stakeholder concept with a formal
    coalition-formation game in which each coalition''s value function must simultaneously
    encode at least two distinct utility dimensions and decisions are resolved by
    a rational multi-criteria aggregator, yielding an axiomatic test for whether any
    given model satisfies the concept.

    '
  before_state: 'A broad, vaguely defined construct that encompasses many possible
    actions and outcomes but lacks formal agents, a measurable coalition value function,
    and a rule for resolving conflicts between competing objectives.

    '
  obstacle: 'The construct is too broad to be falsifiable or operationalizable—any
    action can be claimed to satisfy it, and no formal mechanism exists to decide
    when competing criteria pull in different directions or to classify specific models
    as satisfying or violating the construct.

    '
  transformation: 'Impose three axioms—(1) coalition formation over a connectivity
    graph, (2) sustainability requiring at least two distinct utility dimensions in
    every coalition value, and (3) consistency requiring internal logical deduction
    and external empirical testability—then represent each coalition''s value as a
    multi-criteria aggregation v(S) = g(u_1, ..., u_k) over rational utility-maximizing
    agents.

    '
  invariant_exploited: 'The coalition characteristic function in cooperative game
    theory provides a well-defined algebraic object (a set function on subsets of
    agents) that can be constrained by axioms and evaluated by rational optimization,
    turning a vague managerial slogan into a testable mathematical structure.

    '
  cost_paid: 'The framework requires specifying the agent graph, choosing utility
    functions for each dimension, and selecting a multi-criteria aggregation rule;
    these choices introduce modeling assumptions that must be justified externally,
    and the axioms exclude certain edge cases (singleton coalitions, single-dimension
    value functions) that may be practically relevant.

    '
  preconditions:
  - A well-defined set of agents with pairwise connectivity relations
  - At least two conceptually distinct utility dimensions that can be separately measured
  - A rational decision-making model (utility maximization) for agents within coalitions
  failure_modes:
  - Singleton coalitions are excluded by the coalition-formation axiom, so phenomena
    involving only individual agents cannot be classified
  - If the value function collapses to a single utility dimension, the sustainability
    axiom is violated and the construct is inapplicable
  - If agents are disconnected in the relationship graph, no feasible coalition exists
    and the framework produces no output
  - If competing criteria are ignored rather than explicitly aggregated, the consistency
    axiom is violated and conclusions are neither internally nor externally valid
sources:
- id: ARXIV-2006.00581
  title: 'Shared value economics: an axiomatic approach'
  url: https://arxiv.org/abs/2006.00581
solves:
- P-shared-value-economics-an-axiomatic-approach
uses:
- coalition_formation_via_graph_connectivity
- multi_criteria_utility_aggregation
- axiomatic_constraint_satisfaction
breaks_obstacle:
- vague_undefined_construct_lacking_formal_structure
- multi_objective_conflict_without_resolution_rule
depends_on: []
combines_with:
- ARXIV-2203.07279
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.2
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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
- **One-Sentence Insight:** Shared value can be made rigorous by treating it as a coalition-formation problem in which every coalition’s value function must simultaneously encode economic and social utility, and in which decisions are resolved through multiple-criteria rational optimization [s:009][s:020][s:027][s:030].
- **The Trick:** Replace the vague managerial slogan “shared value” with three formal axioms—coalition formation, sustainability, and consistency—so that shared-value claims become testable by logical deduction and empirical application [s:020][s:027][s:037][s:038].
- **Counterfactual:** Without these axioms, shared value remains a broad concept whose definition, measurement, and conflict-resolution rules are unclear, making it difficult to connect theory to practice or to classify economic models as shared-value models [s:002][s:006][s:008][s:009].

## 1. What Was the Problem?
Shared value was introduced as policies and operating practices that enhance a company’s competitiveness while simultaneously advancing economic and social conditions in its communities [s:013][s:018]. The idea attracted strong interest, but it also generated controversy because it lacked a precise definition, measurement techniques, and a clear bridge from theory to practice [s:002]. Critics argued that the concept suffered from lack of originality, ignored tensions between social and economic goals, and relied on a naive view of business compliance [s:005]. A later literature review found that shared-value conceptualization was vague, inconsistently defined and operationalized, and overlapped with many related concepts [s:006]. The paper therefore targets four questions: who benefits, how outcomes are measured, how conflicts between social and economic goals are managed, and whether an existing economic model can be classified as a shared-value model [s:007][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not a shortage of examples but a shortage of formal structure. Porter and Kramer’s original formulation allowed policies and operating practices to refer to almost any action, which made the concept too broad in scope [s:015]. Some cited examples were cases where organizational and social benefits were aligned, such as reducing packaging and transportation costs while also reducing environmental impact, rather than cases where social and economic goals genuinely conflicted [s:015]. That alignment case is useful, but it does not show how to decide when economic and social criteria pull in different directions [s:015][s:034]. Existing research also lacked quantitative techniques for measuring economic and societal benefits derived from shared-value policies [s:008]. The missing ingredient was an abstract architecture that could define agents, measure coalition value, and resolve trade-offs under rational decision-making [s:016][s:017].

## 3. What Solution Worked
The solution was to build shared-value economics from three complementary theories: multiagent systems, utility theory, and multiple-criteria decision making [s:009]. Multiagent systems answer who should benefit by defining agents, relationships, and feasible coalitions [s:009][s:017][s:022][s:023]. Utility theory answers how outcomes are measured by representing agent preferences through economic and social utility functions [s:009][s:019][s:030][s:041]. Multiple-criteria decision making answers how conflicts are managed by giving rational agents a method to combine multiple objectives when choosing coalition actions [s:009][s:038][s:039][s:040]. The resulting framework does not merely describe shared value; it allows researchers to classify economic models as shared-value or non-shared-value models through logical deductions [s:009][s:010]. The framework also supports estimating the impact of shared-value policies in economic terms [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Start from the shared-value definition: policies and operating practices must enhance competitiveness while simultaneously advancing economic and social conditions [s:013][s:018].  
2. Identify the relevant agents, including an organization and at least one social group such as employees, customers, suppliers, or the natural environment [s:017].  
3. Represent agent relationships with an undirected graph, where only connected agents can form a feasible coalition [s:023][s:024].  
4. Evaluate each coalition through a characteristic function, and evaluate a coalition structure as the sum of coalition values [s:022].  
5. Require coalition value to be sustainable, meaning it combines at least one economic utility function and at least one social utility function [s:027][s:030][s:031].  
6. Require consistency, meaning conclusions are internally derived by logical deduction and externally testable through empirical applications [s:037][s:038].  
7. Use multiple-criteria decision making because shared-value decisions involve multiple agents and multiple objectives, including economic and social criteria [s:038][s:039].  
8. Treat agents as rational utility maximizers, so coalition decisions seek solutions that maximize individual utility within the coalition structure [s:040][s:041].

## 5. Concrete Walkthrough / Core Equation
A tiny coalition contains one company and one supplier, because shared value requires a coalition rather than a singleton [s:020][s:023]. Let the company’s economic utility be profit, and let the supplier’s social utility be reduced environmental impact, because sustainable coalition value must include at least one economic and one social utility [s:030][s:033]. The core relation is \(v(S)=g(u_e,u_s)\), where \(u_e\) is economic utility and \(u_s\) is social utility [s:030]. For the toy check, use a weighted-sum aggregator \(g(u_e,u_s)=0.6u_e+0.4u_s\), which is a concrete rational way to combine multiple criteria [s:039][s:040][s:041]. The coalition value is sustainable only when both utility components are present, matching the paper’s requirement that shared value includes economic and social dimensions [s:028][s:031]. The following executable check verifies the core equation deterministically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def g(u_e, u_s):
    return 0.6 * u_e + 0.4 * u_s

u_e = np.array([10.0, 20.0, 30.0])
u_s = np.array([5.0, 10.0, 15.0])

v_S = g(u_e, u_s)
expected = 0.6 * u_e + 0.4 * u_s

assert np.allclose(v_S, expected)
assert np.all(v_S > 0)
assert np.allclose(v_S, np.array([8.0, 16.0, 24.0]))
```

## 6. Verification & Where It Breaks
Verification follows the paper’s consistency axiom: internal consistency requires conclusions to be drawn by logical deduction, while external consistency requires conclusions to be testable through empirical applications [s:037][s:038]. The framework verifies a shared-value claim by checking whether the model contains a coalition, whether coalition value includes economic and social utility, and whether decisions use a rational multiple-criteria method [s:020][s:027][s:030][s:039]. It breaks if the claimed coalition is only a singleton, because the paper excludes coalitions of size one to respect the shared-value definition [s:023]. It also breaks if the value function contains only economic utility, because sustainability requires both economic and social utility components [s:030][s:031]. It breaks if agents are disconnected in the relationship graph, because feasible coalitions require connected agents [s:023][s:024]. Finally, it breaks if social and economic conflicts are ignored, because the framework explicitly needs a method for compromise solutions when criteria are in tension [s:034][s:038].
