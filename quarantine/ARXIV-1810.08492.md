---
schema_version: '2.1'
id: ARXIV-1810.08492
kind: solved_problem
title: 'A Framework for Robot Programming in Cobotic Environments: First user experiments'
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: b6a65f6b521e8981a38f4c19e529d73c4d360e929e5cce633a4b83e74915eefd
one_sentence_insight: Non-expert users can program a cobot by demonstrating atomic actions whose preconditions
  and effects are automatically compiled into planner-ready operators.
the_trick: The framework exploits the shared logical representation of preconditions and effects between
  Programming by Demonstration and Automated Planning, so a user's physical demonstration is automatically
  generalized into a PDDL operator that a domain-independent planner can consume. This means the user
  never writes code; they move the robot's limb, and the system extracts boolean state predicates (preconditions
  and effects) from observed world-state changes before and after each demonstration.
counterfactual: Without decomposition into reusable atomic operators, a user would have to teach each
  full action sequence separately, making every goal change a new time-consuming teaching session. The
  robot would be sequence-locked to a single goal and unable to deduce a new plan from a different starting
  configuration.
enabling_conditions:
- Physical direct-manipulation interface allowing non-expert users to demonstrate actions by moving the
  robot's limb
- Shared logical representation (preconditions and effects) bridging PbD demonstrations and PDDL planning
  operators
- Automated state-change observation (before/after world-state snapshots) to extract boolean predicates
  without user annotation
- Incremental learning loop where execution failures prompt the user to refine and generalize action models
- Domain-independent automated planner capable of composing learned operators into arbitrary goal-directed
  sequences
problem_structure:
  objects: Atomic robot actions modeled as logical operators with boolean preconditions and effects over
    world-state predicates (object positions, zone occupancy, object colors).
  unknown: A generalized set of PDDL operators (preconditions and effects) that the planner can compose
    to solve any user-specified goal from any initial state.
  constraints: Operators must be learned by non-expert users through physical demonstration only; preconditions
    must be complete enough to avoid execution failures; effects must accurately reflect post-demonstration
    world state; the operator vocabulary must be expressible in PDDL for the planner to consume.
  objective: Enable a zero-programming-knowledge user to build a reusable action library that an automated
    planner can compose into valid action sequences for arbitrary goals.
  regime: Small-scale manipulation domains with discrete object positions and a finite set of atomic actions;
    validated with 11 users in a block-moving scenario using a Baxter Research Robot.
  invariants: Each atomic action's preconditions and effects remain logically consistent across demonstrations;
    the world-state representation (boolean predicates over object-zone assignments) is preserved through
    operator composition; zone occupancy and object positions are mutually exclusive and exhaustive.
failed_attempts:
- approach: Mapping-function and hidden Markov model based Programming by Demonstration
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These implementations learn an ordered action sequence for a single goal and cannot deduce
    a different action sequence from a new goal, making them sequence-locked rather than goal-oriented.
  span: s:004
- approach: Neural-network and system-model based PbD approaches
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: 'While these methods can learn good policies from demonstrations, they are not goal-oriented:
    the robot learns a fixed ordered sequence and cannot reason about alternative plans for different
    goals.'
  span: s:008
- approach: Kuniyoshi et al. action-sequence learning from different initial states
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This work learned action sequences to achieve a single goal from different initial states
    but did not learn different action models that can be applied independently and composed by a planner.
  span: s:009
- approach: Veeraraghavan et al. pre-programmed PDDL action models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This work represented action models in PDDL for planning but did not allow non-expert
    users to teach those models by demonstration, requiring expert-level PDDL encoding.
  span: s:012
operator_interface:
  requires:
  - A discrete or discretizable world-state representable as boolean predicates
  - Observable before-and-after state snapshots for each demonstrated action
  - A domain-independent planner capable of consuming PDDL operators
  - A human-in-the-loop channel for iterative model refinement upon failure
  produces:
  - A library of generalized, reusable operators each with explicit preconditions and effects
  - An automated planner that composes operators into arbitrary goal-directed action sequences
  - Incrementally refined operator models that generalize across instances of a task class
  conflicts_with:
  - Continuous or high-dimensional state spaces where boolean predicate extraction is infeasible
  - Tasks requiring precise continuous trajectories rather than discrete state transitions
  - Domains where preconditions are quantitative thresholds rather than discrete predicates
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a sequential decision-making problem to a library of reusable precondition-effect
    operators extracted from demonstrations, then delegate goal-directed composition to a domain-independent
    planner that shares the same logical representation.

    '
  before_state: 'A set of demonstrated action instances, each a concrete (state_before, action, state_after)
    triple, but no generalized model linking demonstrations to a goal-directed planner; the system can
    replay a single demonstrated sequence but cannot compose new sequences for novel goals.

    '
  obstacle: 'The representational gap between intuitive demonstration-based learning (which captures ordered
    action sequences for a single goal) and formal automated planning (which requires expert-encoded operators
    with preconditions and effects); neither side alone bridges to reusable, goal-flexible skill composition.

    '
  transformation: 'Observe state changes before and after each demonstration to extract generalized preconditions
    and effects, automatically translate them into a formal planning language (PDDL), and feed the resulting
    operator library to a domain-independent planner that composes operators for any user-specified goal;
    upon planner failure, iteratively refine operator generality with the user.

    '
  invariant_exploited: 'The shared logical structure of preconditions and effects between the demonstration
    representation and the planning representation — a single predicate-effect schema serves both as the
    output of learning and the input of planning, eliminating the representational gap.

    '
  cost_paid: 'Requires a human-in-the-loop iterative refinement cycle; the boolean predicate abstraction
    loses continuous or quantitative detail; the operator library may be incomplete until failure scenarios
    prompt the user to add missing preconditions.

    '
  preconditions:
  - World state must be discretizable into boolean predicates observable before and after each action
  - A domain-independent planner must exist that accepts the target formal planning language
  - A human user must be available to validate and refine extracted operators upon failure
  failure_modes:
  - Incomplete initial operator library where users fail to identify missing preconditions without being
    prompted by explicit failure scenarios
  - Continuous or high-dimensional state spaces where boolean predicate extraction is intractable
  - Users making overly broad assumptions about operator applicability, expecting the system to handle
    unmodeled edge cases
sources:
- id: ARXIV-1810.08492
  title: 'A Framework for Robot Programming in Cobotic Environments: First user experiments'
  url: https://arxiv.org/abs/1810.08492
solves:
- P-a-framework-for-robot-programming-in-cobotic-environment
uses:
- programming_by_demonstration
- automated_planning_pddl
- precondition_effect_extraction
- incremental_model_refinement
breaks_obstacle:
- sequence_locked_demonstration_learning
- expert_coding_barrier_for_non_expert_users
- goal_change_requires_full_reteaching
depends_on: []
combines_with:
- ARXIV-1809.11044
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.79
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
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Non-expert users can program a cobot by teaching atomic actions with preconditions and effects via demonstration, then letting an automated planner compose those actions into any goal-directed sequence [s:002][s:005].
- **The Trick:** The framework exploits the shared logical representation of preconditions and effects between Programming by Demonstration and Automated Planning, so a user's physical demonstration is automatically generalized into a PDDL operator that a domain-independent planner can consume [s:009][s:010][s:038].
- **Counterfactual:** Without this decomposition into reusable atomic operators, a user would have to teach each full action sequence separately, making every goal change a new time-consuming teaching session [s:004].

## 1. What Was the Problem?
Small companies hesitate to adopt collaborative robots because of high initial costs and a lack of trained personnel with the expertise to program them [s:003]. Traditional robot programming requires writing machine commands, which non-expert users cannot do [s:004]. Existing Programming by Demonstration systems teach robots an ordered action sequence for a single goal, but the robot cannot deduce a new action sequence from a different goal [s:004]. If the goal changes, the user must teach an entirely new sequence, which is complicated and time-consuming [s:004]. The core problem is enabling a user with zero programming knowledge to teach a robot a set of reusable skills that the robot can autonomously combine to reach any user-specified goal [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing PbD implementations focus on learning a good policy from demonstrations, using techniques like mapping functions, hidden Markov models, neural networks, or system models [s:008]. However, these implementations are not goal-oriented: the robot learns an ordered action sequence for a single goal and cannot deduce an action sequence from a given goal [s:004]. Prior work by Kuniyoshi et al. learned action sequences to achieve a single goal from different initial states, but did not learn different action models that can be applied independently [s:009]. Veeraraghavan et al. represented pre-programmed action models in PDDL but did not let non-expert users teach those models by demonstration [s:012]. The bottleneck was the gap between PbD (intuitive but sequence-locked) and automated planning (goal-directed but requiring expert PDDL encoding) [s:004][s:012].

## 3. What Solution Worked
The framework combines PbD and Automated Planning through a four-step loop: (i) the user teaches atomic actions by demonstration, (ii) the robot plans a solution for a defined goal, (iii) the robot executes the action plan, and (iv) the user revisits learned action models for incremental learning [s:013]. The user demonstrates a specific action physically; the robot observes state changes before and after to extract preconditions and effects, building a generalized operator automatically translated into PDDL [s:015]. The planning domain is fed to an automated planner that generates an ordered action sequence for any user-specified goal [s:018]. If execution fails in a new context, the user refines the action model, enabling incremental learning [s:019]. This was validated with 11 participants of diverse backgrounds using a Baxter Research Robot [s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The user physically demonstrates an atomic action (e.g., moving a red block from zone D to zone A) by direct manipulation of the robot's limb [s:025].
2. The robot observes the world state before and after the demonstration, extracting preconditions (e.g., "red block on zone D") and effects (e.g., "red block on zone A") to build a generalized operator [s:015].
3. The generalized operator is automatically translated into PDDL, creating a planning domain without any programming knowledge from the user [s:015][s:011].
4. When a new scenario is presented (e.g., a blue block instead of red), the robot attempts to apply the existing operator and encounters a failure if preconditions are too specific [s:026].
5. The user modifies the action model (e.g., generalizing "red block" to "block"), incrementally refining the operator [s:026].
6. Further failure scenarios (e.g., occupied arrival zone) prompt the user to add missing preconditions like "zone A is empty" [s:026][s:033].
7. Once the action model is sufficiently general, the automated planner composes it with other operators to solve arbitrary goal-directed tasks, including permutation problems [s:018][s:035].
8. All 11 users understood preconditions and effects, validated the extracted action models, and unanimously agreed the robot acted intelligently when solving the permutation problem [s:033][s:035].

## 5. Concrete Walkthrough / Core Equation
Consider a toy scenario with two zones (D and A) and two blocks (red, blue) [d:toy_check]. We model the `moveObject` operator's preconditions and effects as boolean state predicates and verify that a naive operator (specific to "red block") fails on a blue block, while a generalized operator succeeds [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# State: (red_at_D, red_at_A, blue_at_D, blue_at_A, zone_D_empty, zone_A_empty)

def apply_move_object(state, block_idx, generalized):
    """Apply moveObject from D to A. Returns new state or None if precondition fails."""
    red_at_D, red_at_A, blue_at_D, blue_at_A, zone_D_empty, zone_A_empty = state
    positions = [(red_at_D, red_at_A), (blue_at_D, blue_at_A)]
    block_at_D, block_at_A = positions[block_idx]

    # Preconditions
    if not block_at_D:
        return None  # block not at D
    if not zone_D_empty:
        return None  # zone D occupied by another block
    if not generalized and block_idx == 1:
        return None  # naive operator only works for red block (index 0)
    if not zone_A_empty:
        return None  # zone A occupied

    # Effects: move block from D to A
    new_red_at_D, new_red_at_A = positions[0]
    new_blue_at_D, new_blue_at_A = positions[1]
    if block_idx == 0:
        new_red_at_D, new_red_at_A = False, True
    else:
        new_blue_at_D, new_blue_at_A = False, True

    new_zone_D_empty = not (new_red_at_D or new_blue_at_D)
    new_zone_A_empty = not (new_red_at_A or new_blue_at_A)

    return (new_red_at_D, new_red_at_A, new_blue_at_D, new_blue_at_A,
            new_zone_D_empty, new_zone_A_empty)

# Initial state: red at D, blue at A, D occupied, A occupied
initial = (True, False, False, True, False, False)

# Naive operator (block_idx=0, generalized=False): move red from D to A
# Fails because zone_A_empty is False (blue is at A)
result_naive = apply_move_object(initial, 0, generalized=False)
assert result_naive is None, "Naive operator should fail: zone A occupied"

# Generalized operator: move blue from D to A
# State: blue at D, red at A, D occupied, A occupied
state_blue_at_D = (False, True, True, False, False, False)
result_blue = apply_move_object(state_blue_at_D, 1, generalized=True)
assert result_blue is None, "Generalized operator should fail: zone A occupied by red"

# Swap: first move red from A to D (swap roles by swapping state)
# After swap: red at A, blue at D, D empty, A empty
state_after_swap = (False, True, True, False, False, False)
# Actually we need: red at A, blue at D, both zones empty
state_ready = (False, True, False, True, True, True)
# red at A, blue at D, D empty, A empty
result_blue2 = apply_move_object(state_ready, 1, generalized=True)
assert result_blue2 is not None, "Generalized operator should succeed when zone A is empty"
assert result_blue2[3] == True, "Blue should be at A after move"
assert result_blue2[2] == False, "Blue should not be at D after move"
print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The framework was validated through user experiments with 11 participants of diverse educational backgrounds using a Baxter Research Robot [s:031]. All users successfully understood and validated the extracted action model and adopted the notion of preconditions and effects easily [s:033]. However, no user immediately identified missing conditions (such as generalizing over colors or checking for empty zones) without being faced with failure scenarios [s:033]. Users also made wide assumptions about the robot's capabilities, expecting it to handle occupied positions even when those were not in the action model [s:034]. The framework breaks down when the action model is incomplete and the user is not prompted by failure scenarios to refine it [s:019][s:033]. The authors note that a complete vocabulary of possible logical conditions should be proposed during action model creation, since users struggle to formulate missing preconditions in the correct logical form [s:033][s:038]. Future work calls for richer domains, quantitative experiments, and statistical methods for generalization [s:040].
