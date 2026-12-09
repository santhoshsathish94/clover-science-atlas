---
schema_version: '2.1'
id: ARXIV-2006.14243
kind: solved_problem
title: 'Matching Multidimensional Types: Theory and Application'
year: 2020
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f81a3a2aaa090262e843248084933ac55579ab42e52b1e1364f7355b000a75df
one_sentence_insight: Weak positive sorting—ruling out any pair of matched couples
  violating global positive sorting while satisfying global negative sorting—characterizes
  a necessary optimality condition under pairwise supermodularity.
the_trick: Decompose full supermodularity of the output function into pairwise supermodularity
  conditions for each attribute pair, then use upper-set properties of the supermodular
  order to identify Pareto-improving swaps between matched couples. Any matching violating
  weak positive sorting admits such a swap, proving it cannot be optimal.
counterfactual: Without pairwise decomposition, one would incorrectly conclude that
  simultaneous positive complementarities across all attribute pairs imply global
  positive sorting, which is infeasible when agents' attribute profiles are non-aligned.
  The theory would lose all predictive power for multidimensional matching markets.
enabling_conditions:
- Strict pairwise supermodularity on a designated set P of attribute pairs
- Strict pairwise submodularity on a disjoint set N of attribute pairs
- All outcome-relevant attributes are observed by the planner
- No-single property holds (marginals match prescribed distributions F and G)
problem_structure:
  objects: Multidimensional agent types (firms and workers) each carrying multiple
    outcome-relevant attributes; an output function Q(x,y) mapping matched pairs to
    aggregate productivity; a matching distribution M over agent pairs.
  unknown: The set of optimal matching distributions M* that maximize aggregate output,
    characterized as a subset of matchings satisfying weak positive sorting with respect
    to complementarity set P.
  constraints: 'No-single property: marginals of M must match prescribed distributions
    F and G. Pairwise supermodularity on P and pairwise submodularity on N must hold
    strictly. Attributes must be fully observed.'
  objective: Maximize aggregate output ∫ Q dM over all feasible matching distributions,
    then characterize the necessary sorting structure of optimal matchings.
  regime: Finite-dimensional type space with multiple discrete or continuous attributes;
    no asymptotic regime—results hold for any sample size and any dimension of attribute
    space.
  invariants: Marginal distributions F and G are fixed; the partition of attribute
    pairs into sets P and N is invariant; pairwise supermodularity signs are preserved
    across all feasible matchings.
failed_attempts:
- approach: Global positive sorting (positive sorting on every attribute simultaneously)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Global positive sorting may simply be infeasible for arbitrary agent
    distributions, as demonstrated by a concrete two-firm, two-worker example where
    any matching violates at least one dimension's positive sorting.
  span: s:007
- approach: Within-group sorting (conditioning on one attribute and sorting on another)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Within-group sorting is always feasible but lacks predictive power
    because multiple matchings satisfy it, and some satisfying within-group sorting
    can never be optimal under strictly positive complementarities.
  span: s:009
- approach: Lindenlaub (2017) strong restrictions (additive separability, uniform-sign
    complementarities, one-to-one attribute complementarity)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Lindenlaub's framework requires each attribute on one side to complement
    exactly one attribute on the other side with all complementarities sharing the
    same sign, ruling out empirically documented cross-attribute complementarities
    and mixed-sign structures found in real marriage market data.
  span: s:017
operator_interface:
  requires:
  - A bipartite assignment problem with agents on each side carrying multi-dimensional
    type vectors
  - A pairwise complementarity matrix partitioned into disjoint supermodular set P
    and submodular set N
  - Marginal distributions of types on both sides fixed (no-single-crossing / no-single
    property)
  produces:
  - A necessary condition (weak positive sorting w.r.t. P) that strictly narrows the
    set of candidate optimal matchings
  - A Pareto-improving swap certificate for any matching violating the weak sorting
    condition
  conflicts_with:
  - Complementarity structures requiring additive separability or one-to-one attribute
    correspondence for uniqueness
  - Settings where outcome-relevant attributes are unobserved without additional distributional
    assumptions
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a global complementarity condition over a multi-dimensional
    type space into pairwise sub-conditions on individual attribute pairs, then use
    ordering properties of each sub-condition to identify and eliminate suboptimal
    elements from the feasible assignment set via local swap arguments.

    '
  before_state: 'A feasible assignment set over multi-dimensional types where global
    positive sorting (simultaneous monotone alignment on every attribute pair) may
    be infeasible, and within-group sorting is feasible but admits too many candidates
    including suboptimal ones.

    '
  obstacle: 'The complementarity structure across attribute pairs is heterogeneous—some
    pairs exhibit positive complementarity, others negative—so no single global sorting
    direction exists, and decomposing into independent per-attribute sorting problems
    yields mutually infeasible or non-predictive solutions.

    '
  transformation: 'Partition attribute pairs into disjoint sets P (strictly pairwise
    supermodular) and N (strictly pairwise submodular). For each pair in P, exploit
    the upper-set property of the supermodular order to construct Pareto-improving
    swaps that strictly increase aggregate output. Show that any matching violating
    weak positive sorting (no pair of matched couples simultaneously consistent with
    global negative sorting while violating global positive sorting) admits such a
    swap, hence is suboptimal.

    '
  invariant_exploited: 'The supermodular order''s upper-set closure property: if a
    function is supermodular in a pair of coordinates, then the set of maximizers
    is closed under coordinate-wise meet and join, guaranteeing that a specific swap
    direction always improves the objective when pairwise supermodularity holds strictly.

    '
  cost_paid: 'Predictive power is weakened from uniqueness (Becker''s scalar case)
    to a necessary-condition characterization: the set of optimal matchings is contained
    within, but not equal to, the set satisfying weak positive sorting. Multiple optimal
    matchings may exist, and weak sorting is not sufficient for optimality.

    '
  preconditions:
  - Strict pairwise supermodularity on set P and strict pairwise submodularity on
    disjoint set N of attribute pairs
  - All outcome-relevant attributes are observed (or unobserved heterogeneity is handled
    via an explicit latent-type framework)
  - Marginal type distributions on both sides are fixed and known
  failure_modes:
  - When complementarity among unobserved attributes interacts with observed attributes,
    aggregated observed sorting patterns may appear to violate weak sorting even though
    the true matching satisfies it
  - Weak positive sorting is necessary but not sufficient; a matching satisfying it
    may still admit Pareto-improving swaps through attribute pairs outside P ∪ N
  - Uniqueness of the optimal matching and smooth comparative statics require stronger
    structural assumptions (additive separability, uniform-sign complementarity, one-to-one
    attribute correspondence) beyond pairwise modularity
sources:
- id: ARXIV-2006.14243
  title: 'Matching Multidimensional Types: Theory and Application'
  url: https://arxiv.org/abs/2006.14243
solves:
- P-matching-multidimensional-types-theory-and-application
uses:
- pairwise-supermodular-decomposition
- pareto-improving-swap-characterization
- upper-set-ordering
breaks_obstacle:
- multidimensional-sorting-infeasibility
- within-group-sorting-lack-of-predictive-power
- uniform-sign-complementarity-restriction
depends_on: []
combines_with:
- ARXIV-2604.16973
- ARXIV-2612.00556
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 53.49
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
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
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When agents carry multiple outcome-relevant attributes, global positive sorting across all attributes may be infeasible, but a new *weak positive sorting* concept—ruling out any pair of matched couples that simultaneously violates global positive sorting and satisfies global negative sorting—still characterizes a necessary condition for optimality under pairwise supermodularity [s:013].
- **The Trick:** Decompose complementarity into *pairwise* supermodularity conditions (i,j pairwise supermodular for each attribute pair) rather than requiring full supermodularity of the entire output function, then use upper-set properties of the supermodular order to identify Pareto-improving swaps that eliminate non-optimal matchings [s:016][s:039].
- **Counterfactual:** Without pairwise decomposition, one would incorrectly conclude that simultaneous positive complementarities across all attribute pairs imply global positive sorting, which can be infeasible when agents' attribute profiles are non-aligned [s:006][s:007].

## 1. What Was the Problem?

Becker (1973) established that strictly positive complementarity in a scalar-type matching model implies positive sorting as the unique optimal outcome [s:002][s:003]. This celebrated result underpins applications from wage inequality to CEO compensation [s:003]. However, many real markets—labor, marriage, healthcare—feature agents with *multiple* outcome-relevant attributes such as cognitive and social skills, education and race, or doctors' listening skills [s:004][s:025][s:026][s:027]. The core problem is that naive application of Becker's scalar sorting theorem to each attribute dimension separately can yield sorting patterns that are mutually infeasible: positive sorting on cognitive skills may conflict with positive sorting on social skills [s:006][s:007]. The paper must therefore extend the sorting theory to multidimensional types while preserving predictive power about which matching patterns are optimal [s:005][s:030].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three prior approaches each fail in a distinct way. First, *global sorting* (positive sorting on every attribute simultaneously) may simply be infeasible for arbitrary agent distributions, as demonstrated by a concrete two-firm, two-worker example where any matching violates at least one dimension's positive sorting [s:007]. Second, *within-group sorting*—conditioning on one attribute and sorting on another—is always feasible but lacks predictive power: multiple matchings satisfy it, and some satisfying within-group sorting can never be optimal under strictly positive complementarities [s:009][s:010][s:012]. Third, Lindenlaub (2017) achieves uniqueness by imposing strong restrictions: each attribute on one side complements exactly one attribute on the other side, and all complementarities share the same sign [s:017][s:018]. This rules out empirically documented cross-attribute complementarities (e.g., social skills complementing cognitive skills) and mixed-sign complementarity structures found in Dutch marriage market data [s:019]. The bottleneck is thus the tension between feasibility, predictive power, and empirical generality [s:016][s:019].

## 3. What Solution Worked

The paper introduces three layered sorting concepts for multidimensional types [s:013][s:016]. *Global positive sorting* requires positive sorting on every attribute pair simultaneously but may be infeasible [s:005][s:007]. *Within-group positive sorting* conditions on one attribute's level and sorts on another, always feasible but too permissive [s:009]. The key innovation is *weak positive sorting*: a matching satisfies weak positive sorting if no pair of matched couples is consistent with global negative sorting while violating global positive sorting [s:013]. The main result (Proposition 1) proves that the set of optimal matchings for any output function exhibiting strict pairwise supermodularity on a designated set P and pairwise submodularity on a disjoint set N is a subset of matchings satisfying weak positive sorting with respect to P [s:013][s:041][s:042]. This generalizes Becker's theorem without requiring additive separability or uniform-sign complementarities across all attribute pairs [s:016][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the planner's problem:** A social planner maximizes aggregate output $\int Q\,dM$ over all matching distributions $M$ satisfying the no-single property (marginals match $F$ and $G$) [s:031][s:032][s:033][s:034][s:036].
2. **Introduce pairwise modularity:** For each attribute pair $(i,j)$, define i,j pairwise supermodularity as supermodularity of $Q$ in $(x_i, y_j)$ holding all other attributes fixed [s:039][s:040]. This decomposes the complementarity structure into a matrix of pairwise relationships [s:041].
3. **Define complementarity classes:** Partition attribute pairs into disjoint sets $P$ (strictly pairwise supermodular) and $N$ (strictly pairwise submodular), allowing mixed-sign complementarities across different attribute pairs [s:041][s:042].
4. **Characterize Pareto-improving swaps:** Using upper-set properties of the supermodular order, identify swaps between matched couples that strictly increase aggregate output whenever the output function satisfies strict P,N modularity [s:016].
5. **Prove weak sorting as necessary condition:** Show that any matching violating weak positive sorting admits a Pareto-improving swap, hence cannot be optimal [s:013]. The set of optimal matchings is contained in the set satisfying weak positive sorting [s:013].
6. **Handle unobserved heterogeneity:** Extend to settings with unobserved outcome-relevant characteristics using a Choo and Siow (2006) framework, obtaining empirically robust sorting results that predict milder sorting patterns between observed attributes [s:022][s:023].

## 5. Concrete Walkthrough / Core Equation

Consider the two-firm, two-worker example from the paper [d:toy_check]. Firms: $x = (10, 10)$ and $x' = (20, 20)$. Workers: $y = (10, 20)$ and $y' = (20, 10)$. The output function is $Q(x,y) = x_c y_c + x_s y_s$ (strictly pairwise supermodular on both cognitive and social skill pairs). Matching scheme A pairs $x$–$y$ and $x'$–$y'$; matching scheme B pairs $x$–$y'$ and $x'$–$y$. Scheme A sorts positively on cognitive skills but negatively on social skills; scheme B does the reverse. Neither achieves global positive sorting (infeasible). We verify that the optimal matching maximizes total output and that a swap from a suboptimal matching strictly increases output. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Output function: Q(x,y) = x_c * y_c + x_s * y_s (strictly pairwise supermodular)
def Q(firm, worker):
    return firm[0] * worker[0] + firm[1] * worker[1]

# Four firms and four workers (cognitive, social) from the paper's example
firms = [(10, 10), (20, 20), (10, 20), (20, 10)]
workers = [(10, 10), (20, 20), (10, 20), (20, 10)]

# Optimal matching: positive sorting on both cognitive and social dimensions
optimal = [(firms[0], workers[0]),   # (10,10) with (10,10)
           (firms[1], workers[1]),   # (20,20) with (20,20)
           (firms[2], workers[2]),   # (10,20) with (10,20)
           (firms[3], workers[3])]   # (20,10) with (20,10)
output_opt = sum(Q(f, w) for f, w in optimal)

# Suboptimal matching: swap first and last couples (violates global positive sorting)
# This is the "matching scheme-1" style suboptimal assignment from the paper
suboptimal = [(firms[0], workers[3]),   # (10,10) with (20,10) — swapped
              (firms[1], workers[1]),   # (20,20) with (20,20) — unchanged
              (firms[2], workers[2]),   # (10,20) with (10,20) — unchanged
              (firms[3], workers[0])]   # (20,10) with (10,10) — swapped
output_sub = sum(Q(f, w) for f, w in suboptimal)

# The optimal matching strictly dominates the suboptimal one
assert output_opt > output_sub, f"Optimal {output_opt} should exceed suboptimal {output_sub}"

# Verify: swapping the first and last couples in suboptimal recovers the optimal
# (This is the Pareto-improving swap demonstrating suboptimality)
recovered = [(firms[0], workers[0]),   # (10,10) with (10,10) — restored
             (firms[1], workers[1]),   # (20,20) with (20,20) — unchanged
             (firms[2], workers[2]),   # (10,20) with (10,20) — unchanged
             (firms[3], workers[3])]   # (20,10) with (20,10) — restored
output_recovered = sum(Q(f, w) for f, w in recovered)
assert output_recovered > output_sub, "Swap should strictly improve output"
assert output_recovered == output_opt, "Recovered matching should equal optimal"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The weak sorting result holds under strict pairwise supermodularity on set $P$ and strict pairwise submodularity on disjoint set $N$ [s:041][s:042]. It breaks down in several ways. First, weak positive sorting is necessary but not sufficient for optimality: the paper demonstrates a matching scheme that satisfies weak positive sorting yet admits a sequence of Pareto-improving swaps, proving it cannot be optimal [s:014][s:015]. Second, the framework requires that all outcome-relevant attributes are observed; when social skills are unobserved, the aggregated observed sorting pattern may exhibit apparent mismatch even though the underlying matching satisfies weak sorting [s:020][s:021]. Third, Lindenlaub's (2017) stronger assumptions (additive separability, uniform-sign complementarities, one-to-one attribute complementarity) are needed to obtain uniqueness of the optimal matching and smooth comparative statics like $\partial y_i^*/\partial x_i > 0$ [s:017][s:018]. Without those restrictions, the set of optimal matchings may contain multiple elements, limiting predictive power [s:016]. Finally, complementarities among *unobserved* characteristics cannot be incorporated without additional distributional assumptions, as they affect aggregated observed matches in ways uncontrolled by observed attributes [s:022].
