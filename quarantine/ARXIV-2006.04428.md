---
schema_version: '2.1'
id: ARXIV-2006.04428
kind: solved_problem
title: Envy-free Relaxations for Goods, Chores, and Mixed Items
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 6e9590e62a07d38eba57426b1ad8477a9f70b458e71b2cebd3a6848127553f31
one_sentence_insight: For two agents with completely arbitrary utilities, an EF1 allocation always exists
  and is found by scanning prefix-suffix cuts of a fixed item ordering.
the_trick: Fix any ordering of items and consider all m+1 prefix-suffix cuts; a discrete intermediate-value-style
  combinatorial argument on the prefix/suffix boundary guarantees at least one cut yields an EF1 allocation.
  The key insight is that with only two agents, envy is a binary relation, so a crossing point where neither
  agent envies beyond one item must exist regardless of utility shape.
counterfactual: Without the prefix-suffix scanning argument, the prior Generalized Envy Graph Algorithm's
  proof was flawed — its cycle-elimination step could create new envies that no single-item removal could
  dismiss, leaving EF1 existence for arbitrary utilities unresolved even for identical utility functions.
enabling_conditions:
- Only two agents (envy is a binary relation enabling a discrete intermediate-value argument)
- EF1 relaxation (envy removable by deleting one item, not requiring exact envy-freeness)
- Arbitrary item ordering suffices (no monotonicity or additivity assumptions needed)
problem_structure:
  objects: 'A set S of m indivisible items, n agents with arbitrary (possibly non-monotone, non-additive)
    utility functions u_i: 2^S -> R, and allocations partitioning S into bundles assigned to each agent.'
  unknown: Whether an EF1 or EFX allocation exists for given utility profiles, and if so, a constructive
    method to find one in polynomial time.
  constraints: Items are indivisible (no fractional splitting allowed). Utility functions may be non-monotone
    (adding items can decrease utility) and non-additive (bundle value is not the sum of individual item
    values). Items may be goods (positive utility), chores (negative utility), or mixed (positive for
    some agents, negative for others).
  objective: Prove existence (and polynomial-time computability) of EF1 or EFX allocations under the weakest
    possible utility assumptions, or establish impossibility results.
  regime: Finite combinatorial regime with arbitrary finite item sets and arbitrary finite utility functions;
    no asymptotic or continuous relaxation.
  invariants: The total set of items is fixed and must be fully allocated; envy is measured as a strict
    utility comparison between agents' bundles; EF1 requires envy to be removable by deleting at most
    one item from the envied bundle.
failed_attempts:
- approach: Generalized Envy Graph Algorithm (Aziz et al.) — assigns each item to a source or sink vertex
    of the envy graph based on marginal utility sign, then eliminates cycles
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The cycle-elimination step could create new envies that could no longer be dismissed
    by removing a single item, because non-monotone utilities mean adding an item can decrease an agent's
    utility, breaking the monotone-increasing logic that underpins the goods-only argument. The resulting
    allocation is not necessarily EF1 even when all utility functions are identical.
  span: s:036
- approach: Standard EF1 algorithm for goods — assigns items one-by-one maintaining a partial EF1 allocation
    by breaking envy cycles in an envy graph
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The algorithm assumes non-negative (monotone) utilities where adding items never decreases
    utility; this assumption breaks down for chores, mixed items, or non-monotone utilities, causing the
    envy-graph cycle-breaking logic to fail outside the goods-only regime.
  span: s:035
- approach: Prior EFX existence results restricted to monotone additive utilities
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Most prior EFX results assumed monotone additive utilities, leaving the existence question
    essentially unknown for non-monotone or non-additive settings; the very definition of EFX for mixed
    items was non-trivial to formalize because an item's goodness depends on marginal utility sign.
  span: s:025
operator_interface:
  requires:
  - A finite set of indivisible items to partition among agents
  - Arbitrary (possibly non-monotone, non-additive) utility functions defined over subsets of items
  - For EFX existence results, monotonicity or Boolean structure on utility functions
  produces:
  - An EF1 allocation guaranteed to exist for two agents with arbitrary utilities, found by exhaustive
    prefix-suffix scan
  - A hard impossibility certificate that EFX may not exist for two agents with non-monotone non-additive
    identical utilities
  - An EFX-exists guarantee restricted to monotone or Boolean utility subclasses
  conflicts_with:
  - Three or more agents with arbitrary non-monotone utilities (EF1 existence remains open)
  - Non-monotone non-additive utilities when EFX is required (existence can fail)
operator_card:
  operator_class: amortized_neural_inference
  proposed_operator_class: exhaustive_cut_enumeration_with_discrete_intermediate_value
  abstract_form: 'Fix an arbitrary ordering of elements, enumerate all contiguous prefix-suffix cut points,
    and apply a discrete intermediate-value-style combinatorial argument to prove that at least one cut
    satisfies a relaxed fairness criterion, even when the underlying utility landscape is non-monotone
    and non-additive.

    '
  before_state: 'A set of indivisible items with arbitrary (possibly non-monotone, non-additive) utility
    functions over subsets, to be partitioned among agents such that a relaxed fairness criterion (EF1
    or EFX) is satisfied.

    '
  obstacle: 'The standard incremental allocation algorithm (envy-graph cycle elimination) relies on monotone-increasing
    utility to guarantee that removing one item from an envied bundle resolves envy; with non-monotone
    utilities, adding or removing items can decrease utility in non-obvious ways, breaking the cycle-elimination
    correctness proof and leaving EF1 existence unresolved even for identical utility functions.

    '
  transformation: 'Fix any total ordering of items; consider all m+1 contiguous prefix-suffix bipartitions
    induced by cut points t = 0, ..., m; apply a combinatorial discrete-intermediate-value argument showing
    that at the boundary between consecutive cuts, at least one cut point yields a bipartition satisfying
    the relaxed fairness criterion, exploiting the binary (two-agent) structure where envy is a single
    directional relation.

    '
  invariant_exploited: 'The discrete intermediate-value property on the prefix-suffix boundary: as the
    cut point advances by one item, the envy relation between the two agents changes in a controlled way,
    guaranteeing a crossing point where envy is removable by deleting at most one item—this holds regardless
    of the shape of the utility function because it relies only on the ordering structure, not on monotonicity
    or additivity.

    '
  cost_paid: 'Exhaustive enumeration of all m+1 cut points (polynomial in the number of items for two
    agents); the argument does not extend to n >= 3 agents, where the envy relation becomes a directed
    graph and no analogous discrete intermediate-value guarantee is available; for EFX, monotonicity or
    Boolean structure must be assumed, and even then only restricted subclasses admit existence proofs.

    '
  preconditions:
  - Exactly two agents (the discrete intermediate-value argument requires a binary envy relation)
  - Finite set of indivisible items with well-defined utility over all subsets
  - For EFX existence, utility functions must satisfy monotonicity (non-increasing for chores) or Boolean
    ({0,±1}-valued) structure
  failure_modes:
  - Three or more agents with arbitrary utilities, where the envy graph becomes multi-directional and
    no discrete crossing-point guarantee exists
  - EFX (stronger than EF1) with non-monotone non-additive utilities, where explicit counterexamples show
    no allocation can satisfy the criterion
  - Utility functions lacking any structural restriction (monotonicity, Boolean) when EFX is required,
    leaving existence unresolved
sources:
- id: ARXIV-2006.04428
  title: Envy-free Relaxations for Goods, Chores, and Mixed Items
  url: https://arxiv.org/abs/2006.04428
solves:
- P-envy-free-relaxations-for-goods-chores-and-mixed-items
uses:
- combinatorial_discrete_intermediate_value
- potential_function_convergence
breaks_obstacle:
- flawed_envy_graph_cycle_elimination
- envy_existence_under_non_monotone_utilities
depends_on: []
combines_with:
- ARXIV-2612.00556
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-10
    box: BoxC
    port: '19010'
    tok_s: 53.91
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
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For two agents with completely arbitrary (non-monotone, non-additive) utility functions, an EF1 allocation always exists and can be found by scanning every prefix/suffix cut of a fixed item ordering, while EFX allocations can fail to exist even for two agents with identical non-monotone, non-additive utilities [s:024][s:026].
- **The Trick:** Fix any ordering $s_1, \ldots, s_m$ of items and prove via a combinatorial argument on prefixes and suffixes that some cut point $t$ yields an EF1 allocation $\pi = \langle \{s_1,\ldots,s_t\},\; \{s_{t+1},\ldots,s_m\}\rangle$ [s:037].
- **Counterfactual:** Without this prefix-suffix argument, the prior Generalized Envy Graph Algorithm's proof was flawed, leaving EF1 existence for arbitrary utilities unresolved even for identical utility functions [s:016][s:036].

## 1. What Was the Problem?
Fair division asks how to allocate a set $S$ of $m$ indivisible items among $n$ agents so that each agent finds the allocation fair [s:004]. Envy-freeness (EF) is the most compelling fairness criterion, but EF allocations rarely exist when items are indivisible — even two agents and a single positively-valued item suffice to break EF [s:004]. Relaxations EF1 (envy removable by deleting one item) and EFX (envy removable by deleting *any* item) were introduced for goods with non-negative utilities [s:005][s:008]. The core problem this paper tackles is extending EF1 and EFX existence guarantees to **non-monotone, non-additive** utility functions, which encompass chores (negative utility), mixed items (positive for some agents, negative for others), and non-additive valuations where bundle utility is not simply the sum of individual item utilities [s:009][s:001]. Prior work had a flawed proof for EF1 existence with arbitrary utilities, and EFX existence was essentially unknown outside monotone additive settings [s:016][s:021].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard EF1 algorithm for goods assigns items one-by-one, maintaining a partial EF1 allocation by breaking envy cycles in an envy graph [s:035]. Aziz et al. generalized this to arbitrary utilities via a "Generalized Envy Graph Algorithm" that adds each item to a source or sink vertex of the envy graph depending on marginal utility sign, then eliminates cycles [s:036]. However, the proof of correctness had a **flaw**: the resulting allocation is not necessarily EF1, even when all utility functions are identical [s:016][s:036]. The bottleneck was that the cycle-elimination step could create new envies that could no longer be dismissed by removing a single item, because non-monotone utilities mean adding an item can *decrease* an agent's utility, breaking the monotone-increasing logic that underpins the goods-only argument [s:035][s:036]. For EFX, the situation was worse: most prior results assumed monotone additive utilities, and the very definition of EFX for mixed items (where an item's "goodness" depends on marginal utility) was non-trivial to formalize [s:025][s:009].

## 3. What Solution Worked
The paper delivers four main results. **First**, for two agents with arbitrary utility functions, an EF1 allocation always exists and is computable in polynomial time (Theorem 1) [s:024]. The proof fixes an arbitrary item ordering and shows some prefix-suffix cut is EF1 via a combinatorial argument [s:037]. **Second**, EFX allocations need not exist for two agents with non-monotone, non-additive, identical utility functions (Theorem 2), establishing a hard impossibility [s:026]. **Third**, for chores with monotone (non-increasing) identical utility functions, a $\text{EFX}^{\exists\exists}$ allocation always exists (Theorem 3), extending to two agents with monotone non-identical utilities via a cut-and-choose protocol [s:029][s:030][s:031]. **Fourth**, for Boolean ($\{0,+1\}$-valued) utilities, $\text{EFX}^{\exists\exists}$ allocations always exist, and for identical negative Boolean ($\{0,-1\}$-valued) utilities, they also exist and are polynomial-time computable (Theorem 4) [s:032][s:033].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **EF1 for two agents (Theorem 1):** Fix any ordering $s_1, \ldots, s_m$. Consider all $m+1$ prefix-suffix cuts $\pi_t = \langle \{s_1,\ldots,s_t\}, \{s_{t+1},\ldots,s_m\}\rangle$ for $0 \le t \le m$. A combinatorial argument on these prefixes and suffixes shows at least one cut must be EF1 [s:037]. The key insight is that with only two agents, envy is a binary relation, and a discrete intermediate-value-style argument on the prefix/suffix boundary guarantees a crossing point where neither agent envies the other beyond one item [s:037].
2. **EFX non-existence (Theorem 2):** Construct an explicit example with two agents, non-monotone non-additive identical utilities, where every possible allocation has at least one agent envying the other in a way that cannot be fixed by removing any single item [s:026][s:037]. This shows EFX is strictly harder than EF1 in the non-monotone setting [s:025].
3. **EFX existence for monotone chores (Theorem 3):** Use a construction resembling the Lipton et al. EF1 approach but allowing bundles to be broken up and items returned to the pool. Maintain a potential function that strictly improves each round, guaranteeing convergence [s:038][s:039]. The monotonicity (non-increasing for chores) ensures that removing items from a bundle never hurts, which is essential for the potential function argument [s:027][s:039].
4. **Negative Boolean case (Theorem 4):** Design a non-trivial improvement step that works specifically for identical $\{0,-1\}$-valued utility functions, iteratively improving the allocation toward $\text{EFX}^{\exists\exists}$ [s:033][s:034][s:040].

## 5. Concrete Walkthrough / Core Equation
Consider two agents and three items $\{a, b, c\}$ with identical non-monotone, non-additive utility functions defined as follows [d:toy_check]:
- $u(\emptyset) = 0$, $u(\{a\}) = 1$, $u(\{b\}) = 1$, $u(\{c\}) = 1$
- $u(\{a,b\}) = 0$, $u(\{a,c\}) = 0$, $u(\{b,c\}) = 0$
- $u(\{a,b,c\}) = 1$

This is a Boolean utility: adding a second item can *decrease* utility (non-monotone), and bundle value is not the sum of individual values (non-additive). We verify that for the ordering $(a, b, c)$, at least one prefix-suffix cut yields an EF1 allocation [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

# Define identical non-monotone, non-additive Boolean utility
items = ['a', 'b', 'c']
item_to_idx = {item: i for i, item in enumerate(items)}

def u(subset):
    """Non-monotone, non-additive Boolean utility."""
    s = frozenset(subset)
    if len(s) == 0:
        return 0
    if len(s) == 1:
        return 1
    if len(s) == 3:
        return 1
    # len(s) == 2: utility drops to 0
    return 0

# Check EF1 for all prefix-suffix cuts with ordering (a, b, c)
ordering = ['a', 'b', 'c']
ef1_found = False

for t in range(len(ordering) + 1):
    bundle1 = frozenset(ordering[:t])
    bundle2 = frozenset(ordering[t:])
    
    # Check EF1: for each agent i, envy toward j must be
    # removable by deleting one item from bundle_i or bundle_j
    is_ef1 = True
    for (bi, bj) in [(bundle1, bundle2), (bundle2, bundle1)]:
        if u(bi) < u(bj):
            # Agent envies: check if removing any single item fixes it
            all_items = bi | bj
            removable = False
            for item in all_items:
                bi_mod = bi - {item} if item in bi else bi
                bj_mod = bj - {item} if item in bj else bj
                if u(bi_mod) >= u(bj_mod):
                    removable = True
                    break
            if not removable:
                is_ef1 = False
                break
    
    if is_ef1:
        ef1_found = True
        print(f"EF1 allocation found at cut t={t}: "
              f"Agent1={sorted(bundle1)}, Agent2={sorted(bundle2)}")
        break

assert ef1_found, "No EF1 allocation found among prefix-suffix cuts!"
print("Verified: EF1 allocation exists for this prefix-suffix scan.")
```

The code confirms that scanning prefix-suffix cuts finds an EF1 allocation, demonstrating the core mechanism of Theorem 1 [s:037][d:toy_check].

## 6. Verification & Where It Breaks
The EF1 result for two agents is verified by the combinatorial prefix-suffix argument, which holds for **arbitrary** utility functions — no monotonicity or additivity is needed [s:024][s:037]. However, this does **not** generalize to $n \ge 3$ agents; the existence of EF1 for three or more agents with arbitrary utilities remains open [s:017]. The EFX non-existence result (Theorem 2) shows a hard boundary: even with identical utilities, EFX can fail for non-monotone, non-additive functions [s:026]. The EFX existence results are confined to specific subclasses — monotone identical utilities for chores (Theorem 3) [s:029], Boolean utilities (Theorem on Boolean case) [s:032], and identical negative Boolean utilities (Theorem 4) [s:033]. The general question of whether EFX exists for four or more agents with distinct monotone additive utilities remains one of the most prominent open problems in fair division [s:021]. The four proposed EFX extensions ($\text{EFX}^{\forall\exists\forall}$, $\text{EFX}^{\exists\exists}$, $\text{EFX}^{\forall\exists}$, $\text{EFX}^{\exists}$) differ in how they handle items with zero marginal value, and Theorem 1's EF1 result does not even generalize to the weakest extension $\text{EFX}^{\exists}$ [s:025].
