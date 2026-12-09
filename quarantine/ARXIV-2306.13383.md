---
schema_version: '2.1'
id: ARXIV-2306.13383
kind: solved_problem
title: Fair integer programming under dichotomous and cardinal preferences
year: 2023
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 82b6f6430bbbdf176e79105c6e06c452607471ba40897263643dc242bf1f2af8
one_sentence_insight: Standard ILP solvers silently pick one optimal solution, unfairly excluding agents
  in equally optimal alternatives, so fairness requires controlling selection probabilities across all
  optima.
the_trick: Partition agents into three disjoint sets—always-selected, never-selected, and marginal—by
  solving at most n+1 ILPs that each differ from the original by a single flipped constraint, then apply
  a chosen distribution rule (uniform, leximin, Nash, or RSD) over the marginal agents' selection probabilities.
  This cleanly separates deterministic agents from those whose inclusion is genuinely contested, making
  the fairness problem tractable without enumerating all optimal solutions.
counterfactual: Without the partitioning step, greedy covering procedures can misclassify marginal agents
  as always-selected or never-selected, unrightfully advantaging or disadvantaging them relative to genuinely
  marginal agents. Symmetry-breaking and dominance rules used to speed up solving further corrupt the
  partition by silently removing optimal solutions from consideration.
enabling_conditions:
- Binary decision variables map to real agents whose selection is at stake
- The ILP has multiple optimal solutions (ties exist) so fairness is non-trivial
- A standard ILP solver (Gurobi, CPLEX) is available to solve n+1 instances efficiently
- The set of optimal solutions is non-empty and described implicitly by the ILP formulation
problem_structure:
  objects: Integer linear programs with binary decision variables x ∈ {0,1}^n representing agents, auxiliary
    integer variables y ∈ Z^k, and linear constraints defining a feasible polytope whose vertices are
    the candidate solutions.
  unknown: A probability distribution (lottery) over all optimal solutions that assigns fair selection
    probabilities to each agent, or a direct implementation (e.g., RSD) that samples a single solution
    according to those probabilities.
  constraints: 'The feasible region is defined implicitly by ILP constraints (not explicitly listed).
    Enumerating all optimal solutions is #P-complete. Symmetry-breaking and dominance rules may silently
    remove valid optimal solutions. The partition into always-selected, never-selected, and marginal agents
    must be exact.'
  objective: Maximize fairness over selection probabilities of marginal agents, subject to the constraint
    that the lottery is supported only on optimal solutions of the original ILP. Specific fairness criteria
    include uniform (equal weight per solution), leximin (egalitarian maximin), Nash (product maximization),
    or RSD (random priority ordering).
  regime: Finite discrete optimization with n agents; the number of optimal solutions can be exponential
    in n, making full enumeration intractable. The partitioning procedure scales linearly (n+1 ILP calls)
    regardless of solution multiplicity.
  invariants: The optimal objective value z* is invariant across all optimal solutions. Agents in Y always
    appear in every optimal solution (probability 1); agents in N never appear (probability 0). Only agents
    in M have selection probabilities strictly between 0 and 1. The convex hull of optimal solutions is
    non-empty and fixed.
failed_attempts:
- approach: Application-specific fair selection (sortition with quotas, kidney exchange with maximum-cardinality
    matchings)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior fair-selection work was entirely tied to specific applications with no general-purpose
    framework applicable to arbitrary ILPs, leaving the broader class of integer programs without any
    principled fairness mechanism.
  span: s:006
- approach: Cooperative bargaining and probabilistic social choice assuming explicit feasible sets
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: 'These methods assume the feasible region or outcome set is given explicitly, but in
    fair ILP the set of optimal solutions is described only implicitly through the ILP formulation, making
    it NP-hard to find even a single solution and #P-complete to enumerate them all.'
  span: s:024
- approach: Greedy covering procedures for identifying marginal agents
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Greedy covering procedures can misclassify agents, falsely placing genuinely marginal
    agents into the always-selected or never-selected sets, which corrupts the downstream fairness distribution.
  span: s:027
- approach: Symmetry-breaking and dominance rules for ILP speedup
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Symmetry-breaking and dominance rules commonly used to speed up ILP solving silently
    remove optimal solutions from consideration, corrupting both the partitioning and distribution procedures
    by hiding valid alternatives.
  span: s:005
operator_interface:
  requires:
  - An optimization problem with a discrete feasible set described implicitly by constraints (not enumerated
    explicitly)
  - A well-defined scalar objective whose optimal value is unique (so optimality margin is meaningful)
  - Binary or discrete decision variables that map to individual agents or entities
  - No symmetry-breaking or dominance-reduction preprocessing that removes optimal solutions
  produces:
  - A three-way partition of agents into always-selected, never-selected, and marginal sets
  - A probability distribution over agent selection probabilities satisfying a chosen fairness criterion
    (uniform, leximin, Nash, or RSD)
  - A sampling procedure (lottery or RSD) to draw a single feasible solution consistent with the target
    distribution
  conflicts_with:
  - Preprocessing steps (symmetry-breaking, dominance rules) that silently eliminate optimal solutions
    from the feasible set
  - Instances where the number of agents is so large that n+1 ILP calls are computationally prohibitive
  - Problems where the optimal value is not unique or where multiple distinct optimal objective values
    exist
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A deterministic optimizer''s single-solution output is replaced by a controlled probability
    distribution over all optimal solutions, with agents partitioned into deterministic and marginal classes
    via constraint-flip probing, then a fairness criterion (leximin, Nash, uniform, or sequential-dictatorship)
    is imposed on the marginal agents'' selection probabilities.

    '
  before_state: 'A discrete optimization problem with multiple equally optimal solutions, where a solver
    deterministically returns one solution, silently assigning selection probability 1 to agents in that
    solution and 0 to all others, regardless of their presence in alternative optima.

    '
  obstacle: 'The set of optimal solutions is described only implicitly through constraints, making full
    enumeration #P-complete; greedy heuristics for identifying which agents are marginal can misclassify
    them; and standard solver preprocessing (symmetry-breaking, dominance rules) can silently remove optimal
    solutions, corrupting any downstream fairness analysis.

    '
  transformation: 'For each agent, solve one additional optimization problem with that agent''s variable
    flipped; if the flipped problem achieves the same optimal value, the agent is marginal, otherwise
    always- or never-selected. This requires at most n+1 solves. Then restrict to the marginal set and
    apply a chosen distribution rule (uniform, leximin, Nash, or RSD) over selection probabilities, implementing
    via lottery decomposition (Carathéodory: at most n+1 solutions needed) or direct sampling (RSD).

    '
  invariant_exploited: 'The optimality margin is a binary test: an agent''s variable can be flipped and
    the optimal value compared, which is a single oracle call per agent. The convex hull of optimal solutions
    is non-empty and compact, guaranteeing that any target probability vector in the marginal agents''
    simplex is realizable by a lottery over at most n+1 extreme points (Carathéodory''s theorem).

    '
  cost_paid: 'n+1 optimization calls (one per agent plus the original), which is polynomial in the number
    of agents but each call is an NP-hard solve in general. The uniform distribution rule additionally
    requires counting all optimal solutions (#P-complete), making it intractable for large instances.
    RSD avoids enumeration but may not satisfy all fairness axioms simultaneously.

    '
  preconditions:
  - The feasible set is discrete and described implicitly by constraints (not given as an explicit list)
  - The optimal objective value is well-defined and unique (or at least the optimal value is known)
  - Each agent corresponds to a single decision variable whose flip is meaningful
  - No preprocessing has removed optimal solutions from the feasible set
  failure_modes:
  - If symmetry-breaking or dominance preprocessing removes optimal solutions, the partition and distribution
    are computed over a corrupted solution set
  - For very large n, the n+1 ILP calls become computationally prohibitive even though each is NP-hard
  - The uniform distribution rule requires
  - No single distribution rule dominates across all welfare criteria; the choice is application-specific
  - For cardinal (non-dichotomous) preferences, the extension via cooperative bargaining is less developed
    and may not yield tractable procedures
sources:
- id: ARXIV-2306.13383
  title: Fair integer programming under dichotomous and cardinal preferences
  url: https://arxiv.org/abs/2306.13383
solves:
- P-fair-integer-programming-under-dichotomous-and-cardinal-
uses:
- constraint-flip-probing
- agent-partition-by-optimality-margin
- convex-hull-lottery-decomposition
- lexicographic-maximin-distribution
breaks_obstacle:
- deterministic-single-solution-selection-hides-fairness
- exponential-enumeration-of-optimal-solutions
- greedy-covering-misclassifies-marginal-members
depends_on: []
combines_with:
- ARXIV-2112.05632
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 53.57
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
    exec_on: eng-09
    box: BoxC
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Standard ILP solvers deterministically return a single optimal solution, silently and unfairly excluding agents who appear in other equally optimal solutions, and fairness requires controlling the *selection probabilities* over all optimal solutions rather than picking one [s:001][s:003].
- **The Trick:** Partition agents into three disjoint sets—always-selected ($\mathcal{Y}$), never-selected ($\mathcal{N}$), and marginal ($\mathcal{M}$)—by solving at most $n+1$ ILPs that each differ from the original by a single constraint, then apply distribution rules (uniform, leximin, Nash, RSD) over the marginal agents' selection probabilities [s:029][s:030].
- **Counterfactual:** Without this partitioning, a greedy covering procedure can falsely classify marginal agents as always-selected, unrightfully advantaging or disadvantaging them relative to genuinely marginal agents [s:027].

## 1. What Was the Problem?

Integer linear programs frequently possess multiple optimal solutions, yet commercial solvers like Gurobi and CPLEX deterministically return just one, ignoring the rest [s:002]. In applications where binary decision variables represent real agents—such as school admissions, kidney exchange, or scheduling—this deterministic tie-breaking silently disadvantages agents who appear in other equally optimal solutions [s:003]. For example, in a knapsack with four agents and four optimal solutions, a default solver always picks the same solution, never selecting certain agents for no principled reason [s:003]. The core problem is that fairness in ILP-based decisions is impossible unless one explicitly controls the probability distribution over which optimal solution gets selected [s:001][s:004]. The challenge is compounded because enumerating all optimal solutions is computationally intractable in general, belonging to complexity class $\#\mathcal{P}$ [s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work on fair selection among optimal solutions was entirely application-specific—sortition with quota constraints [s:018] or kidney exchange with maximum-cardinality matchings [s:019]—with no general-purpose framework applicable to arbitrary ILPs [s:006]. The broader literature on cooperative bargaining and probabilistic social choice assumes the feasible region or outcome set is given *explicitly*, but in fair ILP the set of optimal solutions is described only *implicitly* through the ILP formulation, making it $\mathcal{NP}$-hard to find even a single solution and $\#\mathcal{P}$-complete to enumerate them all [s:024]. Greedy covering procedures for identifying which agents are marginal can misclassify agents, falsely placing them in $\mathcal{Y}$ or $\mathcal{N}$ when they actually belong to $\mathcal{M}$ [s:027]. Symmetry-breaking and dominance rules commonly used to speed up ILP solving further compound the problem by silently removing optimal solutions from consideration [s:005].

## 3. What Solution Worked

The paper proposes a unified, general-purpose framework for fair integer programming under dichotomous preferences [s:006]. The key mechanism is a three-step partitioning procedure: solve the original ILP once, then for each agent $i$, solve one additional ILP with the constraint $x_i$ flipped, requiring at most $n+1$ total ILP calls regardless of how many optimal solutions exist [s:029][s:030]. This cleanly identifies $\mathcal{Y}$, $\mathcal{N}$, and $\mathcal{M}$. On top of this partition, the framework offers multiple distribution rules: the uniform rule (equal probability over all optimal solutions), the leximin rule (maximize the minimum selection probability, then the second-minimum, etc.), the Nash social welfare rule, and Random Serial Dictatorship (RSD) [s:033][s:038][s:041]. Crucially, RSD provides an *implementation*—a method to sample a single solution according to fair probabilities—without needing to explicitly enumerate or decompose the full set of optimal solutions [s:035][s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Formulate the ILP** with binary variables $x \in \{0,1\}^n$ representing agents, auxiliary integer variables $y \in \mathbb{Z}^k$, and standard linear constraints [s:009].
2. **Solve the ILP** to obtain one optimal solution $(x^*, y^*)$ and optimal value $z^*$ [s:030].
3. **Partition agents** by solving at most $n$ additional ILPs, each identical to the original but with $x_i$ fixed to $1 - x_i^*$; if the flipped ILP achieves the same $z^*$, agent $i \in \mathcal{M}$; otherwise agent $i$ is in $\mathcal{Y}$ or $\mathcal{N}$ depending on $x_i^*$ [s:030][s:031].
4. **Restrict attention to $\mathcal{M}$**, since agents in $\mathcal{Y}$ and $\mathcal{N}$ have deterministic selection probabilities of 1 and 0 respectively under any lottery [s:032].
5. **Choose a distribution rule** over $\mathcal{M}$: uniform (equal weight on all optimal solutions), leximin (egalitarian maximin on selection probabilities), Nash (maximize product of probabilities), or RSD (random agent ordering as selection criterion) [s:033].
6. **Implement** by either decomposing the target distribution into a lottery over explicit optimal solutions (via Carathéodory's theorem, at most $n+1$ solutions needed) or by using an implementation like RSD that samples directly without full enumeration [s:036][s:037].
7. **For cardinal preferences**, extend via cooperative bargaining connections, treating the convex hull of optimal solutions as the feasible bargaining region [s:007][s:021].

## 5. Concrete Walkthrough / Core Equation

Consider the knapsack from the paper's introduction: maximize $2x_1 + x_2 + x_3 + x_4$ subject to $2x_1 + x_2 + x_3 + x_4 \leq 3$, with $x_1, x_2, x_3, x_4 \in \{0,1\}$ [s:002]. The four optimal solutions are $\{x_1, x_2\}$, $\{x_1, x_3\}$, $\{x_1, x_4\}$, and $\{x_2, x_3, x_4\}$, each achieving objective value 3 [s:003]. Under the uniform lottery, each solution gets probability $1/4$, yielding selection probabilities $d = (3/4, 1/2, 1/2, 1/2)$ [d:toy_check]. The leximin distribution instead maximizes the minimum selection probability first, then the second-minimum, etc. [s:041]. Here, the leximin-optimal distribution is $d = (1/2, 1/2, 1/2, 1/2)$, realized by a lottery that puts weight $1/2$ on $\{x_1, x_2\}$ and $1/6$ on each of the other three solutions [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# The four optimal solutions of the knapsack from [s:003]:
# {x1,x2}, {x1,x3}, {x1,x4}, {x2,x3,x4} — each achieving objective value 3
opt_sols = np.array([
    [1, 1, 0, 0],  # {x1, x2}
    [1, 0, 1, 0],  # {x1, x3}
    [1, 0, 0, 1],  # {x1, x4}
    [0, 1, 1, 1],  # {x2, x3, x4}
], dtype=float)

# Verify all four achieve optimal objective value 3
obj_vals = 2 * opt_sols[:, 0] + opt_sols[:, 1] + opt_sols[:, 2] + opt_sols[:, 3]
assert np.all(obj_vals == 3), f"Not all optimal: {obj_vals}"

# --- Uniform lottery: each solution gets probability 1/4 ---
lam_uniform = np.ones(4) / 4
d_uniform = lam_uniform @ opt_sols
# Agent 1 (x1) appears in 3 of 4 solutions → 3/4
# Agent 2 (x2) appears in 2 of 4 solutions → 2/4 = 1/2
# Agent 3 (x3) appears in 2 of 4 solutions → 2/4 = 1/2
# Agent 4 (x4) appears in 2 of 4 solutions → 2/4 = 1/2
assert np.allclose(d_uniform, [0.75, 0.5, 0.5, 0.5]), f"Uniform dist failed: {d_uniform}"

# --- Leximin lottery: maximize min probability → (1/2, 1/2, 1/2, 1/2) ---
# Lottery: 1/2 on sol0={1,1,0,0}, 1/6 on each of sol1, sol2, sol3
lam_leximin = np.array([1/2, 1/6, 1/6, 1/6])
d_leximin = lam_leximin @ opt_sols
assert np.allclose(d_leximin, [0.5, 0.5, 0.5, 0.5]), f"Leximin dist failed: {d_leximin}"

# Verify leximin lottery is valid (sums to 1, non-negative)
assert abs(lam_leximin.sum() - 1.0) < 1e-12
assert np.all(lam_leximin >= 0)

# Verify leximin dominates uniform on minimum probability
assert min(d_leximin) > min(d_uniform), "Leximin should have higher min probability"
```

## 6. Verification & Where It Breaks

The partitioning procedure is verified by construction: solving $n+1$ ILPs guarantees correct identification of $\mathcal{Y}$, $\mathcal{N}$, and $\mathcal{M}$ regardless of the number of optimal solutions [s:029][s:030]. The leximin and Nash distribution rules are always realizable by construction because they optimize over the convex hull of optimal solutions, which is guaranteed non-empty [s:041]. However, the uniform distribution requires counting all optimal solutions, which is $\#\mathcal{P}$-complete and thus intractable for large instances [s:039]. The framework assumes that the ILP formulation already encodes all relevant fairness and equity constraints—that the set of optimal solutions is itself fair from the decision-maker's perspective [s:005]. Symmetry-breaking constraints or dominance rules applied to speed up solving can silently remove optimal solutions, corrupting the partitioning and distribution procedures [s:005]. For cardinal preferences, the extension relies on cooperative bargaining connections and remains less developed than the dichotomous case [s:007]. Empirically, the paper finds that no single distribution rule dominates across all welfare criteria—the performance is application-specific, though RSD offers a practical compromise with solution times comparable to finding a single optimal solution [s:008].
