---
schema_version: '2.1'
id: W2119709400
kind: solved_problem
title: 'PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains'
year: 2003
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6b4609bdbac164f3771f708f0e78ac8ff2e3d36fe4a1d12d6c35d8beb9019644
one_sentence_insight: PDDL2.1 extends classical planning with numeric fluents, plan
  metrics, and durative actions so planners can model real-world temporal and resource-intensive
  domains in one standard language.
the_trick: Three orthogonal extensions—numeric expressions with assign/increase/decrease
  operators, an optional plan metric field for quality evaluation, and durative actions
  with temporally annotated conditions and effects at (at start), (over all), and
  (at end)—are layered onto the existing STRIPS-inspired PDDL core without breaking
  backward compatibility. Numeric expressions are barred from predicate arguments,
  keeping the ontology object-oriented and avoiding infinite-domain issues.
counterfactual: Without PDDL2.1, each application community built its own planner
  with proprietary modelling conventions, making it impossible to reproduce results
  or compare approaches empirically, which blocked scientific progress in temporal
  planning.
enabling_conditions:
- Existing PDDL core with Lisp-like parenthesised syntax and domain/problem separation
  providing a stable foundation to extend
- Philosophical decision to bar numeric expressions from predicate arguments, keeping
  the language object-oriented
- Temporal annotation scheme (at start / over all / at end) giving precise semantics
  for when conditions and effects fire
- Duration expressions supporting both fixed values and inequalities, enabling flexible
  temporal modelling
problem_structure:
  objects: Actions with pre- and post-conditions, numeric fluents (typed functions
    over domain objects), logical predicates, durative actions with temporal annotations,
    and plan metrics as numeric expressions over fluents.
  unknown: A valid sequence of durative actions (a plan) that achieves a goal state
    while optimising a numeric quality metric such as total time or fuel consumption.
  constraints: No logical condition may be both asserted and negated at the same instant;
    conditions required to hold over an interval cannot be asserted at the same instant;
    numeric fluents cannot appear as predicate arguments; duration constraints must
    not be violated by concurrent actions (no-moving-targets rule).
  objective: Find a temporally valid plan that achieves all goal conditions and minimises
    or maximises a declared plan metric (e.g., total-time, fuel usage).
  regime: Real-world application domains involving time, continuous numeric resources,
    and concurrent actions—spacecraft control, logistics, manufacturing, observation
    scheduling—beyond the reach of classical STRIPS-style planning.
  invariants: The algebraic consistency between duration formulas and continuous effects
    (e.g., initial temperature plus rate times duration equals target); the mutual-exclusion
    invariant that no condition is simultaneously asserted and negated at any time
    point.
failed_attempts:
- approach: Classical PDDL with STRIPS-style pre- and post-conditions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Classical PDDL separated domain from problem descriptions and used
    only boolean pre- and post-conditions, offering no mechanism for numeric fluents,
    temporal durations, or plan quality metrics needed for realistic application domains.
  span: s:004
- approach: McDermott (2000) numeric fluent proposal using 'change' keyword
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The earlier numeric fluent proposal used 'change' as a keyword, which
    was ambiguous when used alongside 'increase' and 'decrease' operations, creating
    semantic confusion in effect specification.
  span: s:005
- approach: Ad-hoc application-driven planner modelling conventions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each application community built its own planner with proprietary
    modelling conventions, making it impossible to reproduce results or compare approaches
    empirically, which blocked scientific progress in temporal planning.
  span: s:002
operator_interface:
  requires:
  - A base declarative specification language with typed predicates and parameterised
    actions (STRIPS-like)
  - A discrete or dense timeline over which action durations and state changes are
    defined
  - A set of numeric fluents with declared types and initial values
  produces:
  - A unified specification language supporting numeric fluents, plan-quality metrics,
    and durative actions with temporally annotated conditions and effects
  - Backward compatibility with the base language (existing specifications remain
    valid)
  - A plan-evaluation function mapping candidate plans to scalar quality scores
  conflicts_with:
  - Concurrent actions whose numeric updates coincide at the same time point as a
    duration constraint (no-moving-targets violation)
  - Domains requiring numeric expressions as predicate arguments (explicitly barred)
  - Continuous durative actions when the planner lacks support for arbitrary-point
    timeline evaluation
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Layer three orthogonal expressive extensions (numeric fluents, plan-quality
    metrics, temporally annotated durative actions) onto an existing declarative specification
    language, reducing heterogeneous ad-hoc modelling conventions to a single standardised
    interface without breaking backward compatibility.

    '
  before_state: 'Multiple independent specification languages and modelling conventions,
    each tailored to a specific application domain, with no shared vocabulary for
    expressing numeric change, temporal duration, or plan quality; results are irreproducible
    across communities.

    '
  obstacle: 'The base declarative language lacks primitives for numeric quantities,
    temporal durations, and quality metrics, forcing each application community to
    invent proprietary modelling conventions that prevent empirical comparison and
    reproducibility.

    '
  transformation: 'Extend the base language with (1) numeric function declarations
    and assign/increase/decrease effect operators, (2) an optional plan-metric field
    for quality evaluation, and (3) durative actions whose conditions and effects
    are annotated at (at start), (over all), or (at end) time points, with durations
    expressible as fixed values or inequalities—all layered orthogonally so each extension
    is independently optional.

    '
  invariant_exploited: 'Orthogonality of the three extension axes (numeric, metric,
    temporal) ensures each can be added or omitted without interaction, preserving
    backward compatibility; the algebraic identity that duration × rate equals total
    change guarantees consistency between duration formulas and continuous effects.

    '
  cost_paid: 'Numeric expressions are barred from predicate arguments, limiting expressiveness
    to keep the ontology object-oriented; discretised durative actions use conservative
    step-function semantics that can miss valid plans where concurrent actions interact
    mid-interval; continuous durative actions require more sophisticated planner support.

    '
  preconditions:
  - A well-defined base declarative language with typed predicates and parameterised
    actions exists
  - The domain can be decomposed into actions with well-defined start, end, and (optionally)
    continuous intermediate effects
  - Numeric fluents have declared types and initial values
  failure_modes:
  - Concurrent actions update a numeric variable that a duration constraint depends
    on at the same time point, violating the no-moving-targets validity rule
  - Discretised semantics miss valid plans where resource availability depends on
    mid-interval production by concurrent actions
  - Expressiveness ceiling when numeric expressions are needed as predicate arguments
    (explicitly prohibited)
sources:
- id: W2119709400
  title: 'PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains'
  url: https://doi.org/10.1613/jair.1129
solves:
- P-pddl2-1-an-extension-to-pddl-for-expressing-temporal-pla
uses:
- temporal_annotation_decomposition
- numeric_fluent_layering
- plan_metric_optimization
breaks_obstacle:
- ad_hoc_modelling_fragmentation
- missing_temporal_numeric_expressiveness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ef665ed52e24
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.65
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** PDDL2.1 extends the classical PDDL planning language with numeric fluents, plan metrics, and durative actions so that planners can model real-world temporal and resource-intensive domains like spacecraft control, logistics, and manufacturing in a single standardised language [s:001][s:002].
- **The Trick:** The language layers three orthogonal extensions—numeric expressions with `assign`/`increase`/`decrease`, optional plan metrics for plan quality evaluation, and durative actions with temporally annotated conditions and effects at `(at start)`, `(over all)`, and `(at end)`—onto the existing STRIPS-inspired PDDL core without breaking backward compatibility [s:003][s:008][s:012].
- **Counterfactual:** Without PDDL2.1, application-driven planners each carried their own modelling conventions and "black arts," making it impossible to reproduce results or make empirical comparisons across approaches, which blocked scientific progress in temporal planning [s:002].

## 1. What Was the Problem?

The planning community had moved toward realistic application domains involving time and many types of resources—observation scheduling, planetary rover exploration, spacecraft control, logistics planning, plant control, and manufacturing [s:001]. Classical PDDL, built on STRIPS-style pre- and post-conditions, could not express temporal durations, numeric fluents, or plan quality metrics needed for these domains [s:002][s:004]. The third International Planning Competition (IPC-3, 2002) aimed to close the gap between planning research and real application, but there was no standard language capable of modelling temporal and resource-intensive planning domains [s:002]. Application-driven planners used their own ad-hoc modelling conventions, making it difficult to reproduce results or compare approaches empirically [s:002]. The problem was to define an expressive language extension on top of PDDL that could capture numeric change, temporal duration, and plan quality evaluation in a single, shareable, standardised format [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

PDDL's core was inspired by STRIPS formulations and used Lisp-like parenthesised expressions with pre- and post-conditions to describe action applicability and effects [s:004]. It separated domain descriptions from problem descriptions, which was powerful for parameterisation but offered no mechanism for numeric fluents, durations, or quality metrics [s:004][s:006]. An earlier numeric fluent proposal by McDermott (2000) existed but used `change` as a keyword, which was ambiguous when used alongside `increase` and `decrease` operations [s:005][s:008]. There was no standard way to express that an action takes time, that numeric quantities change continuously during an action, or that one plan is better than another based on cost or duration [s:002][s:009]. Each application community built its own planner with proprietary modelling conventions, so results could not be reproduced or compared, blocking empirical scientific progress [s:002]. The bottleneck was the absence of a shared, expressive, and formally grounded language for temporal and numeric planning [s:002][s:003].

## 3. What Solution Worked

PDDL2.1 introduced three major extensions to PDDL [s:003]. First, it defined a definitive syntax for numeric expressions using `assign`, `increase`, and `decrease` as effect operators, and restricted numeric expressions from appearing as predicate arguments—a philosophical and pragmatic decision keeping the language object-oriented [s:008]. Second, it added an optional plan metric field in problem descriptions, allowing planners to evaluate plan quality by metrics such as `total-time` or custom numeric expressions [s:009]. Third, it introduced durative actions with temporally annotated conditions and effects at `(at start)`, `(over all)`, and `(at end)`, supporting both discretised and continuous numeric change within actions [s:012][s:019]. The language also supported duration expressions as fixed values or inequalities, enabling flexible temporal modelling [s:021]. All extensions were designed to be backward-compatible with existing PDDL domains [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Numeric fluents with clean semantics:** The language declared numeric functions with typed arguments (like predicates) and used `assign` instead of the ambiguous `change` keyword, eliminating confusion with `increase` and `decrease` [s:008]. Numeric expressions were barred from appearing as predicate arguments, keeping the ontology object-oriented and avoiding infinite domain issues [s:008].
2. **Plan metrics for quality evaluation:** An optional `:metric` field in problem specifications let planners optimise for objectives like minimising total time or fuel usage, enabling comparison of plan quality across different solutions [s:009][s:010]. Metrics could involve complex expressions mixing numeric fluents, and the same problem could yield different optimal plans under different metrics [s:009].
3. **Durative actions with temporal annotations:** Each condition and effect in a durative action was annotated with `(at start)`, `(over all)`, or `(at end)`, specifying exactly when in the action's duration a condition must hold or an effect takes effect [s:012]. Logical state changes were instantaneous (at start or end points), while numeric changes could be continuous over the interval [s:014][s:019].
4. **Discretised vs. continuous durative actions:** Discretised durative actions used step functions to model numeric change at endpoints, while continuous durative actions allowed rates of change over time using `#t` to reference elapsed time within the action [s:015][s:019]. Continuous actions were necessary when concurrent actions interacted with continuously changing quantities, such as mid-flight refuelling during a flight [s:020].
5. **Duration flexibility:** Durations could be fixed expressions or inequalities (e.g., `(< ?duration 5)`), giving planners freedom to choose action durations within constraints [s:021]. Duration inequalities required an additional requirements flag due to their extended expressiveness [s:021].
6. **Mutual exclusion and validity constraints:** The semantics enforced that no logical condition could be both asserted and negated at the same instant, and that conditions required to hold could not be asserted at the same instant, ensuring plan validity [s:014].

## 5. Concrete Walkthrough / Core Equation

Consider the `heat-water` durative action from the paper: a pan of water at temperature `T` is heated at a constant `heat-rate` until it reaches 100°C [s:015][s:021]. The duration is defined as `(/ (- 100 T) heat-rate)`, and the effect at end is `(increase (temperature ?p) (* ?duration (heat-rate)))`. We verify the algebraic identity that the final temperature equals 100°C: starting temperature plus rate times duration equals the target [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy instantiation: pan starts at 20°C, heat-rate is 5°C/s
T_initial = 20.0
heat_rate = 5.0  # degrees per second
target = 100.0

# Duration formula from PDDL2.1 heat-water action [s:021]
duration = (target - T_initial) / heat_rate

# Effect at end: increase = duration * heat_rate
increase = duration * heat_rate

# Final temperature = initial + increase
T_final = T_initial + increase

# Verify: final temperature equals target (100°C)
assert np.isclose(T_final, target), f"Expected {target}, got {T_final}"
# Verify: duration is exactly 16 seconds
assert np.isclose(duration, 16.0), f"Expected 16.0, got {duration}"
# Verify: increase equals 80 degrees
assert np.isclose(increase, 80.0), f"Expected 80.0, got {increase}"
```

The identity `T_initial + (target - T_initial) / heat_rate * heat_rate = target` holds exactly, confirming that the durative action's duration formula and continuous effect are algebraically consistent [d:toy_check].

## 6. Verification & Where It Breaks

PDDL2.1's semantics enforce strict validity constraints: no logical condition can be both asserted and negated at the same instant, and no condition required to hold can be asserted at the same instant [s:014]. The "no-moving-targets" rule means that if a concurrent action updates a numeric variable that a duration constraint depends on, the plan can become invalid if the updates coincide at the same time point [s:022]. For example, if a blowtorch is applied during a `heat-water` action and the combined heating exceeds boiling, the duration constraint is violated [s:022]. Discretised durative actions use conservative step-function models where energy consumed by one action must be available at its start, even if a concurrent action is producing energy that hasn't yet been accounted for—this is conservative but can miss valid plans [s:017]. Continuous durative actions resolve this by allowing planners to access continuously changing values at arbitrary points on the timeline, but they require more sophisticated planner support [s:019][s:020]. The language's design choices—barring numeric expressions from predicate arguments and requiring temporal annotations on all durative action conditions and effects—constrain expressiveness but ensure well-defined semantics [s:008][s:012].
