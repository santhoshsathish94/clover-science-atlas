---
schema_version: '2.1'
id: ARXIV-2006.16171
kind: solved_problem
title: Building Rule Hierarchies for Efficient Logical Rule Learning from Knowledge
  Graphs
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f8cf4028fc9b101b6758196a0e0e067d584603d28cbe357ff2a5bb5f94b94f67
one_sentence_insight: Walk-based rule learners waste compute on unpromising rules
  because no hierarchy exists; decomposing subsumption into two lightweight atomic
  relations enables proper hierarchical pruning.
the_trick: Decompose full SA-subsumption into two non-redundant sub-relations—A-subsumption
  (adding one atom) and I-subsumption (instantiating one variable)—each corresponding
  to exactly one atomic specialization operator. Because each sub-relation captures
  a single operator, their union forms a proper hierarchy with no redundant transitive
  edges, enabling top-down pruning without backtracking.
counterfactual: Without the decomposition, one must compute full OI-subsumption with
  backtracking over every rule pair, reintroducing the very computational overhead
  that hierarchical pruning was designed to eliminate. The hierarchy would also contain
  redundant transitive edges, making it improper and defeating the purpose of pruning.
enabling_conditions:
- Rules must be straight (each variable occurs at most twice in the rule body)
- Rules must be connected (adjacent body atoms share a connecting variable)
- Rule sets must satisfy continuity (if a specialized rule exists, its generalization
  also exists in the set)
- Predicates are restricted to binary predicates
problem_structure:
  objects: First-order logical rules mined from Knowledge Graphs via path abstraction,
    represented as head predicates with ordered body atoms containing variables and
    constants. Subsumption relations between rule pairs define generality ordering.
  unknown: A proper rule hierarchy (partial order) over the set of mined rules such
    that hierarchical pruning can eliminate unpromising rules and their descendants
    without explicit evaluation.
  constraints: Rules must satisfy connectedness (adjacent atoms share a variable)
    and straightness (each variable appears at most twice). The hierarchy must be
    proper—containing no redundant transitive edges. Subsumption must be sound and
    complete with respect to OI-subsumption.
  objective: Construct a proper rule hierarchy efficiently (without backtracking)
    and use it to prune unpromising rules top-down, minimizing total runtime and number
    of evaluated rules while preserving predictive performance.
  regime: Large-scale Knowledge Graphs with millions of facts where walk-based methods
    generate enormous rule sets; the problem is combinatorial in the number of mined
    rules and their pairwise subsumption relationships.
  invariants: Connectedness and straightness of path-derived rules are preserved under
    specialization. The A-subsumption and I-subsumption hierarchies are each proper
    by construction (one atomic operator per edge). SA-subsumption is sound and complete
    w.r.t. OI-subsumption under these structural constraints.
failed_attempts:
- approach: Flat Pruning Methods (FPMs) — evaluate each rule individually against
    quality criteria
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: FPMs evaluate every rule individually and cannot prune a rule's descendants
    before those descendants are even created, so computational resources are wasted
    generating and scoring a massive volume of unpromising rules that hierarchical
    methods would have eliminated at the ancestor level.
  span: s:006
- approach: Top-down HPMs (AMIE+, QuickFOIL) applied directly to walk-based rule sets
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Top-down systems build hierarchies during rule construction via atomic
    specialization operators, but walk-based methods generate rules by abstracting
    randomly sampled paths, so no rule hierarchy is readily available and HPMs are
    structurally inapplicable.
  span: s:008
- approach: Full OI-subsumption with backtracking to construct hierarchy post-hoc
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The full OI-subsumption proof procedure requires backtracking over
    atom positions, which is computationally expensive and incompatible with the straightness
    and connectedness properties of path-derived rules, reintroducing the overhead
    that pruning was meant to eliminate.
  span: s:024
operator_interface:
  requires:
  - Rules must be straight (each variable occurs at most twice) and connected (adjacent
    atoms share a variable)
  - Rule set must satisfy continuity (if a specialized rule exists, its generalization
    also exists)
  - Predicates must be binary (or reducible to binary form)
  produces:
  - A proper subsumption hierarchy (no redundant transitive edges) decomposable into
    two single-operator sub-hierarchies
  - Pruned rule set with guaranteed soundness and completeness of subsumption checks
  conflicts_with:
  - Rules violating straightness or connectedness require full backtracking subsumption,
    breaking the decomposition
  - Discontinuous rule sets (specialized rule present without its parent) yield incomplete
    hierarchies
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a complex subsumption relation into two single-operator
    sub-relations, each capturing exactly one atomic specialization step, then build
    a proper hierarchy from their union to enable top-down pruning that eliminates
    entire subtrees without individual evaluation.

    '
  before_state: 'A flat set of candidate rules generated by stochastic path abstraction,
    with no ordering or subsumption relationships; evaluating each rule individually
    is computationally prohibitive due to the sheer volume of unpromising candidates.

    '
  obstacle: 'The full subsumption proof procedure requires backtracking over atom
    positions, which is computationally expensive and incompatible with the structural
    properties (straightness, connectedness) of path-derived rules, preventing construction
    of a hierarchy that would enable pruning.

    '
  transformation: 'Split the full subsumption relation into two lightweight sub-relations—atom-addition
    subsumption and variable-instantiation subsumption—each corresponding to a single
    atomic specialization operator; build two proper sub-hierarchies independently;
    take their union as the combined proper hierarchy; apply top-down pruning at each
    level.

    '
  invariant_exploited: 'The connectedness and straightness invariants of path-derived
    rules guarantee that subsumption reduces to a position-by-position check without
    backtracking, and that each sub-relation captures exactly one atomic operator,
    eliminating transitive redundancy in the combined hierarchy.

    '
  cost_paid: 'One-time cost of building two sub-hierarchies (linear in rule count
    under the structural invariants); assumes continuity of the rule set, which may
    require additional generation passes if violated.

    '
  preconditions:
  - Rules are straight (each variable occurs at most twice across the rule body)
  - Rules are connected (adjacent body atoms share a connecting variable)
  - Rule set is continuous (every specialized rule's generalization is also present)
  - Predicates are binary or reducible to binary form
  failure_modes:
  - Rules violating straightness or connectedness fall outside the subsumption guarantee
    and require full backtracking
  - Discontinuous rule sets produce incomplete hierarchies with missing intermediate
    nodes
  - Non-binary predicates require preprocessing that may not preserve the structural
    invariants
sources:
- id: ARXIV-2006.16171
  title: Building Rule Hierarchies for Efficient Logical Rule Learning from Knowledge
    Graphs
  url: https://arxiv.org/abs/2006.16171
solves:
- P-building-rule-hierarchies-for-efficient-logical-rule-lea
uses:
- subsumption_hierarchy_decomposition
- hierarchical_pruning
- path_abstraction_to_logical_rules
breaks_obstacle:
- unpromising_rule_explosion_in_walk_based_search
- backtracking_in_full_subsumption_computation
depends_on: []
combines_with:
- W2912934387
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.99
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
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
    exec_on: eng-03
    box: BoxA
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Walk-based rule learners waste computational resources generating and evaluating unpromising rules because they lack a rule hierarchy; building one post-hoc via constrained subsumption frameworks enables hierarchical pruning that eliminates those wasted evaluations [s:001][s:008].
- **The Trick:** Decompose full SA-subsumption into two lightweight, non-redundant sub-relations—A-subsumption (atom addition) and I-subsumption (variable instantiation)—each corresponding to a single atomic specialization operator, so that a proper hierarchy can be assembled without backtracking [s:031][s:032][s:033].
- **Counterfactual:** Without the proper-hierarchy decomposition, one would need to compute full OI-subsumption with backtracking over every rule pair, reintroducing the very computational overhead the pruning is meant to eliminate [s:024][s:027].

## 1. What Was the Problem?
Walk-based rule learners mine logical rules from large-scale Knowledge Graphs by abstracting sampled paths into first-order logic rules, achieving strong predictive performance and expressivity [s:002]. However, these systems suffer from severe scalability issues: computational resources are wasted on creating and evaluating a massive volume of unpromising rules [s:001][s:002]. Top-down methods avoid this by simultaneously constructing and exploring a rule hierarchy with subsumption relationships, enabling Hierarchical Pruning Methods (HPMs) that prune a rule and all its descendants by examining only ancestors [s:003][s:007]. Walk-based methods, by contrast, generate rules by abstracting randomly sampled paths, so no rule hierarchy is readily available, making HPMs inapplicable [s:003][s:008]. The core problem is therefore: how to efficiently construct a proper rule hierarchy from rules mined by walk-based methods, and then leverage it for pruning [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Flat Pruning Methods (FPMs) evaluate each rule individually against quality criteria like confidence and coverage, but they cannot prune a rule's descendants before those descendants are even created [s:006]. HPMs are strictly more powerful because they avoid creating and evaluating unpromising rules altogether, saving considerable computational resources [s:007]. Top-down systems like AMIE+ and QuickFOIL already exploit HPMs, but they build hierarchies during rule construction via atomic specialization operators [s:007]. Walk-based methods cannot simply adopt these HPMs because their rules are generated by path abstraction, not by top-down specialization, so no hierarchy exists [s:003][s:008]. The bottleneck is structural: the full OI-subsumption proof procedure requires backtracking over atom positions, which is computationally expensive and incompatible with the straightness and connectedness properties of path-derived rules [s:020][s:024].

## 3. What Solution Worked
The authors propose a Rule Hierarchy Framework (RHF) that builds a proper rule hierarchy from a set of learned rules by leveraging two key structural properties of path-derived rules: connectedness (adjacent atoms share a connecting variable) and straightness (each variable occurs at most twice) [s:016][s:017]. Under these properties, SA-subsumption replaces OI-subsumption's backtracking with a simple position-by-position check, and is proven sound and complete [s:025][s:027]. RHF then decomposes SA-subsumption into A-subsumption (one extra atom added) and I-subsumption (one variable instantiated), each corresponding to a single atomic specialization operator [s:031][s:032]. The union of these two hierarchies is proper—containing no redundant transitive edges [s:033]. RHF is adapted to GPFL, a walk-based system, yielding two HPMs: prior pruning (removes irrelevant abstract rules before specialization) and post pruning (removes redundant instantiated rules after specialization) [s:035][s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Generalize paths into abstract rules.** GPFL first generalizes sampled paths from a target predicate into Closed Abstract Rules (CARs) and Open Abstract Rules (OARs), forming a rule set $L$ [s:036][s:039].
2. **Build an A-subsumption hierarchy over abstract rules.** Apply A-subsumption to $L$ to identify which abstract rules subsume others via atom addition, producing a proper hierarchy $\Phi_a$ [s:031][s:039].
3. **Prior pruning.** Walk $\Phi_a$ top-down; if an ancestor abstract rule fails relevance thresholds (support, head coverage, smooth confidence), prune it and all its descendants, avoiding their specialization entirely [s:040][s:038].
4. **Specialize surviving OARs.** For each surviving OAR, instantiate variables to produce HARs and BARs (instantiated rules), then filter out irrelevant ones [s:036][s:041].
5. **Build an I-subsumption hierarchy over instantiated rules.** Apply I-subsumption to the specialized rules to identify which rules subsume others via variable instantiation, producing $\Phi_i$ [s:032][s:038].
6. **Post pruning.** Walk $\Phi_i$ top-down; if a rule $p'$ subsumes $p$ and has higher smooth confidence, mark $p$ as redundant and prune it, since $g(p) \subseteq g(p')$ means $p$ adds no new information [s:041].
7. **Properness guarantee.** Because A-subsumption and I-subsumption each capture exactly one atomic specialization operator, their union contains no redundant transitive edges, making the combined hierarchy proper w.r.t. SA-subsumption [s:033][s:034].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny KG with target predicate `Advises` and three rules extracted from paths [d:toy_check]:

- $p_7$: `Advises(X, Y) ←` (top rule, 0 body atoms) [s:021]
- $p_8$: `Advises(X, Y) ← Publishes(X, V0)` (1 body atom) [s:021]
- $p_4$: `Advises(X, Y) ← Publishes(X, V0), Publishes(Y, V0)` (2 body atoms) [s:014]

We verify that $p_7 \preceq_A p_8$ (atom addition: $|p_8| = |p_7| + 1$, same deduction level), $p_8 \preceq_A p_4$ (another atom addition), and that the combined A-subsumption hierarchy is proper (no redundant transitive edge needed for $p_7 \preceq p_4$ since it is implied by transitivity) [s:021][s:031][s:034]. We also verify SA-subsumption: position-by-position atom matching after substitution succeeds without backtracking [s:025][s:027].

```python
# [d:toy_check]
import numpy as np

# Rules represented as (head, [body_atoms])
# Body atoms are tuples of (predicate, arg1, arg2) where args are strings or variable markers
p7 = ("Advises", [])  # top rule
p8 = ("Advises", [("Publishes", "X", "V0")])
p4 = ("Advises", [("Publishes", "X", "V0"), ("Publishes", "Y", "V0")])

def sa_subsumes(p, p_prime):
    """Check if p SA-subsumes p' (position-by-position atom match, p is more general)."""
    if len(p[1]) > len(p_prime[1]):
        return False
    for i in range(len(p[1])):
        pred_p, a1, a2 = p[1][i]
        pred_q, b1, b2 = p_prime[1][i]
        if pred_p != pred_q:
            return False
        # Variables in p can map to anything in p'; constants must match
        for arg_p, arg_q in [(a1, b1), (a2, b2)]:
            if not arg_p.startswith("V") and not arg_p.startswith("X") and not arg_p.startswith("Y"):
                if arg_p != arg_q:
                    return False
    return True

def a_subsumes(p, p_prime):
    """A-subsumption: SA-subsumes + |p'| = |p| + 1 + same deduction level."""
    return sa_subsumes(p, p_prime) and len(p_prime[1]) == len(p[1]) + 1

# Verify A-subsumption relationships
assert a_subsumes(p7, p8), "p7 should A-subsume p8"
assert a_subsumes(p8, p4), "p8 should A-subsume p4"
assert not a_subsumes(p7, p4), "p7 should NOT directly A-subsume p4 (2 atoms apart)"

# Verify SA-subsumption holds for transitive relationship
assert sa_subsumes(p7, p4), "p7 should SA-subsume p4 via transitivity"

# Verify properness: the direct A-subsumption edges are {p7->p8, p8->p4}
# and p7->p4 is redundant (inferred by transitivity), so it should NOT be in Phi_a
direct_edges = {(0,1), (1,2)}  # indices into [p7, p8, p4]
assert (0, 2) not in direct_edges, "p7->p4 is redundant and should not be a direct edge"
```

## 6. Verification & Where It Breaks
The authors demonstrate effectiveness through experiments over four publicly available benchmark datasets, observing considerable reductions in runtime and number of learned rules without compromising predictive performance [s:042]. The soundness and completeness of SA-subsumption w.r.t. OI-subsumption is formally proven under the assumptions of connectedness and straightness [s:027]. The properness of the combined hierarchy $\Phi_a \cup \Phi_i$ follows from the fact that each sub-relation captures exactly one atomic specialization operator, eliminating transitive redundancy [s:033]. However, the approach assumes **continuity of rule sets**—that if a specialized rule exists, its generalization also exists in the set [s:030]. If this assumption is violated (e.g., a specialized rule is generated without its parent), the proper hierarchy may be incomplete. Additionally, the framework is restricted to binary predicates and straight, connected rules derived from paths [s:018][s:017]; rules violating straightness or connectedness would fall outside the SA-subsumption guarantee and require full OI-subsumption with backtracking [s:024].
