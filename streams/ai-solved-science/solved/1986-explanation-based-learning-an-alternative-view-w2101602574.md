---
schema_version: '2.1'
id: W2101602574
kind: solved_problem
title: 'Explanation-Based Learning: An Alternative View'
year: 1986
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 107d2a663fde70f22e34b9e644534dde989943e16ca4626417aa80c7944a4efd
raw_observation:
  what_was_getting_in_the_way: The existing EBG framework could only generalize by goal regression, which
    produced sufficient conditions but could not recover the correct goal concept, could not alter the
    structure of the explanation, and could not generalize predicates whose operationality depended on
    their arguments [s:015] [s:014].
  what_changed: DeJong and Mooney replaced goal regression with a single-pass algorithm that maintains
    two simultaneous substitutions—SPECIFIC and GENERAL—updated incrementally each time a domain rule
    is added to the explanation structure, eliminating the need for a second rederivation pass [s:020]
    [s:021].
  what_moved: The generalized antecedents produced by the new algorithm are functionally equivalent to
    the corrected goal-regression technique, but the process is integrated with explanation construction
    rather than requiring an independent post-hoc trace, and it naturally supports learning from observation
    and structural re-generalization [s:021] [s:022].
one_sentence_insight: You can generalize an explanation in a single forward pass by tracking two unification
  substitutions in lockstep with proof construction, rather than regressing backward and rederiving.
the_trick: Maintain a SPECIFIC substitution (binding constants to the training example) and a GENERAL
  substitution (binding to variables) simultaneously; each new rule application updates both via most-general
  unifiers, so the generalized goal concept falls out automatically [s:020] [s:021]. The two substitutions
  are computed in lockstep at every rule application, so by the time the explanation tree is fully built
  the generalized antecedent and goal are already available without any backward pass.
counterfactual: Without this dual-substitution scheme, the system must make two full passes through the
  explanation (regress, then rederive), and still cannot handle structural changes or observation-based
  learning [s:016] [s:021].
enabling_conditions:
- The performance element is a schema-based problem-solving system with a library of Horn-clause domain
  rules.
- A dynamic operationality criterion is available, derived from the system's own schema library rather
  than fixed externally.
- Explanations are constructed as proof trees via forward rule application, allowing incremental substitution
  tracking.
problem_structure:
  objects: Horn-clause domain rules, proof trees (explanation structures), logical predicates with typed
    arguments, and two parallel unification substitutions (SPECIFIC and GENERAL) maintained over variables
    and constants.
  unknown: The generalized goal concept and generalized antecedent conditions that capture the correct
    scope of the learned rule, without over-generalizing beyond what the explanation supports.
  constraints: The generalized goal must be functionally equivalent to what the corrected goal-regression
    method would produce; the GENERAL substitution must never bind a variable to a constant (preserving
    generality); the SPECIFIC substitution must always recover the original training example when applied.
  objective: Produce a correct, maximally general learned concept in a single pass through the explanation,
    replacing the fragile two-pass regress-then-rederive procedure.
  regime: Deterministic symbolic reasoning over Horn-clause logic with discrete predicate arguments; no
    continuous or asymptotic regime—correctness is binary (the generalized goal either captures the right
    scope or it does not).
  invariants: The SPECIFIC substitution always recovers the training example when applied to the generalized
    goal; the GENERAL substitution preserves variable-ness (never binds to constants); the set of generalized
    antecedents is identical to what corrected goal regression would produce.
failed_attempts:
- approach: Goal regression (two-pass regress-then-rederive)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Goal regression alone produced sufficient conditions but could not recover the correct
    goal concept, as shown by the suicide example where regression yielded KILL(x,y) instead of the correct
    KILL(y,y) [s:015]. The corrected version required a second full rederivation pass, making the process
    fragile and unable to handle structural changes to the explanation [s:016].
  span: s:015
- approach: Static per-predicate operationality criterion
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Operationality was defined per-predicate as a static external input, but predicates like
    PROVABLE are operational for some arguments (e.g., "2+2=4") and not for others (e.g., "Fermat's Last
    Theorem"), so a static predicate-level criterion was fundamentally inadequate [s:014].
  span: s:014
- approach: EBG framework treating learning as pure generalization over theorem-proving structures
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The existing EBG framework ignored concept refinement (specialization), learning from
    untutored observation, and the ability to alter the structure of an explanation, limiting its applicability
    to only one narrow form of learning [s:002] [s:005].
  span: s:002
operator_interface:
  requires:
  - A deductive proof structure (Horn-clause derivation tree) built from domain rules applied to a concrete
    training example
  - A set of known schemata or schemas whose applicability defines the operationality criterion
  produces:
  - A generalized goal concept and generalized antecedents in a single forward pass, with correct variable-binding
    structure preserved
  - A dynamic operationality criterion that expands as new schemata are acquired
  conflicts_with:
  - Domains lacking a schema-based performance element (no schemata to derive operationality from)
  - Domains requiring explanation-structure alteration (concept refinement / specialization) where no
    implementing system exists
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_substitution_lockstep_generalization
  abstract_form: 'Maintain two simultaneous unification substitutions—one binding to concrete constants,
    one binding to abstract variables—in lockstep with forward proof construction, so that a generalized
    concept emerges automatically at the end of a single pass without any backward regression or rederivation.

    '
  before_state: 'A deductive proof tree constructed from domain rules applied to a concrete example, where
    generalization requires a separate backward goal-regression pass followed by a second rederivation
    pass to recover the correct generalized goal concept.

    '
  obstacle: 'Backward goal regression produces only sufficient conditions for the training example but
    cannot recover the correct goal concept (yielding over-general or structurally wrong results), cannot
    alter the structure of the explanation, and cannot generalize predicates whose operationality depends
    on their arguments—requiring a fragile two-pass design.

    '
  transformation: 'At each rule application during forward explanation construction, compute a SPECIFIC
    most-general unifier (binding variables to concrete constants from the example) and a GENERAL most-general
    unifier (binding variables to other variables), then propagate both substitutions incrementally to
    all remaining conjuncts; after the full explanation is built, apply the GENERAL substitution to the
    original goal to obtain the generalized concept directly.

    '
  invariant_exploited: 'The algebraic identity that most-general unification is compositional: the lockstep
    composition of per-rule SPECIFIC and GENERAL unifiers over the entire proof tree is equivalent to
    the result of a full backward regression followed by rederivation, but computed in a single forward
    pass.

    '
  cost_paid: 'Requires maintaining two parallel substitution structures and updating both at every rule
    application; assumes the performance element is a schema-based problem-solving system, so it cannot
    operate in domains without schemata; cannot handle explanation-structure alteration (specialization/refinement).

    '
  preconditions:
  - A Horn-clause domain theory with rules applicable to the training example
  - A schema-based performance element whose existing schemata define the operationality criterion
  - The training example must be fully explained by the domain rules (complete proof tree exists)
  failure_modes:
  - If the domain lacks schemata, the operationality criterion cannot be derived and generalization cannot
    terminate
  - If the correct concept requires structural alteration of the explanation (e.g., replacing a sequence
    of primitive actions with a composite), the method cannot produce it
  - If operationality requires capabilities the system does not yet possess, a chicken-and-egg deadlock
    prevents learning
  - Explanation-based refinement (specialization) remains unsupported; only generalization is handled
sources:
- id: W2101602574
  title: 'Explanation-Based Learning: An Alternative View'
  url: https://doi.org/10.1007/bf00114116
solves:
- P-explanation-based-learning-an-alternative-view
uses:
- operationality-criterion-filtering
breaks_obstacle:
- disparate-explanation-methods-lack-unified-mechanism
depends_on:
- id: W2180885055
  span: s:015
  reason: '[s:015] explicitly identifies the goal-regression inadequacy of the prior EBG framework (W2180885055)
    as the bottleneck this paper overcomes.'
combines_with: []
provenance:
  memory_snapshot_sha: 66d5e9d9f670
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 64.35
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The existing explanation-based generalization (EBG) framework of Mitchell, Keller, and Kedar-Cabelli could only generalize by goal regression, which produced sufficient conditions but could not recover the correct goal concept, could not alter the structure of the explanation, and could not generalize predicates whose operationality depended on their arguments [s:015] [s:014].
- **What Changed:** DeJong and Mooney replaced goal regression with a single-pass algorithm that maintains two simultaneous substitutions—SPECIFIC and GENERAL—updated incrementally each time a domain rule is added to the explanation structure, eliminating the need for a second rederivation pass [s:020] [s:021].
- **What Moved:** The generalized antecedents produced by the new algorithm are functionally equivalent to the corrected goal-regression technique, but the process is integrated with explanation construction rather than requiring an independent post-hoc trace, and it naturally supports learning from observation and structural re-generalization [s:021] [s:022].
- **One-Sentence Insight:** You can generalize an explanation in a single forward pass by tracking two unification substitutions in lockstep with proof construction, rather than regressing backward and rederiving [s:020].
- **The Trick:** Maintain a SPECIFIC substitution (binding constants to the training example) and a GENERAL substitution (binding to variables) simultaneously; each new rule application updates both via most-general unifiers, so the generalized goal concept falls out automatically [s:020] [s:021].
- **Counterfactual:** Without this dual-substitution scheme, the system must make two full passes through the explanation (regress, then rederive), and still cannot handle structural changes or observation-based learning [s:016] [s:021].

## 1. What Was the Problem?

Mitchell, Keller, and Kedar-Cabelli had proposed a unifying framework for explanation-based generalization (EBG), but DeJong and Mooney identified six specific inadequacies when applying it to their own systems at Illinois [s:001]. The core problem was that the existing EBG method treated learning as purely a generalization task over theorem-proving structures, ignoring concept refinement (specialization), learning from untutored observation, and the ability to alter the structure of an explanation [s:002] [s:005]. The framework also lacked a principled way to determine operationality—the criterion for when a learned concept can be efficiently recognized—treating it as a static external input rather than something derivable from the system's own capabilities [s:019]. Furthermore, goal regression, the mechanism EBG used to generalize, could produce sufficient conditions for an example but could not recover the proper goal concept, as shown by the suicide example where regression yielded `KILL(x,y)` instead of the correct `KILL(y,y)` [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The goal-regression approach required two separate passes: first regress the goal through the explanation to get generalized antecedents, then rederive a new proof from those antecedents to recover the generalized goal concept [s:016]. This two-pass design was not just inefficient—it was fragile. In the suicide example, regression alone produced `DEPRESSED(y) ∧ BUY(y,c) ∧ GUN(c) → KILL(x,y)`, which was wrong because the explanation only supported `KILL(y,y)` (suicide), not general killing [s:015]. The corrected version required rederiving the proof, but this still could not handle structural changes to the explanation. For instance, in the robot assembly domain, an observed sequence of TRANSLATE-TRANSLATE-ROTATE-TRANSLATE actions could not be restructured into a more efficient MOVETO action, because EBG could not alter the explanation's structure [s:012] [s:013]. The operationality criterion was also stuck: it was defined per-predicate, but predicates like PROVABLE are operational for some arguments (e.g., "2+2=4") and not for others (e.g., "Fermat's Last Theorem"), so a static predicate-level criterion was fundamentally inadequate [s:014].

## 3. What Solution Worked

DeJong and Mooney proposed a single-pass generalization algorithm that replaces goal regression entirely [s:019]. The algorithm maintains two substitutions simultaneously: a SPECIFIC substitution that binds variables to constants from the training example, and a GENERAL substitution that binds variables to other variables [s:020]. As each domain rule is applied during explanation construction, the algorithm computes most-general unifiers between the antecedent and consequent expressions and updates both substitutions incrementally [s:020]. This means the generalized goal concept is available at the end of the single pass without any rederivation [s:021]. The technique is functionally equivalent to the corrected goal-regression method—the same generalized antecedents emerge—but it is integrated with explanation building rather than requiring a separate post-hoc process [s:021]. Additionally, the authors made the operationality criterion dynamic and derivable from the system's own schema library: a goal is operational if and only if the system possesses a schema that can achieve it, and as new schemas are learned, the set of operational goals expands [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Construct the explanation** by applying domain rules to the training example, building a proof tree from Horn-clause inference rules [s:004].
2. **At each rule application**, identify the equality between the expression being explained (e₁) and the rule's antecedent/consequent (e₂) [s:020].
3. **Compute the SPECIFIC unifier** (σ) between e₁ and e₂, binding variables to the concrete constants from the training example, and update the SPECIFIC substitution [s:020].
4. **Compute the GENERAL unifier** (γ) between the already-substituted expressions, binding variables to other variables, and update the GENERAL substitution [s:020].
5. **Propagate both substitutions** to all remaining conjuncts in the regressed expression before continuing [s:020].
6. **After the full explanation is built**, the GENERAL substitution applied to the original goal yields the generalized goal concept directly—no second pass needed [s:021].
7. **For the suicide example**, the algorithm produces `DEPRESSED(w) ∧ BUY(w,z) ∧ GUN(z) → KILL(w,w)`, correctly capturing that the explanation only supports suicide, not general killing [s:021].
8. **Operationality is schema-derived**: a goal is operational iff the system has a schema to achieve it, making the criterion dynamic and self-updating as new schemas are learned [s:019].

## 5. Concrete Walkthrough / Core Equation

Let's walk through the dual-substitution unification on the suicide example from the paper [d:toy_check]. The domain rules are: R1: `DEPRESSED(y) ∧ BUY(y,z) ∧ GUN(z) → KILL(y,y)`, R2: `HATE(y,y) → DEPRESSED(y)`, R3: `POSSESS(y,c) ∧ BUY(y,c) → BUY(y,c)`, R4: `WEAPON(c) → GUN(c)`. The training example has constants JOHN, OBJ1. We track SPECIFIC (constants) and GENERAL (variables) substitutions as each rule fires. The key identity to verify: after processing all rules, the GENERAL substitution applied to `KILL(x,y)` must yield `KILL(w,w)`—capturing the self-referential structure of suicide.

```python
# [d:toy_check]
from sympy import symbols

# Constants from training example
JOHN, OBJ1 = 'JOHN', 'OBJ1'
# Variables for generalized form
w, z = 'w', 'z'

# Rule R1: DEPRESSED(y) & BUY(y,z) & GUN(z) -> KILL(y,y)
# Training example: KILL(JOHN, JOHN)
# SPECIFIC unifier of KILL(x,y) with KILL(JOHN,JOHN): x=JOHN, y=JOHN
specific = {'x': JOHN, 'y': JOHN}
# GENERAL unifier of KILL(x,y) with KILL(w,w): x=w, y=w
general = {'x': w, 'y': w}

# After R1 fires, antecedents are DEPRESSED(y), BUY(y,z), GUN(z)
# Apply SPECIFIC: DEPRESSED(JOHN), BUY(JOHN,z), GUN(z)
# Apply GENERAL:  DEPRESSED(w),  BUY(w,z),  GUN(z)

# R2: HATE(y,y) -> DEPRESSED(y); unify DEPRESSED(JOHN) with DEPRESSED(y)
# SPECIFIC: y=JOHN (already bound), GENERAL: y=w (already bound)
# R3: POSSESS(y,c) & BUY(y,c) -> BUY(y,c); unify BUY(JOHN,OBJ1) with BUY(y,c)
specific['c'] = OBJ1
general['c'] = z

# R4: WEAPON(c) -> GUN(c); unify GUN(OBJ1) with GUN(c)
# SPECIFIC: c=OBJ1 (already), GENERAL: c=z (already)

# Final generalized goal: KILL(w,w) — correct!
goal_general = 'KILL(' + general['x'] + ',' + general['y'] + ')'
assert goal_general == 'KILL(w,w)', f"Expected KILL(w,w), got {goal_general}"

# Verify SPECIFIC substitution recovers training example
goal_specific = 'KILL(' + specific['x'] + ',' + specific['y'] + ')'
assert goal_specific == 'KILL(JOHN,JOHN)', f"Expected KILL(JOHN,JOHN), got {goal_specific}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The authors validated their algorithm on examples from the literature including STRIPS robot planning, generating physical descriptions from functional information (Winston's arch example), integration problems (Mitchell's LEX2), logic circuit design, and theorem proving in mathematical logic [s:020]. The dual-substitution technique was shown to be functionally equivalent to the corrected goal-regression method on the suicide example, producing identical generalized antecedents [s:021]. However, the method has clear boundaries. It assumes the performance element is a schema-based problem-solving system, so it cannot operate in domains without schemata [s:022]. The operationality criterion being schema-derived means the system cannot learn concepts whose operationalization requires capabilities it does not yet possess—a chicken-and-egg limitation [s:019]. Furthermore, when explanations are constructed by observing external behavior, the system must be able to "prune" the explanation to replace observed inefficiencies with known better schemata, which adds complexity [s:022]. The paper also acknowledges that explanation-based refinement (specialization) remains an open research direction with no current implementing systems [s:005].
