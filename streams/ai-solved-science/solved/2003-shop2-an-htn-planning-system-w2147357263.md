---
schema_version: '2.1'
id: W2147357263
kind: solved_problem
title: 'SHOP2: An HTN Planning System'
year: 2003
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: be2f61e5615bb4ba481bd5defda45d4a1b6bd6b465aa7030e7e2c884bf491991
one_sentence_insight: SHOP2 replaced blind forward search with domain-specific HTN
  methods that prune the search space to only reachable, meaningful nodes.
the_trick: A recursive decomposition algorithm breaks compound tasks into subtasks
  via domain-specific methods, while primitive tasks are solved by applying operators
  whose preconditions match the current state. A `:sort-by` construct lets domain
  authors rank alternative variable bindings by a heuristic criterion, so the most
  promising branch is explored first.
counterfactual: Without HTN methods the planner must explore the entire classical
  search space, including vast regions of irrelevant or unreachable states. Systems
  like TLPlan and TALPlanner that only avoid "bad" states still explore enormous portions
  of the space, unlike SHOP2 which actively guides exploration through domain knowledge.
enabling_conditions:
- Domain-specific HTN methods must be manually crafted for each domain to accurately
  represent the problem structure.
- A translator program exists to automatically convert PDDL operators into SHOP2 domain
  descriptions, eliminating manual translation errors.
- The `:sort-by` heuristic construct is available to rank method choices and variable
  bindings toward promising solutions.
- The planning procedure is proved sound and complete, guaranteeing a correct plan
  is found if one exists within the provided methods.
problem_structure:
  objects: Tasks (primitive and compound), operators with preconditions and add/delete
    effects, domain methods that decompose compound tasks into subtasks, and a current
    state of fluent literals.
  unknown: A sequence of operator instances (a plan) that transforms the initial state
    into a state satisfying the goal, respecting partial ordering constraints among
    subtasks.
  constraints: Operator preconditions must hold in the current state; subtask ordering
    constraints must be respected; temporal domains require start-time and duration
    bookkeeping via MTP; numeric fluents must satisfy assignment equations like fuel
    = fuel - (dist * burn).
  objective: Find a correct, sound plan (sequence of actions) that achieves the goal
    from the initial state, ideally with minimal search by exploiting domain-specific
    decomposition methods.
  regime: Classical and temporal deterministic planning with mixed symbolic and numeric
    state, operating in domains where hand-crafted HTN methods can encode standard
    operating procedures.
  invariants: The set of remaining tasks T shrinks monotonically as tasks are decomposed
    or solved; each applied operator deterministically updates the state by deleting
    del(a) and adding add(a); soundness and completeness of the planning procedure
    are preserved across all steps.
failed_attempts:
- approach: SHOP (SHOP2's predecessor) with hand-written domain descriptions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Hand-written domain descriptions often contained mistakes, leading
    to incorrect solutions and disqualification from competitions, because there was
    no reliable mechanism to translate standard PDDL operators into a format usable
    by the HTN planner without manual error.
  span: s:010
- approach: Classical forward-search planners exploring the full state space
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Classical planners explored large parts of the search space that
    were irrelevant or "bad," whereas SHOP2 restricts its search space to only those
    nodes reachable using its HTN methods, avoiding the combinatorial explosion of
    unguided exploration.
  span: s:018
- approach: TLPlan and TALPlanner using temporal logic to avoid bad states
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These planners used temporal logic to avoid bad states but could
    still explore vast portions of the search space, unlike SHOP2 which uses HTN methods
    to actively guide exploration toward meaningful nodes.
  span: s:018
operator_interface:
  requires:
  - A task set T with a designated subset of compound tasks admitting at least one
    decomposition method each
  - A state representation supporting precondition matching and add/delete effect
    application
  - A well-defined primitive-task predicate distinguishing atomic from compound tasks
  produces:
  - A partially ordered plan P of primitive actions whose cumulative effects satisfy
    all task preconditions
  - A soundness-and-completeness guarantee conditional on method correctness
  conflicts_with:
  - Domains where compound tasks lack any valid decomposition method (planner stalls)
  - Domains requiring global optimization over exponentially many method-selection
    paths without effective heuristic sorting
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A compound task is recursively decomposed into subtasks via domain-specific
    methods, reducing an exponential flat search space to a pruned hierarchy where
    only method-reachable nodes are explored.

    '
  before_state: 'A flat set of tasks T over a state space S, where solving any compound
    task requires searching over all possible action sequences without structural
    guidance, yielding exponential branching.

    '
  obstacle: 'Blind forward search over the full action space explores vast regions
    of irrelevant or unreachable states, making real-world-scale planning intractable
    within practical time bounds.

    '
  transformation: 'Nondeterministically select a task t from T; if t is compound,
    choose a method m decomposing t into subtasks sub(m), replace t with sub(m) in
    T, and propagate ordering constraints; if t is primitive, find a matching action
    a whose preconditions hold in s, apply del(a)/add(a) to s, append a to plan P,
    and remove t from T. Repeat until T is empty.

    '
  invariant_exploited: 'The decomposition hierarchy guarantees that every node in
    the search tree is reachable by at least one valid method sequence, so the search
    space is restricted to the set of method-feasible states rather than the full
    state space.

    '
  cost_paid: 'Domain-specific methods must be manually authored for each domain; incorrect
    or incomplete methods silently produce wrong plans or cause failure. Heuristic
    sorting via :sort-by is required to avoid exponential method-selection branching
    in large domains.

    '
  preconditions:
  - Every compound task in T must have at least one applicable decomposition method
  - The method set must be complete enough that at least one method sequence leads
    to a valid plan when one exists
  - Precondition matching on primitive tasks must be decidable in the given state
    representation
  failure_modes:
  - If the method set is incomplete (no method covers a reachable solution), the planner
    fails to find a valid plan despite one existing
  - If methods are incorrect (preconditions/effects misstated), the planner produces
    unsound plans
  - Without effective heuristic sorting, method-selection branching causes combinatorial
    explosion in domains with many alternative decompositions
sources:
- id: W2147357263
  title: 'SHOP2: An HTN Planning System'
  url: https://doi.org/10.1613/jair.1141
solves:
- P-shop2-an-htn-planning-system
uses:
- htn-method-decomposition
- heuristic-binding-sorting
- automatic-operator-translation
breaks_obstacle:
- premature-convergence-in-multimodal-landscape
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 2e53252242d6
  domain_engineer:
    role: eng-02
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 51.85
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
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
    exec_on: eng-17
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** SHOP2 won a distinguished performance award at the 2002 International Planning Competition by replacing blind forward search with domain-specific Hierarchical Task Network (HTN) methods that prune the search space to only reachable, meaningful nodes [s:001][s:018].
- **The Trick:** The system uses a recursive decomposition algorithm where compound tasks are broken down via domain-specific methods, and primitive tasks are solved by applying operators, allowing partial ordering of subtasks and heuristic sorting of variable bindings via `:sort-by` [s:007][s:009].
- **Counterfactual:** Without HTN methods, the planner would have to explore the entire classical search space, which SHOP2 avoids by restricting its search to nodes reachable using its specific domain knowledge, unlike planners that explore any space avoiding "bad" states [s:018].

## 1. What Was the Problem?
The problem was developing a planning system capable of handling complex, real-world domains that classical planning operators could not adequately represent or solve efficiently [s:004]. Classical planning operators were often less appropriate for real-world domains than HTN representations because HTN methods better characterize the way users think about problems and standard operating procedures [s:004]. The system needed to support axiomatic inference, mixed symbolic/numeric computations, and calls to external programs to be truly useful [s:002]. It also needed to handle temporal planning domains and allow tasks and subtasks to be partially ordered, enabling plans to interleave subtasks from different tasks [s:002]. The goal was to create a domain-independent engine that could be customized with domain-specific methods to dramatically improve performance [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches like SHOP (SHOP2's predecessor) struggled because they relied on hand-written domain descriptions that often contained mistakes, leading to incorrect solutions and disqualification from competitions [s:010]. Classical planners explored large parts of the search space that were irrelevant or "bad," whereas SHOP2 restricts its search space to only those nodes reachable using its HTN methods [s:018]. Other planners like TLPlan and TALPlanner used temporal logic to avoid bad states but could still explore vast portions of the search space, unlike SHOP2 which uses HTN methods to actively guide exploration [s:018]. The bottleneck was the lack of a mechanism to translate standard PDDL operators into a format that could be reliably used by an HTN planner without manual error [s:010].

## 3. What Solution Worked
The solution was SHOP2, a planning system that uses Hierarchical Task Networks (HTN) to decompose tasks into subtasks using domain-specific methods [s:004]. SHOP2 incorporates features from PDDL, such as quantifiers and conditional effects, and allows for partial ordering of tasks [s:002]. It introduced a `:sort-by` construct that allows authors to sort alternative variable bindings based on a heuristic criterion, guiding the search toward promising solutions first [s:009]. To ensure correctness, the developers wrote a translator program to automatically translate PDDL operators into SHOP2 domain descriptions, eliminating manual translation errors [s:010]. The system also supports a Multi-Timeline Preprocessing (MTP) technique to handle temporal domains by adding bookkeeping information to operators [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Task Selection:** The algorithm nondeterministically chooses a task $t$ from the set $T$ that has no predecessors, making it the first task to work on [s:007].
2.  **Primitive Case:** If $t$ is a primitive task, the system finds an action $a$ (instance of an operator) that matches $t$ and whose preconditions are satisfied in the current state $s$ [s:007].
3.  **Primitive Application:** It applies $a$ to $s$ by deleting `del(a)` and adding `add(a)`, appends $a$ to the plan $P$, and removes $t$ from $T$ [s:007].
4.  **Compound Case:** If $t$ is a compound task, the system chooses a method $m$ that decomposes $t$ into subtasks `sub(m)` [s:007].
5.  **Decomposition:** It modifies $T$ by removing $t$, adding `sub(m)`, and constraining tasks in `sub(m)` to precede tasks that $t$ preceded [s:007].
6.  **Heuristic Sorting:** When multiple methods or bindings exist, the `:sort-by` construct sorts them according to a specified criterion (e.g., cost), ensuring the most promising branch is explored first [s:009].
7.  **Temporal Handling:** For temporal domains, the MTP process adds `?start` and `?duration` parameters to operators and calculates `write-time` and `read-time` for dynamic properties to manage concurrency [s:013].

## 5. Concrete Walkthrough / Core Equation
We verify the fuel consumption logic used in the ZenoTravel domain, where the new fuel level is the current fuel minus the product of distance and burn rate [s:021]. This corresponds to the assignment `(assign ?new-fuel (- ?fuel (* ?dist ?burn)))` found in the domain description [s:021].

```python
# [d:toy_check]
import numpy as np

# Parameters from ZenoTravel domain context [s:021]
# Initial fuel level
initial_fuel = 100.0
# Distance between two cities (e.g., city1 to city2)
distance = 30.0
# Burn rate (fuel per unit distance)
burn_rate = 2.5

# Calculate fuel consumed
fuel_consumed = distance * burn_rate

# Calculate new fuel level using the formula: new_fuel = fuel - (dist * burn)
# This mirrors: (assign ?new-fuel (- ?fuel (* ?dist ?burn))) [s:021]
new_fuel = initial_fuel - fuel_consumed

# Verify the result
expected_new_fuel = 25.0

assert np.isclose(new_fuel, expected_new_fuel), f"Expected {expected_new_fuel}, but got {new_fuel}"
print(f"Fuel calculation verified: {initial_fuel} - ({distance} * {burn_rate}) = {new_fuel}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
SHOP2's planning procedure is proved to be sound and complete across a large set of planning problems, meaning if a solution exists within the methods provided, the planner is guaranteed to find a correct plan [s:010]. However, this guarantee relies on the domain description being correct; if the HTN methods do not accurately represent the domain, the planner will fail or produce incorrect results [s:010]. The system's performance is heavily dependent on the quality of the domain-specific methods; "hand-tailorable" means the engine is domain-independent, but the methods must be manually crafted for each domain [s:004]. In the 2002 International Planning Competition, SHOP2 received a "distinguished performance" award, but in optimization trials without time limits, it struggled to find solutions for larger problems within reasonable timeframes [s:016]. It breaks down or requires significant effort when the domain description is complex or when the search space for method selection is too large without effective `:sort-by` heuristics [s:016].
