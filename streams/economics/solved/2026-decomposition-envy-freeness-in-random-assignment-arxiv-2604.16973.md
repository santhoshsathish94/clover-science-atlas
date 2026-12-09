---
schema_version: '2.1'
id: ARXIV-2604.16973
kind: solved_problem
title: Decomposition Envy-Freeness in Random Assignment
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: c7b2013ebe71a5efc92cbfcde612aaac3b25c7adc1cf9a5d582ac6bb4e0a7908
one_sentence_insight: A fair assignment matrix can decompose into deterministic lotteries
  where envy probability reaches 2/3, but a symmetric construction guarantees envy
  probability at most 1/2 for up to three agents or two preference types.
the_trick: Subtract the minimum matrix entry from every cell, spread that minimum
  uniformly across all six permutations at weight p*/2 each, then uniquely decompose
  the remaining sparse residual—this symmetrization caps envy probability at 1/2 for
  three agents. For two-type instances, iteratively subtract symmetric permutation
  families built from cyclic shifts and reflections, eliminating at least one type-object
  pair per step until the matrix is exhausted.
counterfactual: Without the symmetric subtraction-and-spread construction, standard
  Birkhoff decomposition concentrates probability on cyclic permutations that produce
  envy probability of 2/3, far exceeding the 1/2 threshold. The assignment matrix
  alone cannot distinguish these decompositions, so fairness failures remain invisible
  unless the decomposition itself is controlled.
enabling_conditions:
- Bistochasticity of the assignment matrix (row and column sums equal 1)
- SD-EF constraints providing lower bounds on diagonal and cumulative entries
- At most three agents or at most two distinct preference types
- Symmetry of the permutation family (cyclic shifts and reflections) ensuring equal
  envy probability across same-type agents
problem_structure:
  objects: Bistochastic assignment matrices (probability each agent receives each
    object), their decompositions into convex combinations of permutation matrices,
    and agent preference orderings over objects.
  unknown: Whether a given SD-EF assignment matrix admits at least one decomposition
    where every pairwise envy probability is at most 1/2 (Dec-EF decomposability).
  constraints: The matrix must be bistochastic (rows and columns sum to 1) and satisfy
    SD-EF inequalities (each agent's row stochastically dominates every other agent's
    row). Decompositions must be convex combinations of permutation matrices summing
    to the original matrix.
  objective: Prove that every SD-EF assignment matrix is EF-decomposable (admits a
    Dec-EF decomposition) within the restricted regimes of n ≤ 3 agents or at most
    two preference types.
  regime: Finite random assignment problems with small agent counts (n ≤ 3) or restricted
    preference diversity (≤ 2 types); the general case of n ≥ 4 agents with 3+ preference
    types remains open.
  invariants: Row and column sums of the assignment matrix are conserved at 1 throughout
    decomposition steps. The envy probability threshold of 1/2 is tight and cannot
    be lowered when all agents share identical preferences.
failed_attempts:
- approach: Treating the assignment matrix as the complete fairness story (Bogomolnaia–Moulin
    framework)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The standard framework declared that two probability distributions
    over deterministic assignments yielding the same bistochastic matrix "will not
    be distinguished," so no one investigated whether a fair decomposition even exists
    for a given SD-EF matrix.
  span: s:004
- approach: Standard Birkhoff decomposition minimizing the number of deterministic
    assignments
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Birkhoff's algorithm concentrates probability mass on a small set
    of permutations, which in the cyclic three-agent example places weight 1/3 on
    each of three cyclic permutations, yielding envy probability 2/3 instead of the
    achievable 1/2.
  span: s:006
operator_interface:
  requires:
  - A bistochastic assignment matrix satisfying the relevant stochastic-dominance
    fairness constraints
  - Either at most three agents or at most two distinct preference types among agents
  - Known preference ordering for each agent type over objects
  produces:
  - A convex decomposition of the bistochastic matrix into permutation matrices where
    every pairwise envy probability is at most one-half
  - A bounded number of permutations in the decomposition (at most 4rs(n+1) for two-type
    instances)
  conflicts_with:
  - Four or more agents with three or more distinct preference types (general case
    unresolved)
  - Instances where the bistochastic matrix fails stochastic-dominance envy-freeness
    (no guarantee)
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Decompose a constrained bistochastic matrix into a uniform-weight
    symmetric permutation family plus a residual sparse decomposition, ensuring all
    pairwise comparison probabilities remain bounded by a tight threshold.

    '
  before_state: 'A bistochastic matrix satisfying stochastic-dominance fairness constraints,
    with no guarantee that any of its convex decompositions into permutation matrices
    keeps pairwise envy probability below one-half.

    '
  obstacle: 'The Birkhoff–von Neumann decomposition of a bistochastic matrix is non-unique;
    standard algorithms minimize the number of permutations used, which can concentrate
    probability mass on asymmetric permutations that drive pairwise envy probability
    above the tight 1/2 threshold.

    '
  transformation: '(1) Identify the minimum entry p* of the matrix. (2) Subtract p*
    from every entry and assign weight p*/2 uniformly to each of the full symmetric
    group''s permutation matrices (all n! permutations for n≤3, or cyclic-shift-plus-reflection
    families for two-type instances). (3) Uniquely decompose the residual (which now
    has at least one zero entry, reducing to a smaller subproblem). (4) For two-type
    instances, iterate: at each step subtract a scaled symmetric permutation family,
    eliminating at least one type-object pair, for at most n+1 steps.

    '
  invariant_exploited: 'Full symmetric-group invariance (or cyclic-shift-plus-reflection
    invariance within type blocks) guarantees that every ordered pair of agents is
    treated identically by the uniform permutation family, forcing pairwise envy probability
    to exactly 1/2 by symmetry; the residual decomposition then only adds non-negative
    corrections that cannot exceed the 1/2 bound when combined with the stochastic-dominance
    constraints.

    '
  cost_paid: 'For three agents: exhaustive case analysis over all positions where
    the minimum entry can occur (up to 9 cases), each requiring algebraic verification
    against the constraint system. For two types: the decomposition may use up to
    4rs(n+1) permutations, which grows with the number of agents and type-block sizes.

    '
  preconditions:
  - The input matrix must be bistochastic (all row and column sums equal 1)
  - The input matrix must satisfy stochastic-dominance envy-freeness constraints (row-wise
    cumulative dominance inequalities)
  - Either at most three agents or at most two distinct preference types
  failure_modes:
  - For four or more agents with three or more distinct preference types, no constructive
    decomposition guaranteeing envy probability ≤ 1/2 is known
  - If the input matrix violates stochastic-dominance envy-freeness, the algebraic
    case analysis breaks down and envy probability bounds cannot be established
  - The 1/2 threshold is tight and cannot be lowered; instances with identical preferences
    force some pair to envy with probability exactly 1/2
sources:
- id: ARXIV-2604.16973
  title: Decomposition Envy-Freeness in Random Assignment
  url: https://arxiv.org/abs/2604.16973
solves:
- P-decomposition-envy-freeness-in-random-assignment
uses:
- symmetric-permutation-family-decomposition
- minimum-entry-subtraction-and-uniform-spread
- iterative-type-object-pair-elimination
- exhaustive-case-analysis-under-constraint-system
breaks_obstacle:
- decomposition-ambiguity-violates-fairness
- standard-birkhoff-minimizes-support-not-equity
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 53.44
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
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An SD-EF assignment matrix can admit a decomposition where agents envy each other with high probability, but a carefully constructed decomposition always achieves envy probability at most $1/2$ when there are at most three agents or at most two distinct preference types [s:001][s:007].
- **The Trick:** Subtract the minimum entry $p^*$ from every entry of the matrix, distribute it uniformly across all six permutations at weight $p^*/2$ each, then decompose the remaining sparse matrix uniquely—this guarantees Dec-EF for $n \le 3$ [s:021]. For two-type instances, iteratively subtract symmetric permutation families built from cyclic shifts and reflections, eliminating at least one type-object pair per step [s:038][s:039].
- **Counterfactual:** Without this construction, standard Birkhoff decomposition algorithms minimize the number of deterministic assignments but can produce decompositions where envy probability reaches $2/3$, far exceeding the $1/2$ threshold [s:005][s:006].

## 1. What Was the Problem?
In random assignment, fairness is typically captured by stochastic-dominance envy-freeness (SD-EF), which constrains the assignment matrix—the probability each agent receives each object [s:003]. However, SD-EF depends only on this matrix, not on how the matrix decomposes into a distribution over deterministic assignments [s:004]. The Birkhoff–von Neumann theorem guarantees every bistochastic matrix can be written as a convex combination of permutation matrices, but this decomposition is generally not unique [s:004][s:008]. The critical problem: different decompositions of the same SD-EF matrix can produce wildly different envy experiences. In a three-agent cyclic example, one decomposition yields envy probability $2/3$ while another yields only $1/2$ [s:005]. The literature focused overwhelmingly on assignment matrices, leaving the decomposition choice unexamined despite its crucial role in actual fairness [s:004][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was treating the assignment matrix as the complete story. Bogomolnaia and Moulin wrote that "two probability distributions over deterministic assignments resulting in the same bistochastic matrix will not be distinguished" [s:004]. This view meant no one asked whether a fair decomposition exists for a given SD-EF matrix. Standard decomposition algorithms like Birkhoff's minimize the number of deterministic assignments used, which can concentrate probability mass on envy-inducing permutations [s:006]. The cyclic example shows this concretely: putting probability $1/3$ on each of three cyclic permutations gives envy probability $2/3$, while spreading probability $1/6$ across all six permutations gives envy probability $1/2$ [s:005]. The gap between weak SD-EF and Dec-EF is real: a weak SD-EF matrix may have a unique decomposition that violates Dec-EF (Example 2), and conversely a Dec-EF random assignment may correspond to a matrix failing weak SD-EF (Example 3) [s:012][s:013][s:014].

## 3. What Solution Worked
The paper introduces decomposition envy-freeness (Dec-EF): a random assignment satisfies Dec-EF if for every pair of agents $i, i'$, the probability that $i$ envies $i'$ in a drawn deterministic assignment is at most $1/2$ [s:010]. An assignment matrix is EF-decomposable if it admits at least one Dec-EF decomposition [s:011]. The main results prove two sufficient conditions: (1) for $n \le 3$ agents, every SD-EF assignment matrix is EF-decomposable [s:019], and (2) for instances with at most two distinct preference types, every SD-EF assignment matrix is EF-decomposable [s:029]. For three agents, the construction subtracts the minimum entry $p^*$, distributes it uniformly across all six permutations, then uniquely decomposes the residual [s:021]. For two types, the construction iteratively subtracts symmetric permutation families built from cyclic shifts and vertical reflections of a base permutation, guaranteeing at most $4rs(n+1)$ permutations in the final decomposition [s:034]–[s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define Dec-EF:** For every pair $(i, i')$, envy probability $\le 1/2$. The threshold $1/2$ is tight—when all agents share the same preference, some pair must envy with probability $\ge 1/2$ [s:010].
2. **Three-agent construction:** Let $p^* = \min_{i,j} p_{ij}$. Subtract $p^*$ from every entry, assign weight $p^*/2$ to each of the six permutation matrices, then decompose the residual (which has at least one zero entry) uniquely [s:021].
3. **Case analysis on minimum entry position:** For each position where $p^*$ occurs (e.g., $p_{11}$, $p_{12}$, $p_{21}$, etc.), compute envy probabilities explicitly using SD-EF constraints like $p_{11} \ge \max\{p_{21}, p_{31}, 1/3\}$ and $p_{11} + p_{12} \ge \max\{p_{21}+p_{22}, p_{31}+p_{32}, 2/3\}$ [s:022].
4. **Verify envy bounds:** In each case, algebraic manipulation using bistochasticity (row/column sums equal 1) and SD-EF inequalities shows envy probability $\le 1/2$. For example, when $p_{12} = p^*$, agent 1 envies agent 2 with probability $1 - p_{11}/2 - (p_{11}+p_{12})/2 \le 1 - (1/3)/2 - (2/3)/2 = 1/2$ [s:025].
5. **Two-type construction:** Group agents by preference type. Build a family $\mathcal{Q}$ of $2r \cdot 2s$ permutation matrices via cyclic shifts and reflections within each type block [s:035][s:036]. Iteratively subtract scaled versions of $\sum_{Q' \in \mathcal{Q}} Q'$ from $P$, eliminating at least one type-object pair per step, for at most $n+1$ steps [s:038][s:039].
6. **Symmetry ensures same-type Dec-EF:** The cyclic shift and reflection symmetry guarantees that for same-type agents, envy probability is exactly $1/2$ [s:037].
7. **Cross-type envy bound:** For first-type agent $i_1$ and second-type agent $i_2$, compute envy probability by summing over all object subsets $S$ allocated to first-type agents, using the $1/(rs)$ conditional probability from symmetry [s:041].

## 5. Concrete Walkthrough / Core Equation
Consider the three-agent cyclic example from the paper: all agents have preference $a \succ b \succ c$ [s:005]. The uniform assignment matrix gives each agent each object with probability $1/3$. [d:toy_check]

**Decomposition 1 (cyclic, fails Dec-EF):** Probability $1/3$ on each of three cyclic permutations: $(1:a, 2:b, 3:c)$, $(1:b, 2:c, 3:a)$, $(1:c, 2:a, 3:b)$. Agent 2 envies agent 1 in two of three cases (when agent 1 gets $a$ and agent 2 gets $b$ or $c$), giving envy probability $2/3$ [s:005].

**Decomposition 2 (uniform, satisfies Dec-EF):** Probability $1/6$ on each of all six permutations. By symmetry, agent 2 envies agent 1 with probability exactly $1/2$ [s:005].

```python
# [d:toy_check]
import numpy as np
from itertools import permutations

# All 6 permutations for 3 agents, 3 objects
perms = list(permutations(range(3)))

# Decomposition 1: cyclic (fails Dec-EF)
cyclic_perms = [(0,1,2), (1,2,0), (2,0,1)]  # agent i gets object perm[i]
envy_count_cyclic = 0
for perm in cyclic_perms:
    # Check if agent 1 envies agent 0 (preference: 0 > 1 > 2)
    if perm[1] > perm[0]:  # agent 1's object worse than agent 0's
        envy_count_cyclic += 1
envy_prob_cyclic = envy_count_cyclic / 3
assert envy_prob_cyclic == 2/3, f"Expected 2/3, got {envy_prob_cyclic}"

# Decomposition 2: uniform over all 6 (satisfies Dec-EF)
envy_count_uniform = 0
for perm in perms:
    if perm[1] > perm[0]:
        envy_count_uniform += 1
envy_prob_uniform = envy_count_uniform / 6
assert envy_prob_uniform == 0.5, f"Expected 0.5, got {envy_prob_uniform}"

print(f"Cyclic decomposition envy probability: {envy_prob_cyclic}")
print(f"Uniform decomposition envy probability: {envy_prob_uniform}")
```

## 6. Verification & Where It Breaks
The three-agent theorem relies on exhaustive case analysis over which entry achieves the minimum $p^*$, with each case verified using SD-EF constraints and bistochasticity [s:022]–[s:028]. The two-type theorem uses iterative symmetric decomposition, guaranteed to terminate in at most $n+1$ steps because each step eliminates at least one type-object pair [s:039]. However, the general case ($n \ge 4$ agents with three or more distinct preferences) remains open—the paper does not prove that every SD-EF assignment matrix is EF-decomposable in this setting [s:007]. The construction for two types produces at most $4rs(n+1)$ permutations, which may be large for many agents [s:040]. Random priority (RP) always satisfies Dec-EF by its natural construction, but RP's assignment matrix may violate SD-EF [s:016][s:017][s:018]. The Dec-EF threshold of $1/2$ is tight and cannot be lowered—when all agents share the same preference, any random assignment must have some pair envying with probability $\ge 1/2$ [s:010].
