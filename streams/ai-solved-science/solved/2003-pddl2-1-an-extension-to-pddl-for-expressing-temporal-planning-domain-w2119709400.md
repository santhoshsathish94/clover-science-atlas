---
schema_version: '2.1'
id: W2119709400
kind: solved_problem
title: 'PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains'
year: 2003
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6b4609bdbac164f3771f708f0e78ac8ff2e3d36fe4a1d12d6c35d8beb9019644
one_sentence_insight: PDDL2.1 extends PDDL with numeric fluents, plan metrics, and durative actions so
  planners can model real-world temporal and resource-intensive domains in one standardised language.
the_trick: Durative actions are decomposed into temporally annotated start, over-all, and end conditions
  and effects, with optional continuous numeric rates of change, while a conservative step-function semantics
  for discretised durative actions guarantees plan validity by enforcing non-zero separation between conflicting
  action endpoints. Numeric fluents are standardised with clean assign/increase/decrease operations, and
  an optional plan metric field lets planners optimise quality measures like total-time or fuel-used.
counterfactual: Without PDDL2.1's standardised temporal and numeric extensions, application-driven planners
  would continue using proprietary modelling conventions and undocumented "black arts," making it impossible
  to reproduce results or make empirical comparisons across approaches, thereby blocking scientific progress
  in temporal planning.
enabling_conditions:
- A well-defined Lisp-like syntax with formal semantics that existing planners can implement
- Conservative step-function semantics for discretised durative actions ensuring plan validity without
  continuous-time reasoning
- Mutual exclusion rules requiring non-zero separation between conflicting action endpoints to prevent
  logical contradictions
- Philosophical choice that numeric values are attribute values, not independent objects, keeping semantics
  clean and tractable
- IPC-3 competition providing a concrete application-driven motivation and shared benchmark domains
problem_structure:
  objects: Planning domains with objects, predicates, numeric-valued functions (fluents), durative actions
    with temporal annotations, and duration expressions referencing numeric fluents.
  unknown: A valid plan (sequence of temporally annotated actions) that achieves a goal state while optimising
    a specified numeric metric such as total-time or resource consumption.
  constraints: Preconditions must hold over half-open intervals before action start; numeric resources
    must be available at action start under step-function semantics; conflicting action endpoints must
    be separated by non-zero time; numeric expressions are excluded from predicate arguments; duration
    inequalities must satisfy the no-moving-targets constraint.
  objective: Minimise or maximise a numeric plan metric (e.g., total-time, fuel-used) subject to temporal,
    numeric, and logical constraints across all actions in the plan.
  regime: Realistic application domains involving time, continuous resources, and concurrency — rover
    exploration, logistics, manufacturing, spacecraft control — where instantaneous-action models are
    insufficient.
  invariants: Logical state consistency at every instant (no predicate both asserted and negated simultaneously);
    numeric resource availability at action start under conservative semantics; plan validity preserved
    under mutual exclusion rules.
failed_attempts:
- approach: McDermott (2000) numeric fluent extension using a `change` construct
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The `change` construct was ambiguous when used alongside `increase` and `decrease` operations,
    and function declarations unnecessarily required return types, making the syntax unclear and hard
    to adopt consistently.
  span: s:005
- approach: Application-driven planners with proprietary modelling conventions and undocumented techniques
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each planner developed its own modelling conventions and undocumented "black arts," so
    results could not be reproduced and empirical comparisons between approaches were impossible, blocking
    scientific progress in temporal planning.
  span: s:002
- approach: Original STRIPS-based PDDL with only instantaneous actions and predicate pre/post-conditions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: PDDL offered only a simple standardisation of pre- and post-conditions for instantaneous
    actions with no native support for numeric fluents, durations, or plan quality metrics, making it
    impossible to model realistic temporal and resource-intensive domains.
  span: s:004
operator_interface:
  requires:
  - A planning domain expressible as discrete actions with pre/post-conditions over a predicate calculus
  - A need to model durations, numeric resource quantities, or plan-quality metrics within a single standardised
    language
  - Existing planners capable of parsing or extending a Lisp-like action specification syntax
  produces:
  - A temporally annotated action schema with start/over-all/end conditions and effects
  - Numeric fluent declarations with assign/increase/decrease semantics
  - An optional plan metric for optimisation (minimise/maximise numeric expressions)
  - A conservative step-function or continuous-rate semantics guaranteeing plan validity under mutual-exclusion
    constraints
  conflicts_with:
  - Domains requiring numeric expressions as predicate arguments (deliberately excluded)
  - Domains needing zero-separation concurrency between conflicting action endpoints (mutual-exclusion
    rule forbids it)
  - Domains where concurrent actions freely modify variables referenced in duration inequalities (no-moving-targets
    constraint violated)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Extend a minimal action-specification language with three orthogonal axes — temporal
    annotation of conditions/effects, numeric fluent arithmetic, and a plan-quality metric — reducing
    heterogeneous domain-specific planning formalisms to a single standardised interface with formal semantics.

    '
  before_state: 'A planning language supporting only instantaneous actions with Boolean pre/post-conditions;
    each application domain uses its own proprietary modelling conventions for time, resources, and quality,
    making cross-domain comparison impossible.

    '
  obstacle: 'No single language can express durations, continuous resource consumption, or plan-quality
    optimisation, so each domain invents incompatible ad-hoc formalisms that block reproducibility and
    empirical comparison.

    '
  transformation: 'Decompose each durative action into temporally annotated start/over-all/end slots for
    conditions and effects; introduce a numeric fluent layer with assign/increase/decrease operations;
    add an optional metric field for plan-quality optimisation; define conservative step-function semantics
    (discretised) or rate-of-change semantics (continuous) with mutual-exclusion rules enforcing non-zero
    separation of conflicting endpoints.

    '
  invariant_exploited: 'The half-open interval semantics for discretised durative actions: by requiring
    preconditions to hold over a half-open interval before action start and enforcing non-zero separation
    between conflicting endpoints, logical consistency (no predicate both true and false at the same instant)
    is preserved without requiring full continuous-time reasoning.

    '
  cost_paid: 'Conservative step-function semantics over-approximate resource availability (resources consumed
    at start even if concurrently replenished); mutual-exclusion rules limit achievable concurrency; duration
    inequalities introduce a no-moving-targets constraint that can invalidate plans when concurrent actions
    modify referenced variables; numeric expressions are excluded from predicate arguments, restricting
    certain modelling patterns.

    '
  preconditions:
  - The domain's actions can be decomposed into discrete start/over-all/end temporal annotations
  - Numeric resource changes can be approximated by step functions at endpoints or by linear rates over
    intervals
  - A predicate-calculus foundation exists for the Boolean state representation
  failure_modes:
  - Concurrent actions that must share resources at the same instant are blocked by the mutual-exclusion
    non-zero-separation rule
  - Duration inequalities referencing variables modified by concurrent actions violate the no-moving-targets
    constraint, invalidating the plan
  - Domains requiring numeric values as arguments to predicates cannot be expressed (deliberate syntactic
    exclusion)
  - Continuous durative actions require planner support beyond simple forward/backward search, limiting
    applicability to existing planners
sources:
- id: W2119709400
  title: 'PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains'
  url: https://doi.org/10.1613/jair.1129
solves:
- P-pddl2-1-an-extension-to-pddl-for-expressing-temporal-pla
uses:
- temporal_decomposition_of_durative_actions
- conservative_step_function_semantics
- standardised_numeric_fluent_syntax
breaks_obstacle:
- proprietary_modelling_conventions_blocking_reproducibility
- absence_of_temporal_and_numeric_expressiveness_in_action_language
- inability_to_compare_plan_quality_across_approaches
depends_on: []
combines_with:
- ARXIV-2008.04165
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 58.41
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** PDDL2.1 extends the STRIPS-inspired PDDL planning language with numeric expressions, plan metrics, and durative actions with temporally annotated conditions and effects so that planners can model real-world temporal and resource-intensive domains like rover exploration, logistics, and manufacturing in a single standardised language [s:001][s:002].
- **The Trick:** The key trick is decomposing durative actions into temporally annotated start/end conditions and effects using `(at start ...)`, `(over all ...)`, and `(at end ...)` annotations, with a conservative step-function semantics for discretised durative actions that guarantees plan validity by enforcing non-zero separation between conflicting action endpoints [s:012][s:014][s:019].
- **Counterfactual:** Without PDDL2.1's standardised temporal and numeric extensions, application-driven planners would continue using their own modelling conventions and "black arts," making it difficult to reproduce results or make empirical comparisons between approaches, thereby blocking scientific progress in temporal planning [s:002].

## 1. What Was the Problem?
The planning community had moved increasingly toward realistic application domains involving time and many types of resources — observation scheduling, planetary rover exploration, spacecraft control, logistics planning, plant control, and manufacturing [s:001]. The existing PDDL language, inspired by STRIPS formulations, provided only a simple standardisation of pre- and post-conditions for actions, with no native support for numeric fluents, durations, or plan quality metrics [s:004][s:006]. Application-driven planners had developed their own modelling conventions and "black arts," making it difficult to reproduce results or make empirical comparisons between approaches, both of which are essential for scientific progress [s:002]. The third International Planning Competition (IPC-3, 2002) needed an expressive language capable of modelling temporal and resource-intensive planning domains, while remaining within the capabilities of existing planners [s:002]. The core challenge was defining extensions to PDDL that could express numeric quantities, temporal durations, and plan quality metrics in a standardised syntax with formal semantics [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to PDDL2.1, PDDL offered only a Lisp-like syntax for expressing actions with pre- and post-conditions over predicates — no numeric fluents, no durations, no metrics [s:004][s:006]. An earlier attempt at numeric fluents (McDermott, 2000) used a `change` construct that was ambiguous when used alongside `increase` and `decrease` operations, and declared function return types unnecessarily [s:005][s:008]. Application-driven planners each had their own modelling conventions and undocumented "black arts," so results could not be reproduced and empirical comparisons between approaches were impossible [s:002]. There was no standard way to express that an action takes time, that numeric resources change continuously, or that plan quality should be optimised — all essential for realistic domains like rover navigation, spacecraft control, and logistics [s:001]. The bottleneck was the absence of a single, well-defined language with formal semantics that could capture temporal and numeric reasoning while remaining implementable by existing planners [s:002][s:003].

## 3. What Solution Worked
PDDL2.1 introduced three major extensions to PDDL [s:003]. First, a definitive numeric expression syntax with `assign`, `increase`, and `decrease` operations on numeric-valued functions, replacing the ambiguous `change` construct and simplifying function declarations to require only names and argument types [s:007][s:008]. Second, an optional plan metric field in problem descriptions that specifies how plan quality is evaluated — supporting minimisation or maximisation of numeric expressions including `total-time` [s:009]. Third, durative actions with temporally annotated conditions and effects using `(at start ...)`, `(over all ...)`, and `(at end ...)` annotations, supporting both discretised durative actions (where numeric changes are modelled as step functions at endpoints) and continuous durative actions (where numeric variables change at specified rates over the action interval) [s:012][s:015][s:019]. The language also supports duration expressions that can reference numeric fluents and duration inequalities for variable-duration actions [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Numeric fluents standardised:** PDDL2.1 defined a clean syntax for numeric functions with `assign`, `increase`, and `decrease`, disallowing numeric expressions as predicate arguments — a philosophical choice that numbers are attribute values, not independent objects [s:008].
2. **Plan metrics added:** An optional metric field lets planners optimise plan quality (e.g., minimise total-time or fuel-used), enabling comparison of plan quality across different approaches [s:009].
3. **Durative actions introduced:** Actions gain `:duration` and temporally annotated conditions/effects at `(at start)`, `(over all)`, and `(at end)`, capturing the temporal structure of real actions like loading a truck or navigating a rover [s:012][s:016].
4. **Discretised semantics defined:** Logical state changes are instantaneous at start/end points; numeric changes use conservative step functions where resource consumption must be available at action start, ensuring plan validity [s:014][s:017].
5. **Continuous effects added:** For domains needing continuous numeric change (e.g., fuel decreasing during flight), `#t` refers to elapsed time within a durative action, and effects specify rates of change [s:019][s:020].
6. **Mutual exclusion rules specified:** Conflicting action endpoints must be separated by non-zero time, preventing logical contradictions at the same instant [s:014][s:015].
7. **Duration inequalities supported:** Actions can have variable durations constrained by inequalities referencing numeric fluents, adding expressive power for domains like heating water [s:021][s:022].

## 5. Concrete Walkthrough / Core Equation
Consider the rover navigation example from Figure 8 [s:016]. A rover at waypoint Y needs to travel to waypoint Z. The travel time is given by `(travel-time ?y ?z)`, and the energy consumed equals travel time times the rover's use rate. The durative action's start effect decreases energy by `(* (travel-time ?y ?z) (use-rate ?x))`, and the start precondition requires `(>= (energy ?x) (* (travel-time ?y ?z) (use-rate ?x)))` [s:016]. [d:toy_check]

Let's verify the energy consumption formula: if a rover has energy 100, travel-time from Y to Z is 30, and use-rate is 2.0, then energy consumed = 30 × 2.0 = 60, and remaining energy = 100 − 60 = 40. The precondition check requires 100 ≥ 60, which holds [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Rover parameters from PDDL2.1 durative-action navigate (Figure 8) [s:016]
energy_initial = 100.0
travel_time_yz = 30.0   # (travel-time ?y ?z)
use_rate = 2.0           # (use-rate ?x)

# Energy consumed = travel_time * use_rate
energy_consumed = travel_time_yz * use_rate

# Precondition: energy >= energy_consumed
assert energy_initial >= energy_consumed, "Precondition violated"

# Remaining energy after navigate action
energy_remaining = energy_initial - energy_consumed

# Verify exact formula: remaining = initial - (travel_time * use_rate)
assert energy_remaining == 40.0, f"Expected 40.0, got {energy_remaining}"
assert energy_consumed == 60.0, f"Expected 60.0, got {energy_consumed}"
```

## 6. Verification & Where It Breaks
PDDL2.1's discretised durative action semantics enforce that no logical condition can be both asserted and negated at the same instant, and that preconditions must hold over a half-open interval before an action starts [s:014]. The conservative step-function model for discretised actions means that resource consumption must be available at the start of an action, even if the resource is being replenished concurrently — this can be overly conservative, as in the rover example where energy from a concurrent recharge action cannot be used until recharging completes [s:017]. Continuous durative actions resolve this by allowing planners to access numeric values at arbitrary points on the timeline, but they require more sophisticated planner support [s:019][s:020]. Duration inequalities add expressive power but introduce the "no-moving-targets" constraint: if a concurrent action modifies a numeric variable referenced in a duration constraint, the plan may become invalid if the constraint is violated at the end point [s:021][s:022]. The mutual exclusion rules require non-zero separation between conflicting action endpoints, which limits the degree of concurrency that can be exploited [s:015]. Finally, numeric expressions are deliberately excluded from predicate arguments, which restricts certain modelling patterns but keeps the language's semantics clean and tractable [s:008].
