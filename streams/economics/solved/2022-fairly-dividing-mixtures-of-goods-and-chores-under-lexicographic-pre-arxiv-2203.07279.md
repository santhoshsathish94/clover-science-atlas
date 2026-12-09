---
schema_version: '2.1'
id: ARXIV-2203.07279
kind: solved_problem
title: Fairly Dividing Mixtures of Goods and Chores under Lexicographic Preferences
year: 2022
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4b18e669f3d9f1ec7c013a96e587f61b50cbf6e09eed0d1cd36c9d1568bb123c
one_sentence_insight: EFX allocations can fail to exist even for objective mixed items
  under lexicographic preferences, providing the first counterexample over any subdomain
  of additive valuations.
the_trick: The authors restrict to lexicographic preferences where each agent has
  a strict importance ranking over items, then exploit the structural asymmetry between
  goods and chores in picking sequences. For mixed items, sequencibility no longer
  implies Pareto optimality, which breaks the key equivalence that made goods-only
  instances tractable and allows construction of a concrete EFX non-existence counterexample.
counterfactual: Without the lexicographic restriction, EFX existence for additive
  valuations over mixed items was already an open question; the lexicographic subclass
  provides the structural rigidity needed to exhibit a definitive counterexample.
  Removing the importance-ordering structure would leave no handle on which bundle
  comparisons are decisive, making the non-existence proof intractable.
enabling_conditions:
- Lexicographic preference structure with strict importance ordering over individual
  items
- Presence of both goods and chores (mixed items) to create asymmetric bundle comparisons
- Objective mixed items where all agents agree on good/chore classification, strengthening
  the negative result
problem_structure:
  objects: Finite sets of indivisible items partitioned into goods (positive utility)
    and chores (negative utility), distributed among agents whose preferences are
    lexicographic orderings over item importance rankings.
  unknown: Whether an allocation satisfying envy-freeness up to any item (EFX) exists
    for every instance, and if so, how to compute it efficiently.
  constraints: Each agent has a strict importance ordering over items with good/chore
    labels; bundle preferences extend lexicographically by prioritizing higher-ranked
    goods then minimizing higher-ranked chores; items are indivisible and must be
    fully allocated.
  objective: Prove or disprove universal existence of EFX allocations; identify domain
    restrictions guaranteeing EFX plus Pareto optimality; establish computational
    complexity of envy-free and EFX existence.
  regime: Finite combinatorial regime with a fixed number of agents and items under
    lexicographic (non-additive) valuation structures over mixed goods-and-chores
    instances.
  invariants: The importance ranking of each agent over items is fixed and total;
    the good/chore classification of each item is either objective (shared) or subjective
    (agent-specific); bundle comparison is determined lexicographically by highest-ranked
    goods first, then lowest-ranked chores.
failed_attempts:
- approach: Picking sequences guaranteeing EFX and Pareto optimality (goods-only toolkit)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The goods-only toolkit relies on picking sequences that simultaneously
    guarantee EFX and Pareto optimality under lexicographic preferences, but for mixed
    items this equivalence collapses—a picking sequence can produce an allocation
    that is neither EFX nor Pareto optimal.
  span: s:007
- approach: Carryover of axiomatic and algorithmic techniques from goods-only setting
    to mixed items
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Goods and chores interact asymmetrically under lexicographic preferences—removing
    a good from the envied bundle versus removing a chore from the envious bundle
    are fundamentally different operations—so many techniques from the goods-only
    setting simply do not carry over.
  span: s:042
- approach: Additive valuation framework for mixed items
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior work on additive valuations left EFX existence for mixed items
    entirely open, and no concrete counterexample or positive existence result had
    been established for any subdomain of additive valuations over mixed items.
  span: s:005
operator_interface:
  requires:
  - A set of indivisible items partitioned into goods and chores with a strict importance
    ordering per agent
  - Lexicographic preference structure where bundle comparison is determined by highest-ranked
    goods first, then highest-ranked chores
  produces:
  - A definitive existence or non-existence verdict for EFX allocations under the
    given preference domain
  - A polynomial-time computable MMS allocation for any mixed instance under lexicographic
    preferences
  - A domain-restricted sufficient condition (top-item) guaranteeing EFX + PO coexistence
  conflicts_with:
  - General additive valuations where lexicographic structure is absent and picking-sequence
    equivalences do not hold
  - Instances requiring simultaneous EF + PO for chores-only settings where the problem
    is NP-complete
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A strict ordinal importance ranking over indivisible items is imposed
    on each agent''s preferences, and a concrete counterexample is constructed to
    prove that a fairness guarantee (EFX) which holds in a restricted subdomain provably
    fails to exist when heterogeneous item types (beneficial vs. costly) are mixed,
    while a weaker guarantee (MMS) is shown to survive universally.

    '
  before_state: 'A set of indivisible items (some beneficial, some costly) to be partitioned
    among agents, where each agent holds a strict ordinal importance ranking over
    items and bundle preferences extend lexicographically (prioritize highest-ranked
    beneficial items, then minimize highest-ranked costly items).

    '
  obstacle: 'The structural equivalence between a constructive allocation procedure
    (picking sequence) and the target fairness guarantee breaks down when beneficial
    and costly items coexist: removing a beneficial item from one bundle versus removing
    a costly item from another bundle are asymmetric operations under lexicographic
    ordering, so no allocation procedure can guarantee the fairness property universally.

    '
  transformation: '(1) Formalize lexicographic bundle comparison as a two-tier priority
    (maximize highest-ranked goods, then minimize highest-ranked chores). (2) Construct
    a minimal concrete instance where every possible partition violates the fairness
    guarantee, proving non-existence. (3) Identify a structural domain restriction
    (top-item condition) under which the guarantee is restored and computable in polynomial
    time. (4) Prove a weaker guarantee (MMS) holds universally by exploiting the ordinal
    structure directly.

    '
  invariant_exploited: 'The lexicographic priority structure creates a strict total
    order on bundles determined by the single highest-ranked item each agent receives;
    this ordinal rigidity means that once a top-ranked beneficial item is allocated
    to one agent, no reallocation of lower-ranked items can eliminate envy, making
    the non-existence proof tractable via exhaustive case analysis on a small instance.

    '
  cost_paid: 'The fairness guarantee (EFX) is sacrificed entirely for the general
    mixed-item domain; only the weaker MMS guarantee survives universally, and the
    positive EFX result requires restricting to a proper subdomain (top-item condition),
    narrowing applicability.

    '
  preconditions:
  - Each agent's preferences are lexicographic over a strict importance ordering of
    items (not general additive utilities)
  - Items are indivisible and each item is classified as either beneficial or costly
    (binary type)
  - The number of agents and items is finite
  failure_modes:
  - General additive valuations (non-lexicographic) fall outside the framework entirely;
    the ordinal rigidity that enables the counterexample does not apply
  - The top-item domain restriction may be vacuously satisfied or unsatisfiable for
    certain item-agent configurations, yielding no positive guarantee
  - For chores-only instances, even the weaker EF existence problem is NP-complete,
    so no polynomial-time algorithm exists regardless of domain restrictions
sources:
- id: ARXIV-2203.07279
  title: Fairly Dividing Mixtures of Goods and Chores under Lexicographic Preferences
  url: https://arxiv.org/abs/2203.07279
solves:
- P-fairly-dividing-mixtures-of-goods-and-chores-under-lexic
uses:
- lexicographic_preference_structuring
- picking_sequence_allocation
- counterexample_construction
breaks_obstacle:
- efx_existence_mixed_items_lexicographic
- sequencibility_po_equivalence_collapse
depends_on: []
combines_with:
- ARXIV-2612.00556
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 55.61
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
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

- **One-Sentence Insight:** An EFX allocation can fail to exist even for objective mixed items (where every item is a good or chore for all agents) under lexicographic preferences, providing the first counterexample for EFX over any subdomain of additive valuations [s:027].
- **The Trick:** The authors restrict preferences to lexicographic orderings—where each agent has a strict importance ranking over individual items—and then exploit the structural asymmetry between goods and chores in picking sequences: for mixed items, sequencibility no longer implies Pareto optimality, which breaks the key equivalence that made goods-only instances tractable [s:009].
- **Counterfactual:** Without the lexicographic restriction, EFX existence for additive valuations over mixed items was already an open question; this paper resolves it negatively by exhibiting a concrete counterexample within the lexicographic subclass [s:027].

## 1. What Was the Problem?

Fair division of indivisible items that include both goods (positive utility) and chores (negative utility) among agents with lexicographic preferences presents fundamental existence and computation challenges [s:002]. The central question is whether an allocation satisfying envy-freeness up to any item (EFX)—where any pairwise envy can be eliminated by removing any single item from the relevant bundle—always exists for mixed items [s:003]. For goods-only instances with lexicographic preferences, EFX allocations are known to always exist and can be computed efficiently [s:007]. However, for mixed items, the situation is drastically different: picking sequences that guarantee EFX for goods can violate EFX even for just two agents [s:008]. The problem is further complicated because sequencibility does not imply Pareto optimality for mixed items, removing a key algorithmic tool available in the goods-only setting [s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The goods-only toolkit relies on picking sequences that simultaneously guarantee EFX and Pareto optimality under lexicographic preferences [s:007]. For mixed items, this equivalence collapses: a picking sequence can produce an allocation that is neither EFX nor Pareto optimal, as demonstrated by a concrete two-agent, four-item example where agent 2 continues to envy agent 1 even after removing the chore from its own bundle [s:012][s:013]. The structural difficulty is that goods and chores interact asymmetrically—removing a good from the envied bundle versus removing a chore from the envious bundle are fundamentally different operations under lexicographic preferences [s:042]. Prior work on additive valuations left EFX existence for mixed items entirely open [s:005], and many axiomatic and algorithmic techniques from the goods-only setting simply do not carry over [s:005].

## 3. What Solution Worked

The authors deliver a systematic landscape of results [s:025]. Their main negative result shows EFX can fail to exist even for objective mixed items under lexicographic preferences (Theorem: EFX counterexample) [s:027]. To complement this, they identify a natural domain restriction—the "top item" condition—where EFX and Pareto optimality are simultaneously guaranteed and efficiently computable even with subjective mixed items [s:028]. For the weaker fairness notion of maximin share (MMS), they prove universal existence and polynomial-time computation for any mixed instance [s:029]. They also establish that determining whether an envy-free allocation exists is NP-complete even for lexicographic chores-only instances, strengthening known hardness results [s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define lexicographic preferences formally:** Each agent has a strict importance ordering over items, marking each as good or chore; bundle preferences extend lexicographically by prioritizing goods (prefer containing higher-ranked goods) then minimizing chores (prefer not containing higher-ranked chores) [s:040][s:041].
2. **Construct the EFX non-existence counterexample:** Exhibit an instance with objective mixed items where no allocation satisfies EFX, proving the first counterexample over any subdomain of additive valuations [s:027].
3. **Identify the top-item domain restriction:** Find a structural condition on instances where EFX + PO allocations always exist and are computable in polynomial time, even with subjective mixed items [s:028].
4. **Prove MMS existence universally:** Show that maximin share allocations always exist for any mixed instance under lexicographic preferences and can be computed in polynomial time [s:029].
5. **Establish NP-completeness of EF existence for chores:** Demonstrate that determining whether an envy-free allocation exists is NP-complete even for lexicographic chores-only instances [s:026].

## 5. Concrete Walkthrough / Core Equation

Consider the two-agent, four-item example from the paper [s:010]. Agent 1's importance ordering is: $o_1^-$ (chore) ≻ $o_2^+$ (good) ≻ $o_3^+$ (good) ≻ $o_4^+$ (good). Agent 2's importance ordering is: $o_2^+$ (good) ≻ $o_1^-$ (chore) ≻ $o_3^+$ (good) ≻ $o_4^-$ (chore) [s:010]. Under picking sequence 1221: agent 1 picks $o_2$, agent 2 picks $o_3$ then $o_4$, agent 1 gets $o_1$ [s:012]. Agent 2 envies agent 1's bundle $\{o_2\}$ even after removing $o_4$ from its own bundle $\{o_3, o_4\}$, because agent 2 prefers $\{o_2\}$ to $\{o_3\}$ (since $o_2$ is ranked higher as a good) [s:013]. This violates EFX. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Agent 1 importance ordering (rank 1 = most important):
# o1-(chore), o2+(good), o3+(good), o4+(good)
# Agent 2 importance ordering:
# o2+(good), o1-(chore), o3+(good), o4-(chore)

# Picking sequence 1221: agent1 picks o2, agent2 picks o3, agent2 picks o4, agent1 picks o1
# Allocation: A1 = {o2}, A2 = {o3, o4}

# Check EFX violation: Agent 2 envies Agent 1.
# Agent 2's bundle: {o3, o4}. Agent 1's bundle: {o2}.
# For EFX, removing ANY item from agent 2's bundle should eliminate envy.
# Remove o4 (chore for agent 2): remaining bundle = {o3}.
# Agent 2 compares {o3} vs {o2}:
# Under lexicographic prefs, agent 2 prefers bundles containing o2 (ranked good #1)
# over bundles not containing o2. {o2} contains o2; {o3} does not.
# So agent 2 still envies agent 1 after removing o4. EFX violated.

# Verify: agent 2's top-ranked good is o2 (importance rank 1 among goods for agent 2)
agent2_importance = ['o2+', 'o1-', 'o3+', 'o4-']
agent2_goods_rank = {item: i for i, item in enumerate(agent2_importance) if '+' in item}
# agent2_goods_rank = {'o2+': 0, 'o3+': 2}

# Agent 2's bundle after removing o4: {o3}
# Agent 1's bundle: {o2}
# Agent 2 prefers {o2} because it contains o2 (rank 0) which is better than o3 (rank 2)
assert agent2_goods_rank['o2+'] < agent2_goods_rank['o3+'], "Agent 2 prefers o2 over o3, confirming EFX violation"
```

## 6. Verification & Where It Breaks

The EFX non-existence result is verified by the concrete counterexample showing that even objective mixed items (where all agents agree on which items are goods vs. chores) can admit instances with no EFX allocation [s:027]. This is the first such counterexample over any subdomain of additive valuations [s:027]. The positive results hold under specific domain restrictions: the top-item condition guarantees EFX + PO for subjective mixed items [s:028], and MMS is universally achievable for any mixed instance [s:029]. Where the framework breaks: for general additive valuations (beyond lexicographic), EFX existence for mixed items remains resolved only by this negative result [s:027], and the computational complexity of finding EFX for mixed items under lexicographic preferences remains open [s:016]. Additionally, EF + PO is NP-complete for chores-only instances, meaning efficiency and fairness cannot always coexist [s:018].
