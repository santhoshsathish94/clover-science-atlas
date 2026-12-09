---
schema_version: '2.1'
id: W2180885055
kind: solved_problem
title: 'Explanation-Based Generalization: A Unifying View'
year: 1986
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5409f35442bd10832eeba42f8c0ad80fbc6fcd054b7e4597c37ce08a134965d7
one_sentence_insight: A single deductive proof that one example satisfies a goal can
  be regressed backward to yield a justified, operational generalization without needing
  many examples.
the_trick: The method separates three explicit inputs—goal concept, domain theory,
  and operationality criterion—so that a single domain-independent mechanism handles
  tasks that previously required bespoke algorithms. It constructs a proof tree showing
  the example satisfies the goal, then regresses the goal backward through that proof,
  unifying each conjunct with rule consequents and applying consistent substitutions
  to produce a generalized sufficient condition in operational terms.
counterfactual: Without the operationality criterion, the input goal concept definition
  itself would always be a correct output, leaving nothing to learn. Without the explicit
  separation of domain theory from the goal, the system cannot perform goal regression
  and has no valid basis for generalizing beyond the single example.
enabling_conditions:
- A domain theory strong enough to construct a complete deductive proof for the training
  example
- An operationality criterion that defines which predicates are acceptable in the
  output definition
- A goal concept expressible in terms of domain-theory rules so that backward regression
  is well-defined
- A training example concrete enough to anchor every branch of the proof tree
problem_structure:
  objects: A goal concept (predicate to learn), a training example (specific instance),
    a domain theory (set of deductive rules), and an operationality criterion (acceptability
    filter on output predicates).
  unknown: A generalized concept definition—a sufficient condition for the goal concept—expressed
    entirely in operational terms.
  constraints: The output must be a valid generalization of the single training example,
    must be a sufficient (not necessary) condition for the goal, and must satisfy
    the operationality criterion. The domain theory must be correct and complete enough
    to support proof construction.
  objective: Produce a provably correct generalization from one example by regressing
    the goal through a deductive proof tree until all leaves meet the operationality
    criterion.
  regime: Single-example, knowledge-rich regime where a complete domain theory exists
    and deductive reasoning is tractable; not a statistical or many-sample regime.
  invariants: The explanation structure (proof tree) is invariant under regression—it
    serves as a permanent justification for the learned definition. The substitutions
    applied during regression are consistent across all branches of the proof.
failed_attempts:
- approach: Similarity-based methods searching over feature spaces guided by inductive
    bias
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Similarity-based methods require many examples and search through
    concept definitions built from features common to those examples, but they cannot
    exploit domain-specific knowledge to extract valid generalizations from individual
    examples, and their heuristic focusing criteria can miss truly relevant constraints
    derivable from domain theory.
  span: s:002
- approach: ANALOGY-style causal explanation without general inference rules
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ANALOGY could construct plausible causal explanations but lacked
    general inference rules, so it could not perform goal regression and had no valid
    basis for generalizing beyond the specific example it explained.
  span: s:015
- approach: Naive constant-to-variable replacement (Mitchell, 1983)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Simply replacing constants with variables in the explanation is insufficient
    because the SAFE-TO-STACK example shows one must regress the goal concept through
    the explanation structure to compose terms from different parts of the proof,
    not just abstract away specific values.
  span: s:014
- approach: Absence of a unified mechanism separating goal, theory, and operationality
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Multiple researchers had independently proposed different explanation-based
    methods for different tasks, but no single mechanism existed that explicitly separated
    the goal concept, domain theory, and operationality criterion as independent inputs,
    preventing unification of the approach.
  span: s:021
operator_interface:
  requires:
  - A formal domain theory (axioms/rules) sufficient to construct a deductive proof
    for the given example
  - A goal concept expressible as a logical predicate over the domain theory
  - An operationality criterion defining which predicates are acceptable in the output
  produces:
  - A generalized sufficient condition for the goal concept, expressed in operational
    predicates, valid for all instances matching the regressed form
  - A proof tree serving as built-in justification for the generalization
  conflicts_with:
  - Domain theory is incomplete or incorrect (generalization is valid relative to
    theory but may be wrong relative to reality)
  - No valid proof can be constructed from the given example under the domain theory
  - Operationality criterion is too loose (output trivially equals input goal) or
    too restrictive (no valid generalization exists)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Given a single example, a goal predicate, a formal theory, and an
    acceptability criterion, construct a deductive proof that the example satisfies
    the goal, then regress the goal backward through the proof to produce a generalized
    sufficient condition expressed in acceptable terms—unifying previously disparate
    task-specific learning procedures into one domain-independent mechanism.

    '
  before_state: 'A set of heterogeneous learning tasks (structural definition, heuristic
    construction, rule extraction) each requiring bespoke algorithms, with no shared
    mechanism for generalizing from a single example using domain knowledge.

    '
  obstacle: 'Similarity-based methods require many examples and cannot exploit domain-specific
    deductive structure; earlier explanation-based methods lacked general inference
    rules (goal regression) and could not produce valid generalizations from a single
    example.

    '
  transformation: '(1) Construct a proof tree showing the example satisfies the goal
    via domain-theory rules until all leaves satisfy the operationality criterion.
    (2) Regress the goal backward through the proof tree by unifying each conjunct
    with rule consequents and applying consistent substitutions, yielding a generalized
    operational definition.

    '
  invariant_exploited: 'Deductive soundness: if the domain theory is correct and the
    proof is valid, any instance satisfying the regressed sufficient condition necessarily
    satisfies the goal—generalization correctness is guaranteed by the proof structure
    itself.

    '
  cost_paid: 'Requires a complete and correct domain theory; proof construction can
    be as expensive as theorem proving; single-example scope precludes statistical
    discovery of exceptions or noise handling.

    '
  preconditions:
  - A formal domain theory (set of inference rules) capable of proving the goal for
    the given example
  - The goal concept must be expressible as a logical predicate decomposable via the
    domain theory
  - An operationality criterion must be specified to terminate proof construction
    and define acceptable output predicates
  failure_modes:
  - Domain theory is too weak to construct a proof, making goal regression impossible
  - Domain theory contains errors, yielding a generalization valid relative to the
    theory but incorrect relative to reality
  - Operationality criterion is mis-specified (too loose yields trivial identity;
    too restrictive yields no valid output)
  - Single-example scope cannot discover exceptions, handle noisy data, or require
    statistical reasoning over distributions
sources:
- id: W2180885055
  title: 'Explanation-Based Generalization: A Unifying View'
  url: https://doi.org/10.1007/bf00116250
solves:
- P-explanation-based-generalization-a-unifying-view
uses:
- deductive_proof_tree_construction
- backward_goal_regression
- operationality_criterion_filtering
breaks_obstacle:
- similarity_search_requires_many_examples
- disparate_explanation_methods_lack_unified_mechanism
- naive_constant_to_variable_replacement_insufficient_for_generalization
depends_on: []
combines_with:
- W1922715780
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.06
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Explanation-based generalization (EBG) unifies diverse learning tasks by constructing a deductive proof that a single training example satisfies a goal concept, then regressing the goal through that proof to produce a justified, operational generalization [s:003].
- **The Trick:** The method makes three inputs explicit—the goal concept, the domain theory, and an operationality criterion—so that a single domain-independent mechanism can handle tasks previously requiring bespoke algorithms [s:021].
- **Counterfactual:** Without the operationality criterion, the input goal concept definition itself would always be a correct output, and there would be nothing to learn [s:006].

## 1. What Was the Problem?
The problem is formulating general concepts from specific training examples—a central challenge in machine learning [s:001]. Traditional methods are data-intensive: they require many examples and rely on similarity-based search over a restricted feature space guided by inductive bias [s:002]. The alternative approach, explanation-based generalization, aims to extract valid generalizations from a *single* training example by leveraging domain-specific knowledge [s:003]. The challenge is that several researchers had independently proposed different explanation-based methods for different tasks—learning structural definitions from functional ones, learning search heuristics, learning physical stacking rules—but no single mechanism unified them [s:003]. The paper's goal is to present and analyze these capabilities and introduce one mechanism that subsumes all previously described approaches [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Similarity-based methods search through concept definitions built from features common to many training examples, but they cannot exploit domain-specific knowledge to extract more from individual examples [s:002]. They also rely on heuristic focusing criteria—such as preferring simpler features—which can miss the truly relevant constraints derivable from domain theory [s:011]. On the explanation-based side, earlier systems like ANALOGY could construct plausible causal explanations but lacked general inference rules, so they could not perform goal regression and had no valid basis for generalizing [s:015]. Earlier attempts at EBG (e.g., Mitchell, 1983) assumed the explanation could always be generalized by simply replacing constants with variables, but the SAFE-TO-STACK example shows this is insufficient—one must regress the goal concept through the explanation structure to compose terms from different parts of the proof [s:014]. The bottleneck was the absence of a single, explicit mechanism that separated the goal concept, domain theory, and operationality criterion as independent inputs [s:021].

## 3. What Solution Worked
The EBG method works in two steps. **Step 1—Explanation construction:** Given a training example and a goal concept, construct a proof (explanation structure) showing how the example satisfies the goal, using the domain theory, until every branch terminates in an expression satisfying the operationality criterion [s:007][s:008]. **Step 2—Goal regression:** Regress the goal concept backward through the explanation structure, unifying each conjunct with rule consequents and applying consistent substitutions, to produce a generalized sufficient condition expressed in operational terms [s:009][s:010]. The result is a concept definition that is (a) a valid generalization of the training example, (b) a sufficient condition for the goal concept, and (c) expressed in terms satisfying the operationality criterion [s:019]. This single mechanism handles the SAFE-TO-STACK problem, the CUP problem, and the search-heuristic (LEX) problem, unifying previously disparate explanation-based methods [s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define inputs explicitly:** The learner receives four inputs—goal concept, training example, domain theory, and operationality criterion—making the method domain-independent [s:005][s:006].
2. **Construct the explanation structure:** Build a proof tree showing how the training example satisfies the goal concept, using domain-theory rules, until all leaves satisfy the operationality criterion (e.g., VOLUME, DENSITY, LESS) [s:007][s:008].
3. **Regress the goal through the explanation:** Starting from the goal concept, unify each conjunct with rule consequents, apply consistent substitutions (e.g., `{x/p1, vl*dl/wl, y/p2, 5/w2}`), and propagate bindings backward through the proof tree [s:009][s:010].
4. **Produce the generalized definition:** The regressed expression is a sufficient condition for the goal concept, stated in operational terms, and is a valid generalization of the single training example [s:019].
5. **Justify via the proof:** The explanation structure itself serves as a justification for the generalization, distinguishing EBG from similarity-based methods that offer no such proof [s:021].
6. **Training examples focus the search:** Rather than reformulating the goal concept blindly, the training example guides which transformations of the goal are worth considering, preventing wasted effort on irrelevant definitions [s:022].

## 5. Concrete Walkthrough / Core Equation
Consider a toy version of the SAFE-TO-STACK problem [d:toy_check]. We have two objects: `obj1` with volume=2 and density=0.5 (so weight=1.0), and `obj2` which is an ENDTABLE with default weight=5. The goal is to prove `SAFE_TO_STACK(obj1, obj2)`. The domain theory says: (1) `SAFE_TO_STACK(x,y) ← LIGHTER(x,y)`, (2) `LIGHTER(x,y) ← WEIGHT(x,w1) ∧ WEIGHT(y,w2) ∧ LESS(w1,w2)`, (3) `WEIGHT(p,v,d) ← VOLUME(p,v) ∧ DENSITY(p,d)`, (4) `WEIGHT(p,5) ← ISA(p,ENDTABLE)`. Goal regression replaces constants with variables: regressing through rule (1) gives `LIGHTER(x,y)`, through rule (2) gives `WEIGHT(x,w1) ∧ WEIGHT(y,w2) ∧ LESS(w1,w2)`, through rule (3) gives `VOLUME(x,v1) ∧ DENSITY(x,d1)`, and through rule (4) gives `ISA(y,ENDTABLE)`. The final regressed definition is: `VOLUME(x,v1) ∧ DENSITY(x,d1) ∧ ISA(y,ENDTABLE) ∧ LESS(v1*d1, 5)`.

```python
# [d:toy_check]
# Toy SAFE-TO-STACK goal regression verification [d:toy_check]
# Domain theory: WEIGHT = VOLUME * DENSITY; ENDTABLE default weight = 5
# Training example: obj1 has volume=2, density=0.5; obj2 is ENDTABLE

volume_obj1 = 2
density_obj1 = 0.5
weight_obj1 = volume_obj1 * density_obj1  # rule: WEIGHT(p,v,d) <- VOLUME*DENSITY
weight_obj2 = 5  # rule: WEIGHT(p,5) <- ISA(p,ENDTABLE)

# Check LIGHTER condition via regression
lighter = weight_obj1 < weight_obj2  # LESS(w1, w2)
safe_to_stack = lighter  # rule: SAFE_TO_STACK(x,y) <- LIGHTER(x,y)

# Regressed definition: VOLUME(x,v1) & DENSITY(x,d1) & ISA(y,ENDTABLE) & LESS(v1*d1, 5)
regressed_check = (volume_obj1 * density_obj1) < 5

assert weight_obj1 == 1.0, "Weight of obj1 should be 1.0"
assert safe_to_stack == True, "obj1 should be safe to stack on obj2"
assert regressed_check == True, "Regressed condition v1*d1 < 5 should hold"
assert regressed_check == safe_to_stack, "Regressed form must match original proof"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The EBG method produces generalizations that are **provably correct** (sufficient conditions) because they are derived by deductive regression through a valid proof [s:019]. The explanation structure itself serves as a built-in justification, which similarity-based methods lack [s:021]. However, the method has clear limitations. First, it requires a **domain theory** strong enough to construct a proof; when the theory is weak (as in the ANALOGY/CUP case), the system cannot perform goal regression and must generalize implicitly without valid justification [s:015]. Second, constructing the explanation may involve the full complexity of **theorem proving**, which can be computationally expensive [s:007]. Third, the method generalizes from a **single example**, so it cannot discover exceptions or handle noisy/incomplete domain theories that require statistical reasoning over many examples [s:001]. Fourth, the operationality criterion must be carefully specified—if it is too loose, the output is trivially the input goal; if too restrictive, no valid generalization may exist [s:006]. Finally, the method assumes the domain theory is **correct**; if the theory contains errors, the resulting generalization will be valid relative to the theory but potentially wrong relative to reality [s:019].
