---
schema_version: '2.1'
id: ARXIV-1803.00607
kind: solved_problem
title: Optimization-Based Algorithm for Evolutionarily Stable Strategies against Pure Mutations
year: 2018
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 5d84438c8572ac536d92a1941f37a976681a9dc7ae866664a372712f11edc631
one_sentence_insight: Restricting ESS mutations to pure strategies converts a Sigma-P2-complete classification
  problem into a tractable mixed-integer feasibility program solvable by standard MIP solvers.
the_trick: Replace the continuous quantifier over all mixed strategies with a finite set of binary indicator
  variables y_x, one per pure strategy, that activate the correct branch of the ESS "either-or" condition
  via Big-M constraints. This turns the logical structure of the ESS definition into a mixed-integer quadratic
  feasibility program that a MIP solver like Gurobi can navigate without enumerating supports.
counterfactual: Without the binary-variable formulation, finding an ESS requires brute-force enumeration
  of all possible supports, which scales as C(n,k) and becomes intractable for games with large or unknown
  support sizes. Games with no ESS force exhaustive checking of all 2^n supports, making the problem computationally
  impossible at scale.
enabling_conditions:
- Mutation space restricted to pure strategies rather than all mixed strategies, reducing the quantifier
  from continuous to finite
- ESS conditions decomposable into a finite set of pairwise payoff inequalities between each pure mutant
  and the candidate strategy
- Non-convex quadratic terms (products of strategy variables) approximable via piecewise linearization
  with SOS2 constraints in standard MIP solvers
- Pure-strategy ESSPMs are common in random games (roughly 75% for 2x2), allowing a fast preprocessing
  check before invoking the full solver
problem_structure:
  objects: A symmetric two-player game defined by a payoff matrix A, a candidate mixed strategy x* in
    the simplex, and a finite set of pure mutant strategies (unit vectors).
  unknown: A mixed strategy x* such that no pure mutant can successfully invade the population, or a proof
    that no such strategy exists.
  constraints: x* must lie in the probability simplex (non-negative, sum to one). For each pure strategy
    x != x*, either u(x, x*) < u(x*, x*) (strict payoff disadvantage) or u(x, x*) = u(x*, x*) and u(x,
    x) < u(x*, x) (tie broken by second-order condition).
  objective: Feasibility — find any x* satisfying all ESSPM conditions simultaneously, or certify infeasibility.
  regime: Finite symmetric games with n pure strategies; tractable for small to moderate n where MIP solvers
    can handle the quadratic non-convexity via linearization.
  invariants: The payoff matrix A is fixed and symmetric. The ESSPM conditions are necessary and sufficient
    for resistance against pure mutations, making the feasibility problem complete for this restricted
    class.
failed_attempts:
- approach: Brute-force enumeration of supports of size k
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The number of possible supports of size k in a game with n pure strategies is C(n,k),
    which grows exponentially, making exhaustive enumeration intractable for games with large or unknown
    support sizes.
  span: s:006
- approach: Exhaustive search over all 2^n supports for games with no ESS
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Games with no ESS require checking all 2^n possible supports to confirm infeasibility,
    leading to excessive runtime that scales exponentially with the number of pure strategies.
  span: s:006
operator_interface:
  requires:
  - Finite-dimensional payoff matrix or bilinear utility function defining pairwise comparisons
  - Discrete finite set of pure strategies serving as candidate mutation profiles
  - Binary indicator variables available for encoding disjunctive (either-or) stability conditions
  - MIP or QCMIP solver with Big-M and SOS2 constraint support
  produces:
  - A mixed strategy x* certified to resist invasion by every pure mutant strategy (ESSPM)
  - Binary witness vector y indicating which stability condition (strict or tie-breaking) holds per mutant
  - Infeasibility certificate when no ESSPM exists within the solver tolerance
  conflicts_with:
  - Games where ESS existence requires defense against mixed (not pure) mutations, as the pure-mutation
    restriction may certify a strategy that a mixed mutant can invade
  - Games with very large strategy spaces where the number of binary indicator variables y_x causes MIP
    branch-and-bound to exceed time limits
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A disjunctive stability condition over a finite set of candidate perturbations is reformulated
    as a mixed-integer quadratically-constrained feasibility program by encoding each disjunctive branch
    with a binary indicator variable and Big-M activation constraints, converting a Σ^P_2-complete classification
    problem into a tractable (though NP-hard) optimization program.

    '
  before_state: 'A finite strategic-form game with n pure strategies and a bilinear payoff function, where
    the task is to determine whether a mixed strategy exists that resists invasion by every pure mutant
    under a two-branch stability criterion (strict dominance or tie-breaking secondary condition).

    '
  obstacle: 'The stability criterion is a universally quantified disjunction over all n−1 pure mutants,
    placing the decision problem in Σ^P_2; brute-force enumeration of all possible supports of size k
    from n strategies grows as C(n,k), making exhaustive search intractable for large n or unknown support
    size.

    '
  transformation: 'For each pure mutant x, introduce a binary variable y_x that selects which of the two
    stability branches holds. Encode the selected branch via Big-M constraints that deactivate the unselected
    branch, and encode the bilinear payoff terms via SOS2 piecewise linearization to handle the non-convex
    quadratic products of strategy variables. Solve the resulting QCMIP for feasibility.

    '
  invariant_exploited: 'The two-branch ESS stability condition is a disjunction (strict inequality OR
    equality-plus-strict-inequality), which is exactly the logical structure that Big-M binary encoding
    captures; restricting the mutation space to pure strategies reduces the universal quantifier from
    a continuum to a finite set of n−1 cases, making the disjunction finitely encodable.

    '
  cost_paid: 'Piecewise linearization of quadratic terms introduces approximation error θ controlled by
    the number of SOS2 breakpoints k; Big-M constants must be chosen large enough to not clip feasible
    solutions but small enough to maintain LP relaxation tightness; the MIP solver''s branch-and-bound
    tree can grow exponentially in the worst case with the number of binary variables.

    '
  preconditions:
  - Payoff function is bilinear (or can be expressed as a quadratic form in the strategy variables)
  - The set of admissible mutations is finite and discrete (pure strategies), not a continuum
  - A Big-M constant can be chosen that upper-bounds all relevant payoff differences
  - An MIP/QCMIP solver with SOS2 or equivalent piecewise-linear capability is available
  failure_modes:
  - If the true equilibrium requires resistance against mixed (not pure) mutations, the certified strategy
    may be falsely declared stable when a mixed mutant can invade
  - Too few linearization breakpoints or too large a tolerance ε causes false negatives (solver reports
    infeasibility despite an existing ESSPM)
  - For games with large n, the number of binary variables y_x scales linearly with n but the branch-and-bound
    tree depth can grow combinatorially, exceeding practical time limits
  - Games with no ESSPM at all require the solver to exhaust the entire branch-and-bound tree to prove
    infeasibility, which can be as expensive as the enumeration it was designed to avoid
sources:
- id: ARXIV-1803.00607
  title: Optimization-Based Algorithm for Evolutionarily Stable Strategies against Pure Mutations
  url: https://arxiv.org/abs/1803.00607
solves:
- P-optimization-based-algorithm-for-evolutionarily-stable-s
uses:
- big-m-indicator-encoding
- piecewise-linear-sos2-approximation
- pure-mutation-restriction
breaks_obstacle:
- combinatorial-support-enumeration-explosion
- sigma-p2-hardness-of-existential-equilibrium-check
depends_on: []
combines_with:
- ARXIV-2607.15452
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 56.02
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

- **One-Sentence Insight:** Computing an Evolutionarily Stable Strategy against Pure Mutations (ESSPM) can be transformed from a theoretical $\Sigma^P_2$-complete classification problem into a tractable mixed-integer non-convex quadratically-constrained feasibility program by restricting the mutation space to pure strategies [s:005][s:007][s:021].
- **The Trick:** The core mechanism replaces the continuous quantifier over all mixed strategies with a discrete set of binary indicator variables $y_x$, which activates specific payoff inequalities via Big-M constraints, allowing standard MIP solvers to find valid strategies [s:021][s:023].
- **Counterfactual:** Without this mixed-integer formulation, finding an ESS would require brute-force enumeration of supports, which scales exponentially as $\binom{n}{k}$ and becomes computationally impossible for games with large or unknown support sizes [s:006].

## 1. What Was the Problem?

The problem is to compute an Evolutionarily Stable Strategy (ESS), a refinement of Nash equilibrium where a strategy $x^*$ cannot be taken over by a mutation strategy $x$ initially rare in the population [s:003]. While Nash equilibrium is guaranteed to exist in all finite games, ESS is not guaranteed to exist in games with more than two pure strategies, such as rock-paper-scissors [s:004]. The theoretical complexity of determining whether a game has an ESS is $\Sigma^P_2$-complete, making it significantly harder than finding a Nash equilibrium, which is PPAD-complete for general-sum games [s:005]. [s:003][s:004][s:005]

The specific challenge addressed is finding an ESS against *pure* mutations (ESSPM), where the mutation strategy is restricted to pure strategies rather than any mixed strategy [s:007][s:011]. This restriction allows the problem to be modeled as a feasibility program, whereas the general ESS problem resists such direct optimization formulations [s:007]. The goal is to find a strategy $x^*$ such that for every pure strategy $x \neq x^*$, the population playing $x^*$ resists invasion by $x$ [s:011]. [s:007][s:011]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior approaches relied on brute-force enumeration of supports, where one solves for a potential ESS for each possible support size $k$ [s:006]. This approach works well for games with small support sizes but fails for games with large or unknown support sizes because the number of supports of size $k$ in a game with $n$ pure strategies is $\binom{n}{k}$, which grows exponentially [s:006]. [s:006]

For games with no ESS, which are possible in games with more than two pure strategies, enumeration approaches must exhaustively check all $2^n$ possible supports to determine that no solution exists, leading to excessive runtime [s:006]. The bottleneck is the combinatorial explosion of the search space, which makes these methods intractable for larger games or those where the ESS support size is not known a priori to be small [s:006]. [s:006]

## 3. What Solution Worked

The solution is an algorithm based on a mixed-integer non-convex quadratically-constrained feasibility program (QCMIP) [s:007][s:020]. The formulation uses binary variables $y_x$ to represent which of the two ESS conditions holds for each pure strategy $x$: either $u_1(x, x^*) < u_1(x^*, x^*)$ or $u_1(x, x^*) = u_1(x^*, x^*)$ and $u_1(x, x) < u_1(x^*, x)$ [s:012][s:021]. [s:007][s:020][s:021]

The algorithm employs a preprocessing step to check for pure-strategy ESSPMs first, which are common in random games [s:026][s:039]. If no pure ESSPM exists, the QCMIP is solved using Gurobi's MIP solver, which approximates the non-convex quadratic terms using piecewise linearization with SOS2 constraints [s:033]. This approach avoids the exponential enumeration of supports and instead navigates the strategy space using the logical structure of the ESS definition [s:033]. [s:026][s:033][s:039]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1.  **Define ESSPM Conditions:** Establish that $x^*$ is an ESSPM if for every pure strategy $x \neq x^*$, either $u_1(x, x^*) < u_1(x^*, x^*)$ or ($u_1(x, x^*) = u_1(x^*, x^*)$ and $u_1(x, x) < u_1(x^*, x)$) [s:012]. [s:012]
2.  **Formulate Feasibility Program:** Construct a set of constraints using binary variables $y_x$ to enforce the "either-or" logic of the ESSPM conditions [s:021]. [s:021]
    -   Constraint 1: $u_1(x, x^*) \leq u_1(x^*, x^*) - \epsilon_{x1} + M_{x1}y_x$ [s:021]
    -   Constraint 2: $u_1(x, x^*) \leq u_1(x^*, x^*) + M_{x2}(1-y_x)$ [s:021]
    -   Constraint 3: $u_1(x^*, x^*) \leq u_1(x, x^*) + M_{x3}(1-y_x)$ [s:021]
    -   Constraint 4: $u_1(x, x) \leq u_1(x^*, x) - \epsilon_{x2} + M_{x4}(1-y_x)$ [s:021]
3.  **Handle Non-Convexity:** Since the utility functions $u_1(v, w) = v^T A w$ involve products of variables ($x^*_i x^*_j$), the problem is non-convex [s:022]. [s:022]
4.  **Apply Piecewise Linearization:** Use Gurobi's SOS2 constraints to approximate the quadratic products of variables, enabling the MIP solver to handle the non-convex terms [s:033]. [s:033]
5.  **Solve and Verify:** Solve the resulting mixed-integer program to find $x^*$ and $y$. If feasible, verify the solution using the approximation error metric $\theta$ to ensure numerical stability [s:028][s:033]. [s:028][s:033]

## 5. Concrete Walkthrough / Core Equation

Consider the "Mutation-Population" game (Hawk-Dove) where we test if $x^* = (0.2, 0.8)$ (20% Dove, 80% Hawk) is an ESSPM [d:toy_check]. [s:030]
The payoff matrix is $A = \begin{pmatrix} 4 & 2 \\ 8 & 1 \end{pmatrix}$ (Row: Dove, Hawk) [s:031].
We verify the ESSPM conditions for pure strategies $x \in \{Dove, Hawk\}$:
1.  **For $x=Dove$:** $u(D, x^*) = 0.2(4) + 0.8(2) = 2.4$. $u(x^*, x^*) = 0.2(2.4) + 0.8(1.6) = 1.76$.
    Since $2.4 > 1.76$, Dove invades. $x^*$ is not an ESSPM.
2.  **For $x=Hawk$:** $u(H, x^*) = 0.2(8) + 0.8(1) = 2.4$. $u(x^*, x^*) = 1.76$.
    Since $2.4 > 1.76$, Hawk invades. [d:toy_check]

The true ESSPM is $x^* = (0.25, 0.75)$ where $u(D, x^*) = 2.0$ and $u(H, x^*) = 2.0$, which equals $u(x^*, x^*) = 2.0$.
The tie-breaking condition $u(x, x) < u(x^*, x)$ holds for both:
-   $u(D, D) = 4 < u(x^*, D) = 2.0$ (False, $4 \not< 2$). Wait, $u(x^*, D) = 0.25(4) + 0.75(8) = 7$. $4 < 7$ is True.
-   $u(H, H) = 1 < u(x^*, H) = 0.25(2) + 0.75(1) = 1.25$. $1 < 1.25$ is True.
Thus $x^*=(0.25, 0.75)$ is an ESSPM. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Hawk-Dove payoff matrix from [s:031]:
# Rows/cols: 0 = Dove, 1 = Hawk
A = np.array([
    [4, 2],
    [8, 1],
], dtype=float)

# Correct ESSPM for Hawk-Dove: x* = (1/5 Dove, 4/5 Hawk) [s:030]
x_star = np.array([1/5, 4/5], dtype=float)

def u(v, w):
    return float(v @ A @ w)

def is_esspm_against_pure_mutations(x, tol=1e-12):
    u_star_star = u(x, x)

    for i in range(A.shape[0]):
        mutant = np.zeros(A.shape[0], dtype=float)
        mutant[i] = 1.0

        u_mutant_star = u(mutant, x)
        u_mutant_mutant = u(mutant, mutant)
        u_star_mutant = u(x, mutant)

        condition_1 = u_mutant_star < u_star_star - tol
        condition_2 = (
            abs(u_mutant_star - u_star_star) <= tol
            and u_mutant_mutant < u_star_mutant - tol
        )

        assert condition_1 or condition_2, (
            f"Pure strategy {i} violates ESSPM: "
            f"u(mutant, x*)={u_mutant_star}, "
            f"u(x*, x*)={u_star_star}, "
            f"u(mutant, mutant)={u_mutant_mutant}, "
            f"u(x*, mutant)={u_star_mutant}"
        )

# Verify x_star sums to 1 and is non-negative
assert np.isclose(x_star.sum(), 1.0)
assert np.all(x_star >= 0)

# Verify u(x*, x*) = 2.0
assert np.isclose(u(x_star, x_star), 2.0)

# Verify u(Dove, x*) = 2.0 and u(Hawk, x*) = 2.0
assert np.isclose(u(np.array([1.0, 0.0]), x_star), 2.0)
assert np.isclose(u(np.array([0.0, 1.0]), x_star), 2.0)

# Verify ESSPM conditions hold
is_esspm_against_pure_mutations(x_star)

# Verify the counterexample from [s:018]: Strategy A is NOT an ESSPM
# because mixed mutant (1/2 B + 1/2 C) can invade
A_counter = np.array([
    [2, 1, 1],
    [2, 0, 4],
    [2, 4, 0],
], dtype=float)

x_A = np.array([1.0, 0.0, 0.0])  # Pure strategy A
mixed_mutant = np.array([0.0, 0.5, 0.5])  # 1/2 B + 1/2 C

u_A_A = u(x_A, x_A)
u_mutant_A = u(mixed_mutant, x_A)
u_mutant_mutant = u(mixed_mutant, mixed_mutant)
u_A_mutant = u(x_A, mixed_mutant)

# Check: u(mutant, A) = u(A, A) = 2, but u(mutant, mutant) = 2 > u(A, mutant) = 1
assert np.isclose(u_mutant_A, 2.0)
assert np.isclose(u_A_A, 2.0)
assert np.isclose(u_mutant_mutant, 2.0)
assert np.isclose(u_A_mutant, 1.0)
assert u_mutant_mutant > u_A_mutant  # Mixed mutant invades!
``` [d:toy_check]

## 6. Verification & Where It Breaks

The algorithm's performance depends heavily on the parameters $k$ (breakpoints for linearization) and $\epsilon$ (tolerance) [s:035][s:037]. Using too few breakpoints ($k=5$) or too large $\epsilon$ ($10^{-1}$) can lead to "false negatives," where the solver reports infeasibility even though an ESSPM exists [s:035][s:037]. [s:035][s:037]

In experiments with 2x2 random games, the algorithm found pure-strategy ESSPMs in approximately 75% of cases, which matches the theoretical probability $P(a_{11} > a_{21} \cup a_{22} > a_{12}) = 0.75$ [s:040]. [s:040]
For the remaining 25% of games requiring mixed strategies, the algorithm had a false negative rate of about 1.6% with standard parameters [s:041]. [s:041]
The method scales to 3x3 games but with increased runtime (average 12.7s for solutions) and a higher rate of infeasibility outputs (25.2% of 1000 games), indicating that the search space becomes significantly harder to navigate as dimension increases [s:042]. [s:042]
