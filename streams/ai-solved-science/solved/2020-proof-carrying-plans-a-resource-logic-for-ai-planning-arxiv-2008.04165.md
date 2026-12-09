---
schema_version: '2.1'
id: ARXIV-2008.04165
kind: solved_problem
title: 'Proof-Carrying Plans: a Resource Logic for AI Planning'
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 00b23e60c73b6cdc3dbc987756bd760c47c29dcd32756d94c21601751a753f40
one_sentence_insight: Encoding AI planning actions as typed functions between resource
  states lets you machine-check plan correctness and extract executable code from
  the same proof.
the_trick: By treating plan pre- and post-conditions as types and plans as proof terms
  under a Curry-Howard correspondence, the logic collapses verification and execution
  into a single artifact. A proof that a plan transforms state Pre to state Post is
  simultaneously a program that executes that plan, eliminating the traditional gap
  between checking and deploying.
counterfactual: Without the resource-logic framing that enforces valid-state consistency
  and separates constraints from state, plans could pass lightweight checks while
  harboring contradictory or unsound state transitions. There would be no unified
  system certifying correctness by construction rather than post-hoc inspection.
enabling_conditions:
- Curry-Howard correspondence linking proofs to programs, enabling extraction of executable
  code from verified plans
- Resource-logic state validity constraint preventing contradictory formula maps (no
  atom with both + and − polarity)
- Separating-composition operator (*) enabling local reasoning via a frame rule
- Agda formalisation providing machine-checked soundness relative to possible-world
  semantics
- Subtyping on states (S ⊑ S') allowing states to grow monotonically, supporting incremental
  plan construction
problem_structure:
  objects: Symbolic states built from formula maps (A ↦ + or A ↦ −) combined via separating
    composition; domain actions encoded as typed axioms with pre/post-condition states
    and constraint lists.
  unknown: A plan (proof term) that transforms a given initial state into a goal state
    under a specified domain context.
  constraints: State validity requires no atomic formula appearing with both positive
    and negative polarity; domain axioms impose equality/inequality constraints on
    arguments; subtyping enforces monotonic state growth.
  objective: Construct a typed proof term inhabiting the judgement Γ ⊢ {Pre} ⇝ {Post}
    | f, certifying plan correctness by construction and extracting it as executable
    code.
  regime: Deterministic symbolic planning with first-order predicates; no numerical
    functions, conditionals, or disjunctive goals in the current formulation.
  invariants: State consistency (no contradictory formula maps) is preserved across
    all plan steps; the separating-composition structure ensures local reasoning does
    not leak across disjoint state fragments.
failed_attempts:
- approach: Lightweight plan validators (e.g., VAL) checking preconditions, termination,
    and goal satisfaction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: VAL performs practical checks but offers no formal semantics and
    cannot certify plan correctness relative to a domain model in a way that scales
    to dependent-type reasoning or machine-checked verification.
  span: s:016
- approach: Split verification into separate domain-model verification and plan verification
    threads
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Verifying one aspect in isolation still leaves bugs in the other,
    and no unified formal system simultaneously handles state consistency, action
    pre/post-conditions, constraint management, and plan composition under a single
    sound logic.
  span: s:019
- approach: Formalisation of planning algorithms themselves (e.g., UCPOP)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing formalisations only covered certain implementation aspects
    of specific planners, and the complexity of modern planners—with efficiency as
    a primary concern—further complicated full verification.
  span: s:015
operator_interface:
  requires:
  - A domain context Γ encoding each action as a typed axiom with pre-condition state,
    post-condition state, and constraint list
  - States expressed as formula maps (A ↦ +/−) combined via a separating-composition
    operator, with a validity constraint forbidding contradictory polarity on any
    atomic formula
  - Plans expressible as sequential compositions of actions within the logic's first-order
    predicate and equality/inequality constraint language
  produces:
  - A typed proof term f inhabiting judgement Γ ⊢ {Pre} ⇝ {Post}, certifying plan
    correctness by construction
  - An executable program (e.g., Haskell or byte code) extracted via Curry-Howard
    correspondence, inheriting the full soundness proof
  - A machine-checked soundness guarantee relative to possible-world semantics, formalised
    in a proof assistant (Agda)
  conflicts_with:
  - Domains requiring numerical functions, conditionals, or disjunctive goals outside
    the PCP syntax
  - Concurrent or temporal planning scenarios not yet formalised within the current
    logic
  - Cases where the domain model itself is incorrect (plan correctness is relative
    to a sound domain specification)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a sequential transformation problem to a typed function between
    resource states, so that constructing a proof of type correctness simultaneously
    certifies and executes the transformation.

    '
  before_state: 'A planning problem with an initial state, a goal state, and a set
    of action axioms, where correctness of any candidate plan can only be checked
    post-hoc by a lightweight validator with no formal semantics.

    '
  obstacle: 'No unified formal system simultaneously enforces state consistency, action
    pre/post-condition satisfaction, constraint management, and plan composition under
    a single sound logic with executable semantics—leaving a persistent gap between
    verification and deployment.

    '
  transformation: 'Encode each action as a typed judgement Γ ⊢ {Pre} ⇝ {Post} | α,
    build states from formula maps under a validity constraint (no contradictory polarity),
    compose plans via a sequencing rule, and exploit the Curry-Howard correspondence
    so that the proof term is itself the executable plan.

    '
  invariant_exploited: 'The Curry-Howard isomorphism between typed lambda calculus
    and intuitionistic logic: a proof of a type is a program of that type, so verification
    and execution are the same object.

    '
  cost_paid: 'Restriction to deterministic, first-order, sequential planning within
    the PCP syntax; no support for numerical functions, conditionals, disjunctive
    goals, or concurrency; the domain model must be independently verified.

    '
  preconditions:
  - Each action axiom is expressible with first-order predicates and equality/inequality
    constraints
  - States are representable as formula maps with a separating-composition operator
    and a validity constraint
  - The domain model (action pre/post-conditions) is itself correct
  failure_modes:
  - Plans requiring numerical computation, branching conditionals, or disjunctive
    goals fall outside the typed syntax and cannot be expressed
  - Concurrent or temporal action interactions are not captured by the current sequential
    composition rule
  - If the domain axioms are unsound, the extracted plan inherits the unsoundness
    despite being type-correct
sources:
- id: ARXIV-2008.04165
  title: 'Proof-Carrying Plans: a Resource Logic for AI Planning'
  url: https://arxiv.org/abs/2008.04165
solves:
- P-proof-carrying-plans-a-resource-logic-for-ai-planning
uses:
- curry-howard-proposition-as-process
- separating-composition-of-state-fragments
- subtyping-on-resource-states
- frame-rule-local-reasoning
breaks_obstacle:
- verification-deployment-gap
- unsound-state-transition-blindness
- fragmented-plan-verification
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 55.83
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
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
    exec_on: eng-02
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The PCP logic treats AI planning actions as typed functions between resource states, enabling machine-checked verification of plans via a Curry-Howard correspondence formalised in Agda [s:003][s:017].
- **The Trick:** By encoding plan pre- and post-conditions as types and plans as functions, the logic lets you both prove a plan correct *and* extract it as executable code—eliminating the gap between verification and deployment [s:017][s:032].
- **Counterfactual:** Without the resource-logic framing (separating constraints from state, enforcing valid-state consistency), plans could pass verification while harboring inconsistent or unsound state transitions [s:025][s:027].

## 1. What Was the Problem?

AI planners generate sequences of actions (plans) from symbolic domain and problem specifications, but verifying that these plans are correct remains an open challenge [s:006][s:010]. Existing plan validators like VAL check precondition satisfaction, termination, and goal satisfaction in a lightweight, practical way, yet they are disjoint from the rigorous type-based verification and resource-logic traditions in programming language research [s:016]. Even well-understood planning algorithms can produce incorrect plans, and no mainstream planner has been fully verified [s:015]. The PCP logic was introduced to bridge this gap between AI planning and formal verification, offering a principled proof system where plan correctness is certified by construction rather than checked post-hoc [s:017][s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior verification approaches split into domain-model verification and plan verification, leaving a persistent gap: verifying one aspect still leaves bugs in the other [s:019]. Lightweight validators like VAL perform practical checks but offer no formal semantics—they cannot certify that a plan is correct relative to a domain model in a way that scales to dependent-type reasoning [s:016]. Formalisation efforts on planning algorithms themselves (e.g., UCPOP) only covered certain implementation aspects, and the complexity of modern planners—with efficiency as a primary concern—further complicates full verification [s:015]. The deeper bottleneck was the lack of a unified formal system that simultaneously handles state consistency, action pre/post-conditions, constraint management, and plan composition under a single sound logic with executable semantics [s:017][s:019].

## 3. What Solution Worked

The PCP logic introduces a resource logic inspired by Linear logic, Separation logic, and Hoare logic, combined with the Curry-Howard correspondence [s:003][s:017]. Plans are typed functions: a judgement Γ ⊢ {Pre} ⇝ {Post} | f means "plan f transforms state Pre to state Post under domain context Γ" [s:023][s:042]. States are built from formula maps (A ↦ + or A ↦ −) combined via a separating-composition operator (*), with a validity constraint ensuring no contradictory maps [s:025][s:039]. The logic has five core rules: ApplyAction (selecting domain axioms), composition (sequencing plans), a frame rule for local reasoning, and two structural rules (weakening and shrink) [s:030]. Soundness is proved relative to possible-world semantics, and the entire logic plus proof is formalised in Agda, enabling extraction to executable Haskell or byte code [s:018][s:020][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Domain encoding as context Γ:** Each PDDL action becomes a context entry φ(x̄); {P(x̄)} ⇝ {Q(x̄)} | α x̄, where φ is a constraint list (equality/inequality) and P, Q are states built from formula maps [s:027][s:037][s:039].
2. **State validity enforcement:** A state is valid only if no atomic formula appears with both + and − polarity, preventing inconsistent worlds from entering the logic [s:025][s:039].
3. **Subtyping on states:** The ordering S ⊑ S' allows a state to grow by adding formula maps, supporting the frame rule for local reasoning [s:041].
4. **Plan construction via rules:** ApplyAction picks a domain axiom; composition sequences actions; the frame rule adds irrelevant state fragments; shrink and weakening handle structural adjustments [s:030].
5. **Curry-Howard extraction:** The proof term f inhabiting type {P} ⇝ {Q} is extracted as a Haskell function—an action handler that executes the plan on an initial state to produce the goal state [s:032][s:042].
6. **Soundness proof:** The logic is proved sound relative to standard possible-world semantics used in AI planning, and the entire development is machine-checked in Agda [s:018][s:030].

## 5. Concrete Walkthrough / Core Equation

Consider the BlocksWorld example: initial state P_ab = {onTable a ↦ +, onTable b ↦ +, clear a ↦ +, clear b ↦ +, handEmpty ↦ +} and goal Q_ab = {on a b ↦ +, onTable b ↦ +} [s:031]. The plan f_ab = pickup_from_table a ; putdown_on_stack a b transforms P to Q [s:021]. [d:toy_check]

```python
# [d:toy_check]
# [d:toy_check] Verify that applying pickup_from_table then putdown_on_stack
# transforms the initial state to the goal state in BlocksWorld.

def apply_action(state, action, arg):
    """Deterministic state transition for BlocksWorld actions."""
    s = dict(state)
    if action == "pickup_from_table":
        # Preconditions: handEmpty, onTable x, clear x
        assert s.get("handEmpty") == "+" and s.get(f"onTable {arg}") == "+" and s.get(f"clear {arg}") == "+"
        s["handEmpty"] = "-"
        s[f"onTable {arg}"] = "-"
        s[f"holding {arg}"] = "+"
        s[f"clear {arg}"] = "+"  # remains clear after pickup (no object on top)
    elif action == "putdown_on_stack":
        x, y = arg
        assert s.get(f"holding {x}") == "+" and s.get(f"clear {y}") == "+" and x != y
        s[f"holding {x}"] = "-"
        s[f"clear {y}"] = "-"
        s[f"on {x} {y}"] = "+"
        s["handEmpty"] = "+"
    return s

# Initial state P_ab
P_ab = {"onTable a": "+", "onTable b": "+", "clear a": "+", "clear b": "+", "handEmpty": "+"}

# Apply plan f_ab
s1 = apply_action(P_ab, "pickup_from_table", "a")
s2 = apply_action(s1, "putdown_on_stack", ("a", "b"))

# Goal state Q_ab: on a b is +, onTable b is +
assert s2["on a b"] == "+"
assert s2["onTable b"] == "+"
# Intermediate consistency: no contradictory maps
for key in s2:
    assert s2[key] in ("+", "-")
print("Plan f_ab verified: P_ab -> Q_ab is valid.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The PCP logic's soundness is proved relative to possible-world semantics and fully formalised in Agda, meaning the correctness guarantee is machine-checked rather than informal [s:018][s:030]. The validity constraint on states (no contradictory formula maps) is enforced structurally, so inconsistent states cannot arise within the logic [s:025][s:039]. However, the current formulation targets deterministic planning with first-order predicates and equality/inequality constraints [s:037][s:027]. Extensions to concurrency, temporal planning, and richer constraint languages are envisaged but not yet formalised [s:019]. The approach also assumes the domain model itself is correct—a gap that domain-model verification (a separate research thread) must address independently [s:012][s:019]. The extraction to executable code inherits the full correctness proof, but only for plans expressible within the PCP syntax; plans requiring numerical functions, conditionals, or disjunctive goals fall outside the current scope [s:010][s:037].
