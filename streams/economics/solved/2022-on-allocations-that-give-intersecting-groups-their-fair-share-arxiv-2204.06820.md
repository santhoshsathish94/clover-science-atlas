---
schema_version: '2.1'
id: ARXIV-2204.06820
kind: solved_problem
title: On allocations that give intersecting groups their fair share
year: 2022
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: cc0ba3cf4a1ba6d3b9dacd100f64932e0c2c14626f47235e1f6d2bad77d245c5
one_sentence_insight: Intersecting protected groups can destroy all fair-share guarantees,
  but laminar (nested) group structures with identical valuations and chores admit
  a factor-2 approximation found efficiently.
the_trick: Define each group's valuation as the maximum welfare its members can extract
  from any bundle, then measure fairness against a proportional share (divisible items)
  or anyprice share (indivisible items) scaled by the group's relative size. This
  definition makes the fairness metric well-defined even when agents within a group
  hold different valuations, and the laminar restriction—requiring groups to be either
  disjoint or nested—prevents the double-counting conflicts that arise from overlapping
  membership.
counterfactual: Without the laminar restriction, even constant-factor approximations
  to fair group shares become impossible for goods with identical valuations, because
  an item allocated to satisfy one group's fairness requirement simultaneously counts
  toward another group's share, creating irreconcilable conflicts.
enabling_conditions:
- Laminar (nested or disjoint) group structure among protected groups
- Identical valuations across all agents
- Chores (negative-valued items) rather than goods for the factor-2 guarantee
- Divisible items for exact proportional-share via linear programming
problem_structure:
  objects: A set of indivisible or divisible items, a set of agents with additive
    valuations, and a family of protected groups (possibly overlapping) each designated
    as a fairness beneficiary.
  unknown: An allocation of items to agents that satisfies every protected group's
    fairness threshold (proportional share or anyprice share) within a provable approximation
    factor, or a proof that no such allocation exists.
  constraints: Group valuations defined as max over members; entitlements proportional
    to group size; items indivisible in the hard case; group family may be laminar
    or arbitrary; valuations may be identical or heterogeneous.
  objective: Maximize the minimum approximation ratio across all groups' fairness
    requirements, or prove impossibility of any constant-factor guarantee.
  regime: Finite combinatorial regime with arbitrary numbers of agents, items, and
    overlapping groups; results are exact (no asymptotics) and hinge on the combinatorial
    structure of group intersections.
  invariants: Total welfare is fixed by the item set; each group's entitlement is
    fixed by its relative size; the laminar property (disjoint-or-nested) is preserved
    under the constructive algorithm.
failed_attempts:
- approach: Reduction to unequal-entitlement allocation among disjoint agents
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: When protected groups are disjoint the problem reduces to allocating
    to agents with unequal entitlements, but the moment groups intersect the reduction
    breaks down completely because an item given to satisfy a sub-group's share also
    contributes to the parent group's share, and the two requirements can conflict
    irreconcilably.
  span: s:012
- approach: Direct extension of individual fairness notions (envy-freeness, maximin
    share) to group-level fairness
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior work addressed either individual fairness or allocations with
    unequal entitlements among disjoint agents; these frameworks lack the vocabulary
    to express fairness for overlapping groups whose members share items, leaving
    the intersecting-group case entirely uncovered.
  span: s:005
- approach: Attempting constant-factor approximation for goods under arbitrary (non-laminar)
    group structures
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The paper demonstrates explicit examples where no allocation—even
    one approximating fairness within any constant multiplicative factor—exists when
    groups intersect arbitrarily, and this impossibility persists even when all agents
    have identical valuations, arising purely from the combinatorial structure of
    overlapping group membership.
  span: s:003
operator_interface:
  requires:
  - A set of agents with additive valuations over a set of items (goods or chores)
  - A family of protected groups whose intersection structure is laminar (any two
    groups are disjoint or nested)
  - A well-defined group valuation function (e.g., max over members) and a group entitlement
    proportional to relative size
  produces:
  - For laminar groups with identical valuations and chores, a factor-2 approximation
    of every group's anyprice share, computable in polynomial time
  - For laminar groups with divisible items, an exact proportional-share allocation
    computable via linear programming
  - For disjoint groups, a 3/5-approximation of the anyprice share via reduction to
    unequal-entitlement allocation
  conflicts_with:
  - Non-laminar (arbitrarily intersecting) group structures where even constant-factor
    approximations are provably impossible for goods
  - Heterogeneous valuations where the max-based group valuation creates intra-group
    efficiency vs. inter-group fairness tension
  - Indivisible goods even under laminar groups, where no constant-factor approximation
    exists
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A fairness-guaranteed allocation mechanism for overlapping coalition
    structures that defines group valuations via max-member welfare, scales entitlements
    by relative group size, and exploits laminar (nested-or-disjoint) hierarchy to
    decompose a multi-level fair-share constraint into a tractable recursive sub-problem
    with bounded approximation loss.

    '
  before_state: 'A set of agents with additive valuations over items, together with
    a family of protected groups that may overlap arbitrarily, each with an entitlement
    proportional to its relative size and a fairness threshold (proportional or anyprice
    share) scaled by that entitlement.

    '
  obstacle: 'When protected groups intersect non-laminarly, an item allocated to satisfy
    one group''s fairness requirement simultaneously counts toward another group''s
    share, creating irreconcilable conflicts; even with identical valuations, no constant-factor
    approximation to fair group shares exists under arbitrary intersection patterns.

    '
  transformation: '(1) Define each group''s valuation as the maximum welfare its members
    can extract from any bundle. (2) Scale each group''s fairness threshold by its
    relative size. (3) Restrict the group family to a laminar (nested-or-disjoint)
    hierarchy, enabling recursive decomposition from leaves to root. (4) At each level,
    solve the residual allocation problem for the sub-problem''s items and agents,
    achieving a factor-2 approximation for chores or exact proportional share for
    divisible items.

    '
  invariant_exploited: 'The laminar property guarantees that any two groups are either
    disjoint or nested, so the welfare contribution of any item to different groups''
    shares is either independent (disjoint case) or hierarchically ordered (nested
    case), preventing the double-counting conflict that causes impossibility under
    arbitrary intersections.

    '
  cost_paid: 'A multiplicative factor-2 approximation loss for indivisible chores;
    complete impossibility (no constant approximation) for indivisible goods even
    under laminar groups; NP-hardness of optimal APS-approximation even when groups
    form a simple partition; restriction to laminar group structures excludes arbitrary
    overlapping hierarchies.

    '
  preconditions:
  - Additive valuations over items for all agents
  - Group family must form a laminar (nested-or-disjoint) hierarchy for positive results
  - Identical valuations across agents for the chore factor-2 result
  - Well-defined group valuation function (max over members) and entitlement proportional
    to relative group size
  failure_modes:
  - Non-laminar group intersections cause impossibility of any constant-factor fair-share
    approximation for goods
  - Heterogeneous valuations create tension between the max-based group valuation
    and intra-group efficiency
  - Indivisible goods under laminar groups admit no constant-factor approximation
    despite the structural restriction
  - Strategic misreporting of group membership by agents can undermine the fairness
    guarantees
sources:
- id: ARXIV-2204.06820
  title: On allocations that give intersecting groups their fair share
  url: https://arxiv.org/abs/2204.06820
solves:
- P-on-allocations-that-give-intersecting-groups-their-fair-
uses:
- laminar_hierarchy_decomposition
- group_relative_size_entitlement_scaling
- max_welfare_group_valuation
breaks_obstacle:
- intersecting_group_fairness_impossibility
- non_laminar_overlap_double_counting
depends_on: []
combines_with:
- ARXIV-2112.05632
- ARXIV-2604.16973
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 56.32
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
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
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When protected groups of agents intersect, fair-share guarantees can vanish entirely, but laminar group structures combined with identical valuations and chores admit a factor-2 approximation found efficiently [s:003][s:004].
- **The Trick:** Define each group's valuation as the maximum welfare its members can extract from any bundle, then measure fairness against a proportional share (divisible items) or anyprice share (indivisible items) scaled by the group's relative size [s:007][s:032][s:035].
- **Counterfactual:** Without the laminar restriction on group structure, even constant-factor approximations to fair group shares are impossible for goods with identical valuations [s:003][s:004].

## 1. What Was the Problem?
The task is to allocate items to individual agents with additive valuations while ensuring that designated protected groups receive a fair share of total welfare, where fairness is measured relative to each group's size [s:001][s:002]. Protected groups may overlap arbitrarily—for example, political parties, sub-parties, gender groups, and individual agents can all be protected simultaneously, creating a multi-level or even arbitrary intersection hierarchy [s:014][s:016]. The core challenge is that when groups intersect, an item allocated to satisfy one group's fairness requirement may simultaneously count toward another group's share, creating conflicts that did not exist in single-level or disjoint-group settings [s:012][s:017]. The paper asks: for which combinations of group structure and valuation types does a fair (or approximately fair) allocation exist, and can it be computed efficiently? [s:003][s:038]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work on fair allocation addressed either individual fairness (envy-freeness, maximin share) or allocations with unequal entitlements among disjoint agents [s:005][s:024][s:027]. When protected groups are disjoint, the problem reduces to allocating to agents with unequal entitlements—a well-studied setting where a 3/5-approximation of the anyprice share is achievable [s:039]. However, the moment groups intersect, the reduction breaks down completely: an item given to satisfy a sub-group's share also contributes to the parent group's share, and the two requirements can conflict irreconcilably [s:012][s:017]. The paper demonstrates explicit examples where no allocation—even one approximating fairness within any constant multiplicative factor—exists when groups intersect arbitrarily [s:003]. This impossibility is not an artifact of pathological valuations; it persists even when all agents have identical valuations and the conflict arises purely from the combinatorial structure of overlapping group membership [s:017].

## 3. What Solution Worked
The paper identifies laminar group structures as the key sufficient condition for positive results [s:039]. A laminar family requires that any two protected groups are either disjoint or one is contained in the other, which corresponds to a natural hierarchy of nested partitions [s:039]. Under laminar groups with identical valuations, the paper proves a sharp dichotomy: for chores (negative-valued items), an allocation exists that satisfies every group's fairness requirement within a multiplicative factor no worse than two, and it can be found efficiently; for goods, no constant approximation can be guaranteed [s:004]. For divisible items, a fractional allocation maximizing the minimum approximation ratio across all groups can be computed efficiently via linear programming [s:033]. The group valuation function—defined as the maximum welfare extractable by group members—is the critical definitional choice that makes the fairness metric well-defined even when agents within a group have different valuations [s:007][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the group valuation $v_G(e) = \max_{j \in G} v_j(e)$ for each item, extending additively to bundles [s:007][s:030].
2. Define each group's entitlement as its relative size $|G|/n$, and its proportional share as $PS(G) = (|G|/n) \cdot v_G(\text{items})$ for divisible items [s:032].
3. For indivisible items, define the anyprice share $APS(G)$ as the minimum over all price vectors summing to 1 of the maximum group value achievable within budget $|G|/n$ [s:035].
4. For disjoint groups, reduce to the unequal-entitlement allocation setting and apply known results (fractional PS is achievable; integral APS is 3/5-approximable) [s:039].
5. For laminar groups with identical valuations and chores, construct an allocation achieving factor-2 approximation of every group's APS requirement, found in polynomial time [s:004].
6. For laminar groups with goods, prove that no constant-factor approximation is possible, showing the chore/goods boundary is tight [s:004].
7. For arbitrary (non-laminar) group structures, demonstrate impossibility examples where even constant approximations fail [s:003].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider 4 agents with identical uniform valuations ($v_i(e)=1$ for all $i,e$), 3 items, and two protected groups: $G_1 = \{1,2\}$ and $G_2 = \{2,3\}$ (intersecting at agent 2). The group valuations are $v_{G_1}(e) = 1$ and $v_{G_2}(e) = 1$ for each item. Group entitlements are $|G_1|/n = 2/4 = 1/2$ and $|G_2|/n = 2/4 = 1/2$. The proportional share for each group is $PS(G_1) = PS(G_2) = (1/2) \cdot 3 = 1.5$. Since there are only 3 items total, the maximum total welfare any allocation can distribute is 3. Groups $G_1$ and $G_2$ together claim at least $1.5 + 1.5 = 3$ units of welfare, but agent 2's items are counted by both groups—so the welfare allocated to agent 2 is double-counted. If agent 2 receives $k$ items, then $w_{G_1} = k + (\text{items to agent 1})$ and $w_{G_2} = k + (\text{items to agent 3})$, with $k + a_1 + a_3 = 3$. To satisfy both groups at 1.5, we need $k + a_1 \geq 1.5$ and $k + a_3 \geq 1.5$, summing to $2k + a_1 + a_3 \geq 3$, i.e., $k + 3 \geq 3$, so $k \geq 0$—this is feasible with integer items (e.g., $k=1, a_1=1, a_3=1$ gives $w_{G_1}=2 \geq 1.5$ and $w_{G_2}=2 \geq 1.5$). This shows the intersecting case can sometimes work, but the paper's impossibility examples show it fails in general for goods.

```python
# [d:toy_check]
import numpy as np

# 4 agents, 3 items, uniform valuations, groups G1={0,1}, G2={1,2}
n = 4
m = 3
# Allocation: agent 0 gets item 0, agent 1 gets item 1, agent 2 gets item 2, agent 3 gets nothing
allocation = np.array([1, 1, 1, 0])  # items received per agent

# Group valuations (uniform: each item worth 1 to any group member)
# Group welfare = sum of items received by group members
G1 = [0, 1]
G2 = [1, 2]
w_G1 = sum(allocation[i] for i in G1)  # = 2
w_G2 = sum(allocation[i] for i in G2)  # = 2

# Proportional shares
PS_G1 = (len(G1) / n) * m  # = 1.5
PS_G2 = (len(G2) / n) * m  # = 1.5

# Check fairness: both groups get at least their PS
assert w_G1 >= PS_G1, f"G1 welfare {w_G1} < PS {PS_G1}"
assert w_G2 >= PS_G2, f"G2 welfare {w_G2} < PS {PS_G2}"
print(f"w_G1={w_G1} >= PS_G1={PS_G1}, w_G2={w_G2} >= PS_G2={PS_G2} ✓")
```

## 6. Verification & Where It Breaks
The positive results hold precisely under laminar group structures with identical valuations and chores (factor-2 guarantee) or divisible items (exact PS via LP) [s:004][s:033]. The framework breaks down in several directions: (1) when groups intersect non-laminarly, even constant-factor approximations are impossible for goods with identical valuations [s:003][s:004]; (2) when valuations are heterogeneous (not identical), the group valuation's max-based definition creates tension between intra-group efficiency and inter-group fairness [s:017]; (3) for indivisible goods even under laminar groups, no constant approximation exists [s:004]. The computational hardness of finding the optimal APS-approximating allocation is NP-hard even when groups form a partition [s:037], meaning the positive existence results do not always translate to efficient algorithms outside the laminar+chores case. The paper also notes that strategic misreporting of protected groups by agents is a concern under the internal procedure for determining which groups are protected [s:022].
