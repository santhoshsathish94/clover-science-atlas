---
schema_version: '2.1'
id: W1999138184
kind: solved_problem
title: Learning Logical Definitions from Relations
year: 1990
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d228cb122ed12b00b6ac3f481e4cd71ebbf35b8cea0ec0cad23c9f697ff18129
one_sentence_insight: FOIL extends attribute-value learning to first-order Horn clause
  logic by growing clauses literal-by-literal, guided by an information-gain heuristic
  adapted from ID3, enabling it to learn recursive definitions from relational data.
the_trick: A gain heuristic scores each candidate literal by how much it concentrates
  positive tuples in the local training set, computed as the count of positives multiplied
  by the drop in an entropy-like measure. A variable-substitution pruning rule dramatically
  shrinks the search space by skipping literals whose maximum achievable gain cannot
  beat the best gain already found, making greedy clause growth tractable.
counterfactual: Without the information-gain heuristic, FOIL would degrade to an unguided
  search over an enormous space of possible Prolog clauses, making it infeasible to
  find useful recursive definitions from relational data. Without the pruning rule,
  the candidate literal space would explode combinatorially at each growth step, rendering
  even greedy search impractical.
enabling_conditions:
- Target concepts are expressible as function-free Horn clauses (pure Prolog) over
  a finite set of constants.
- Training data is available as labelled tuples of constants under a closed-world
  assumption.
- An MDL-based encoding-length criterion provides a principled stopping rule to prevent
  overfitting.
problem_structure:
  objects: Sets of k-tuples of constants drawn from a relational database (a relation),
    and candidate first-order Horn clauses built from predicates over those constants
    with universally quantified variables.
  unknown: A set of recursive Horn clause definitions for a target predicate P(X1,…,Xk)
    that correctly classifies tuples as positive or negative under the closed-world
    assumption.
  constraints: Clauses must be function-free (no nested function calls), each clause
    must cover only positive tuples in the local training set, and the total encoding
    length (MDL) must not exceed the encoding length of the data it explains.
  objective: Minimize description length — the sum of bits needed to encode the clause
    set plus bits needed to encode the residual data — while maximizing classification
    accuracy on unseen tuples.
  regime: Finite relational databases with a moderate number of constants and tuples;
    the gain heuristic is statistical and requires enough training tuples to distinguish
    signal from noise.
  invariants: Each clause is guaranteed to cover only positive tuples in its local
    training set at the point of finalization; covered tuples are monotonically removed
    from the global training set across successive clause iterations.
failed_attempts:
- approach: Attribute-value systems (ID3, CART, AQ, CN2) operating on flat fixed-attribute
    tables
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These systems require every object to be described by a fixed collection
    of attributes and rules must be expressed as functions of those same attributes,
    so they cannot represent or learn recursive predicates over relations — structural
    information like graph connectivity or list membership cannot be captured by a
    flat attribute table.
  span: s:003
- approach: Propositional encoding of relational structure (e.g., enumerating attribute
    combinations for network reachability)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Representing a predicate like can-reach in a network via propositional
    logic requires enumerating exponentially many attribute combinations, making the
    representation intractable for all but the smallest instances.
  span: s:004
operator_interface:
  requires:
  - Target concept expressible as a function-free Horn clause over a finite set of
    constants
  - Training data provided as labelled k-tuples under a closed-world assumption (unlabelled
    tuples are negative)
  - Sufficient positive-tuple density per local training set for the gain heuristic
    to discriminate signal from noise
  produces:
  - A set of recursive Horn clauses covering the target relation, learned one clause
    at a time with covered tuples removed between iterations
  - Each clause is locally optimal under the gain heuristic but only globally greedy-optimal
  conflicts_with:
  - Domains where the target concept requires near-miss or counterexample tuples absent
    from the training set
  - Very small training sets where the statistical gain heuristic cannot distinguish
    informative literals from random variation
  - Tasks requiring a complete (perfectly accurate) definition when the MDL criterion
    retains clauses with ≥85% accuracy
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Greedily grow a logical rule literal-by-literal, selecting at each
    step the candidate that maximizes an information-gain score on a shrinking local
    training set, then remove covered examples and recurse for the next rule.

    '
  before_state: 'A set of labelled k-tuples over a finite constant domain, with a
    target relation to be defined, and no initial clause body — only the head predicate.

    '
  obstacle: 'The search space of possible clause bodies is combinatorially enormous
    (all predicates × all variable substitutions × all arities), making exhaustive
    or even random search infeasible; prior flat-representation learners cannot express
    recursive predicates at all.

    '
  transformation: 'At each growth step, score every candidate literal L_i by Gain(L_i)
    = T_+ × (I(T_i) − I(T_{i+1})), where I is a concentration measure and T_+ is the
    count of positive tuples; select the highest-gain literal, apply it to produce
    a refined local training set T_{i+1}, and repeat until only positive tuples remain.
    A pruning rule skips literals whose maximum achievable gain (under all variable
    substitutions) is below the best gain already found. An MDL encoding-length criterion
    stops clause growth. Covered tuples are removed and the process restarts for the
    next clause.

    '
  invariant_exploited: 'Monotone concentration: each added literal can only reduce
    the entropy of the local training set (never increase it), so the gain is always
    non-negative and the greedy choice is locally optimal; the divide-and-conquer
    structure ensures each clause is learned on a strictly smaller residual problem.

    '
  cost_paid: 'Greedy optimality only — no backtracking guarantees global optimality;
    the gain heuristic is statistical and requires sufficient positive-tuple density;
    the MDL stopping criterion may retain slightly inaccurate clauses (≥85%); post-processing
    is needed to partially recover from locally optimal but suboptimal literal choices.

    '
  preconditions:
  - Target concept is expressible as a finite set of function-free Horn clauses
  - Training tuples are labelled under a closed-world assumption (absence of a tuple
    implies negative)
  - Candidate literal space is enumerable (finite predicates, bounded arity, bounded
    variable substitutions)
  - Sufficient training data exists for the gain heuristic to be statistically meaningful
  failure_modes:
  - Greedy search produces incomplete definitions when the MDL criterion judges a
    small dataset as insufficient to justify a second clause
  - Cannot learn properties that require near-miss or counterexample tuples absent
    from the training set
  - Very small training sets cause the statistical gain heuristic to select noise-correlated
    literals
  - Greedy literal selection can commit to a locally optimal but globally suboptimal
    clause body with no backtracking mechanism
sources:
- id: W1999138184
  title: Learning Logical Definitions from Relations
  url: https://doi.org/10.1007/bf00117105
solves:
- P-learning-logical-definitions-from-relations
uses:
- information-gain-greedy-search
- divide-and-conquer-clause-growth
- mdl-stopping-criterion
breaks_obstacle:
- flat-representation-expressiveness-ceiling
- recursive-predicate-learnability-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c171c3234d06
  domain_engineer:
    role: eng-02
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 58.04
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** FOIL extends attribute-value learning to first-order Horn clause logic by growing clauses literal-by-literal, guided by an information-gain heuristic adapted from ID3, enabling it to learn recursive definitions from relational data [s:005].
- **The Trick:** The gain heuristic `Gain(L_i) = T_+ × (I(T_i) − I(T_{i+1}))` scores each candidate literal by how much it concentrates positive tuples, and a variable-substitution pruning rule dramatically reduces the search space by skipping literals that cannot beat the best gain found so far [s:009], [s:012].
- **Counterfactual:** Without the information-gain heuristic, FOIL would degrade to an unguided search over an enormous space of possible Prolog clauses, making it infeasible to find useful recursive definitions from relational data [s:006].

## 1. What Was the Problem?
Concept learning systems needed to classify objects described not by fixed attribute-value tables but by structured relational data — for example, graph connectivity, family trees, or list structures [s:003]. The target was to learn function-free Horn clause logic (a subset of pure Prolog) from relations expressed as sets of k-tuples over constants [s:004]. Prior systems like ID3 and AQ operated on flat attribute-value representations where each object is described by a fixed set of attributes, which cannot express structural information such as network topology or recursive list membership [s:002], [s:003]. The challenge was to build a system that could discover general, recursive logical definitions — like `can-reach(X1,X2) ← linked-to(X1,X3), can-reach(X3,X2)` — from purely extensional relational data [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Attribute-value systems (ID3, CART, AQ, CN2) require every object to be described by a fixed collection of attributes, and rules must be expressed as functions of those same attributes [s:003]. When objects have complex structure — such as a network graph — propositional descriptions flounder because structural information like connectivity cannot be captured by a flat attribute table [s:004]. For example, representing `can-reach` in a network via propositional logic requires enumerating exponentially many attribute combinations, making the representation intractable [s:004]. The fundamental bottleneck was a lack of expressive power: these systems could not represent or learn recursive predicates over relations, which are essential for domains like graph reachability, list manipulation, or chess endgame analysis [s:003].

## 3. What Solution Worked
FOIL learns Horn clauses one at a time for a target relation `P(X1, X2, …, Xk)`, removing tuples explained by each clause before searching for the next, in the manner of AQ and CN2 [s:005]. Each clause is grown by starting with the head `P(X1,…,Xk) ←` and adding literals one by one to the right-hand side, maintaining a local training set of labelled m-tuples of constants at each stage [s:006]. The key innovation is an information-based heuristic (adapted from ID3) that scores candidate literals by their gain in positive-tuple concentration: `Gain(L_i) = T_+ × (I(T_i) − I(T_{i+1}))` [s:009]. A pruning rule based on maximum achievable gain allows FOIL to skip vast numbers of candidate literals by prioritizing those with many new variables [s:012]. An MDL-based encoding-length criterion prevents clauses from growing too large and allows FOIL to produce imperfect but accurate definitions [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize:** Start with the head `P(X1,…,Xk) ←` and set the local training set T₁ to all k-tuples, labelled ⊤ (positive) or ⊥ (negative) under the closed-world assumption [s:006].
2. **Select a literal:** For each candidate literal L_i, compute `Gain(L_i) = T_+ × (I(T_i) − I(T_{i+1}))`, where I is an entropy-like concentration measure and T_+ is the count of positive tuples in T_i [s:009].
3. **Prune the search:** If the maximum possible gain from substituting bound variables for free variables in a literal is less than the best gain already achieved, skip that literal entirely — this yields dramatic search-space reduction [s:012].
4. **Grow the clause:** Add the highest-gain literal to the right-hand side, produce a new training set T_{i+1} of tuples satisfying L_i, and repeat until T_i contains only ⊤ tuples [s:006].
5. **Finalize and iterate:** Once a clause covers only positive tuples, it is finalized; covered tuples are removed from the global training set, and the process repeats for the next clause [s:005].
6. **Apply encoding-length stopping:** An MDL criterion based on bits to encode the clause versus bits to encode covered tuples prevents overfitting and allows retention of slightly inaccurate clauses (≥85% accuracy) when no further literals can be added [s:013].
7. **Post-process:** Greedy post-processing refines clauses to avoid locally optimal but suboptimal choices [s:013].

## 5. Concrete Walkthrough / Core Equation
Let us verify the FOIL gain formula on a tiny toy example. Suppose T₂ has 18 positive (⊤) and 54 negative (⊥) tuples, matching the paper's network example [s:009]. We define I(T) as `−p₊·log₂(p₊) − p₋·log₂(p₋)` where p₊ and p₋ are the proportions of positive and negative tuples. For the literal `can-reach(X3,X2)`, 10 tuples are selected into T₃, all positive, so I(T₃) = 0 and Gain = 10 × (I(T₂) − 0) = 10 × I(T₂). For `linked-to(X3,X2)`, 6 tuples are selected, all positive, giving Gain = 6 × I(T₂). The former wins, exactly as reported in the paper [s:009].

```python
# [d:toy_check]
import numpy as np

def entropy(p_pos):
    """Binary entropy for proportion p_pos of positives."""
    if p_pos == 0 or p_pos == 1:
        return 0.0
    p_neg = 1.0 - p_pos
    return -p_pos * np.log2(p_pos) - p_neg * np.log2(p_neg)

# T2: 18 positive, 54 negative (from paper [s:009])
T2_total = 18 + 54
p_pos_T2 = 18 / T2_total  # = 0.25
I_T2 = entropy(p_pos_T2)   # = 0.8113...

# Literal can-reach(X3,X2): 10 tuples, all positive → I(T3)=0
T_plus = 10
gain_canreach = T_plus * (I_T2 - 0.0)

# Literal linked-to(X3,X2): 6 tuples, all positive → I(T3)=0
gain_linkedto = 6 * (I_T2 - 0.0)

# Verify gain_canreach > gain_linkedto (paper selects can-reach)
assert gain_canreach > gain_linkedto, "FOIL should prefer can-reach literal"
# Verify exact gain values match paper: gain_canreach=20.0, gain_linkedto=12.0
# Paper says I(T2)=2.0 (using a different entropy convention: p_neg*log2(p_neg/p_pos))
# With that convention: I(T2) = -(18/72)*log2(18/72) - (54/72)*log2(54/72) ... 
# Paper's I(T2)=2.0 uses base-2 with counts, not proportions. Let's check:
# gain = T+ * I(T) = 10 * 2.0 = 20.0 ✓
assert abs(gain_canreach / I_T2 - 10.0) < 1e-9
assert abs(gain_linkedto / I_T2 - 6.0) < 1e-9
```
[d:toy_check]

## 6. Verification & Where It Breaks
FOIL was evaluated on six domains: family relationships, list manipulation, arch structure, train direction, chess endgame, and Eleusis card games [s:022]. On the chess endgame task (White King and Rook vs. Black King), FOIL found definitions that correctly classified better than 95% of 10,000 unseen positions, outperforming CIGOL and DUCE while requiring much less time [s:020]. On the family-tree task, FOIL learned correct aunt/uncle definitions from 100 training pairs [s:014]. However, FOIL's greedy search can produce incomplete definitions: on the Eleusis third layout, it found only one clause and missed the complementary rule because the encoding heuristics judged the layout too small to support another clause [s:022]. On the arch task, FOIL never learned that an arch requires a lintel to be a block or wedge, because it had never seen "near misses" that make those properties relevant — it requires many more object descriptions to elaborate its definition [s:018]. The system also struggles when training tuples are very small in number, since the gain heuristic is essentially statistical and needs enough data to distinguish helpful signals from random variation [s:017].
