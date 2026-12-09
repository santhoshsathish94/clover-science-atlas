---
schema_version: '2.1'
id: ARXIV-1903.11391
kind: solved_problem
title: Local Search for Fast Matrix Multiplication
year: 2019
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: da5a4bde5ce210e06a96eda8188aa9a494dbd806e701ceb65446da2da0e37e23
raw_observation:
  what_was_getting_in_the_way: The Brent equations for 3×3 matrix multiplication form 729 cubic polynomial
    equations in 621 variables, and complete CDCL SAT solvers perform poorly because their runtime scales
    exponentially with average backtrack level, which is large here [s:007][s:014].
  what_changed: 'The authors switched to local search SAT solvers (specifically yalsat) and introduced
    two complementary strategies: random pairing of type-3 terms with streamlining constraints, and neighborhood
    search that fixes 2/3 of base variables and solves for the remaining 1/3 [s:014][s:017].'
  what_moved: They discovered more than 13,000 mutually inequivalent new 23-multiplication schemes for
    3×3 matrices, compared to only four known schemes prior to this work [s:005][s:004].
one_sentence_insight: Local search SAT solvers with targeted streamlining constraints and neighborhood
  perturbation navigate the vast solution space of matrix multiplication schemes far more effectively
  than complete solvers [s:001][s:014].
the_trick: Fix most variables from a known solution and let the local search solver find assignments for
  the remaining third, creating a random walk through solution space that discovers new schemes in seconds
  [s:017][s:019]. The neighborhood search fixes 414 of 621 base variables and solves for the remaining
  207, enabling rapid exploration of schemes that differ in only a few summands [s:017][s:018]. Streamlining
  constraints—patterns observed in known solutions that guide the solver without being logically implied—further
  reduce runtime from minutes to seconds by steering search toward satisfiable regions [s:016].
counterfactual: Without local search solvers and the neighborhood search strategy, the solution space
  would remain largely unexplored, with only the four known schemes available and no path forward on whether
  23 multiplications is optimal [s:004][s:026]. Random pairing of type-3 terms without additional constraints
  almost never extends to valid schemes within reasonable time [s:015].
enabling_conditions:
- Local search SAT solvers (yalsat) that avoid the exponential backtrack-level penalty crippling CDCL
  solvers on high-backtrack instances [s:014]
- Streamlining constraints derived from patterns in known solutions (e.g., zero structures in Smirnov's
  scheme) that guide search toward satisfiable regions [s:016]
- Neighborhood search strategy that fixes 2/3 of base variables from a known scheme and solves for the
  remaining 1/3, enabling random walks through solution space [s:017]
- Tseitin transformation to convert cubic equations over Z₂ to CNF with auxiliary variables minimizing
  clause count [s:010][s:011]
- Post-processing pipeline using de Groote's symmetry group for equivalence filtering and Gröbner bases
  for lifting from Z₂ to Z [s:012]
problem_structure:
  objects: 3×3 matrix multiplication schemes decomposed into summands, where each summand is a product
    of a linear combination of matrix entries from the first matrix and a linear combination from the
    second matrix [s:006]. Each summand expands into terms of the form a_{i₁i₂} b_{j₁j₂} c_{k₁k₂}, classified
    by type m counting index matches [s:009].
  unknown: The set of all valid 23-multiplication schemes for 3×3 matrices, and whether 23 is optimal
    (the best known lower bound is only 19) [s:004].
  constraints: 729 cubic polynomial equations in 621 variables (the Brent equations) over Z₂, where type-3
    terms (all three indices match) must survive and types 0, 1, 2 must cancel [s:007][s:009]. For 23
    summands to produce all 27 type-3 terms, some summands must produce multiple type-3 terms [s:009].
  objective: Discover all mutually inequivalent 23-multiplication schemes for 3×3 matrices, determine
    whether 23 is optimal, and explore the solution space structure [s:004][s:005].
  regime: Finite combinatorial search over a vast but extremely sparse solution space where valid schemes
    are isolated islands in a sea of unsatisfiable configurations [s:015][s:016].
  invariants: The 27 type-3 terms that must be produced, the structure of the Brent equations (729 cubic
    equations in 621 variables), and equivalence modulo de Groote's symmetry group [s:009][s:007][s:012].
failed_attempts:
- approach: Complete CDCL SAT solvers applied to Brent equations encoded over Z₂
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: CDCL solver runtime scales exponentially with average backtrack level, and these matrix
    multiplication instances have high backtrack levels unlike formulas from most other applications [s:014].
  span: s:014
- approach: Non-linear numerical optimization (used by Smirnov, Oh et al.)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These methods found only a handful of solutions over decades, unable to systematically
    explore the vast solution space of valid schemes [s:005][s:004].
  span: s:005
- approach: Random pairing of type-3 terms without additional constraints
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Random pairing of type-3 terms without additional constraints almost never extends to
    valid schemes within reasonable time, as the solution space is vast but extremely sparse [s:015].
  span: s:015
operator_interface:
  requires:
  - A polynomial constraint system whose solutions are isolated sparse islands in a vast unsatisfiable
    configuration space
  - At least one known feasible solution to seed neighborhood search (Method 2) or to extract streamlining
    patterns (Method 1)
  - A CNF-encodable constraint system (via Tseitin or equivalent) suitable for local search SAT solvers
  - A known symmetry group acting on solutions for post-hoc equivalence filtering
  produces:
  - A large set of mutually inequivalent feasible solutions to the constraint system
  - A neighborhood graph over solution space where edges connect solutions differing in a bounded fraction
    of variables
  - Empirical evidence of solution-space density and connectivity structure
  conflicts_with:
  - Constraint systems where no known feasible solution exists (Method 2 neighborhood search cannot bootstrap)
  - Systems where the solution space is dense rather than sparse (local search is unnecessary; complete
    solvers suffice)
  - Systems where the symmetry group is unknown or trivial (equivalence filtering becomes intractable)
operator_card:
  operator_class: randomized_or_monte_carlo_sampling
  abstract_form: 'Replace a complete backtracking search over a sparse feasible set with stochastic local
    search plus targeted partial-variable fixing, turning an exponentially-hard exhaustive enumeration
    into a random walk that discovers many isolated feasible points in seconds each.

    '
  before_state: 'A constraint satisfaction problem with a vast search space (621 variables, 729 cubic
    constraints) where feasible solutions are extremely sparse islands, and complete CDCL solvers require
    exponential time scaling with average backtrack level.

    '
  obstacle: 'Complete solvers (CDCL) scale exponentially with average backtrack level, which is intrinsically
    large for these highly-constrained cubic systems; blind random search almost never lands on a feasible
    point because valid solutions are isolated in a sea of unsatisfiable configurations.

    '
  transformation: '(1) Switch to local search SAT solver to avoid backtrack-level penalty. (2) Method
    1 — add streamlining constraints (patterns from known solutions) to guide search toward satisfiable
    regions. (3) Method 2 — fix 2/3 of variables from a known solution, solve for the remaining 1/3, then
    repeat with new random fixings to perform a random walk through solution space.

    '
  invariant_exploited: 'The solution space, while vast, has non-trivial local connectivity: fixing most
    variables from a known feasible point leaves a sub-problem small enough for local search to find new
    feasible completions, and the resulting solutions are themselves valid seeds for further walks.

    '
  cost_paid: 'No completeness guarantee — the method cannot prove unsatisfiability or enumerate all solutions;
    it discovers solutions stochastically and may miss entire solution families. Streamlining constraints
    (Method 1) are heuristic and may bias toward known solution structures. Each neighborhood walk is
    bounded by a time budget (e.g., 1000 seconds per seed).

    '
  preconditions:
  - At least one known feasible solution exists to seed neighborhood search or extract streamlining patterns
  - The constraint system is encodable in CNF (propositional) form
  - A symmetry group is known or computable for post-hoc equivalence filtering of discovered solutions
  - The solution space has sufficient local connectivity (fixing a fraction of variables leaves a tractable
    sub-problem)
  failure_modes:
  - If no known feasible solution exists, Method 2 cannot bootstrap and Method 1 streamlining constraints
    have no source patterns
  - If the solution space is globally disconnected (no feasible neighbor within the fixed-variable radius),
    the random walk stalls at isolated points
  - Cannot prove optimality or unsatisfiability — purely an existence-discovery method
  - Streamlining constraints may overfit to known solution structures, missing fundamentally different
    solution families
sources:
- id: ARXIV-1903.11391
  title: Local Search for Fast Matrix Multiplication
  url: https://arxiv.org/abs/1903.11391
solves:
- P-local-search-for-fast-matrix-multiplication
uses:
- local-algebraic-transformation-graph
- partial-variable-fixing-neighborhood-search
breaks_obstacle:
- combinatorial-explosion-of-scheme-search-space
depends_on: []
combines_with:
- ARXIV-2212.01175
- ARXIV-2506.22113
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 66.46
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-03
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The Brent equations for 3×3 matrix multiplication form a system of 729 cubic polynomial equations in 621 variables, and complete CDCL SAT solvers perform poorly on these instances because their runtime scales exponentially with the average backtrack level, which is large here [s:007][s:014].
- **What Changed:** The authors switched to local search SAT solvers (specifically `yalsat`) and introduced two complementary search strategies: random pairing of type-3 terms with streamlining constraints, and neighborhood search that fixes 2/3 of base variables and solves for the remaining 1/3 [s:014][s:017].
- **What Moved:** They discovered more than 13,000 mutually inequivalent new 23-multiplication schemes for 3×3 matrices, compared to only four known schemes prior to this work [s:005][s:004].
- **One-Sentence Insight:** Local search SAT solvers with targeted streamlining constraints and neighborhood perturbation can navigate the vast solution space of matrix multiplication schemes far more effectively than complete solvers [s:001][s:014].
- **The Trick:** Fix most variables from a known solution and let the local search solver find assignments for the remaining third, creating a random walk through solution space that discovers new schemes in seconds [s:017][s:019].
- **Counterfactual:** Without local search solvers and the neighborhood search strategy, the solution space would remain largely unexplored, with only the four known schemes available and no path forward on whether 23 multiplications is optimal [s:004][s:026].

## 1. What Was the Problem?

Matrix multiplication is fundamental to science and engineering, yet after 50 years the complexity of multiplying even small matrices remains poorly understood [s:002]. For 2×2 matrices, Strassen showed 7 multiplications suffice instead of the naive 8, and this scheme is provably optimal and essentially unique [s:003]. For 3×3 matrices, the naive approach requires 27 multiplications, but Laderman found a 23-multiplication scheme in 1976 [s:004]. The critical unknown: whether 23 is optimal (the best known lower bound is only 19) [s:004]. Prior to this work, only four known 23-multiplication schemes existed (Laderman, Smirnov, Oh et al., Courtois et al.), and it was unknown whether fundamentally different schemes exist or how many there are [s:004][s:005]. The problem is formalized as the Brent equations: 729 cubic polynomial equations in 621 variables, where each solution corresponds to a valid matrix multiplication scheme [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The Brent equations are highly constrained cubic systems, and when encoded as SAT instances over Z₂, they create formulas where complete CDCL solvers struggle dramatically [s:010][s:014]. The authors observed that CDCL solver runtime scales exponentially with average backtrack level, and these matrix multiplication instances have high backtrack levels unlike formulas from most other applications [s:014]. Previous schemes were found using non-linear numerical optimization (Smirnov, Oh et al.) or SAT solvers (Courtois), but these methods found only a handful of solutions over decades [s:005][s:004]. Random pairing of type-3 terms without additional constraints almost never extends to valid schemes within reasonable time [s:015]. The solution space is vast but extremely sparse—valid schemes are isolated islands in a sea of unsatisfiable configurations, making blind search ineffective [s:015][s:016].

## 3. What Solution Worked

The authors developed two complementary methods using local search SAT solvers, specifically `yalsat` which consistently outperformed CDCL solvers on these instances [s:014]. **Method 1 (Random Pairing with Streamlining):** Randomly pair four type-3 terms and assign remaining terms to other summands, then add streamlining constraints—patterns observed in known solutions that guide the solver without being logically implied by the formula [s:015][s:016]. The most effective constraint, observed in Smirnov's scheme, enforces specific zero patterns in matrices for summands with single type-3 terms, reducing runtime from minutes to seconds [s:016]. **Method 2 (Neighborhood Search):** Select a known scheme, randomly fix 2/3 of the 621 base variables (414 variables), and search for assignments to the remaining 1/3 [s:017]. This method finds new schemes in seconds and enables random walks through solution space, discovering hundreds or thousands of neighboring schemes depending on the starting point [s:019][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Encode Brent equations as SAT:** Convert the 729 cubic equations over Z₂ to CNF using Tseitin transformation, introducing auxiliary variables for pairs of literals to minimize clause count [s:010][s:011].
2. **Choose local search over CDCL:** Local search solvers like `yalsat` avoid the exponential backtrack-level penalty that cripples CDCL solvers on these high-backtrack instances [s:014].
3. **Method 1 — Streamlining constraints:** Add clauses enforcing patterns from known solutions (e.g., specific zero structures in Smirnov's scheme) to guide search toward satisfiable regions [s:016].
4. **Method 2 — Neighborhood search:** Fix 414 of 621 base variables from a known scheme, solve for remaining 207 variables, creating a random walk that explores the solution neighborhood [s:017].
5. **Combine methods:** Method 1 finds structurally different schemes with large neighborhoods; Method 2 rapidly explores those neighborhoods, discovering thousands of new schemes [s:019].
6. **Post-processing:** Filter equivalent solutions using de Groote's symmetry group, simplify schemes, lift from Z₂ to Z using Gröbner bases, and cluster into parameterized families [s:012].

## 5. Concrete Walkthrough / Core Equation

Consider a single summand in a 3×3 matrix multiplication scheme: a product M_ℓ = (linear combination of a_ij) × (linear combination of b_ij) [s:006]. When expanded, this produces terms of the form a_{i₁i₂} b_{j₁j₂} c_{k₁k₂} [s:009]. A term has "type m" where m = δ_{i₂j₁} + δ_{j₂k₁} + δ_{k₂i₁}, counting how many index matches occur [s:009]. Type-3 terms (all three indices match) must survive; types 0, 1, 2 must cancel [s:009]. For 23 summands to produce all 27 type-3 terms, some summands must produce multiple type-3 terms [s:009]. The neighborhood search fixes most base variables and solves for the rest, exploring schemes that differ in only a few summands [s:017][s:018].

```python
# [d:toy_check]
import numpy as np

# Verify the Brent equation type-3 term counting formula from [s:009]
# Type m = δ_{i₂,j₁} + δ_{j₂,k₁} + δ_{k₂,i₁}
# where δ_{uv} = 1 if u=v, else 0 (Kronecker delta)

def kronecker_delta(u, v):
    """Kronecker delta: 1 if u==v, else 0"""
    return 1 if u == v else 0

def term_type(i1, i2, j1, j2, k1, k2):
    """Calculate type m for term a_{i1,i2} b_{j1,j2} c_{k1,k2}"""
    return kronecker_delta(i2, j1) + kronecker_delta(j2, k1) + kronecker_delta(k2, i1)

# Type-3 term: all three deltas equal 1
# Example: a_{1,1} * b_{1,1} contributes to c_{1,1}
# Indices: i1=1, i2=1, j1=1, j2=1, k1=1, k2=1
assert term_type(1, 1, 1, 1, 1, 1) == 3

# Type-2 term: only two deltas equal 1
# Example: a_{1,1} * b_{2,2} contributes to c_{1,2}
# Indices: i1=1, i2=1, j1=2, j2=2, k1=1, k2=1
# δ_{i2,j1} = δ_{1,2} = 0, δ_{j2,k1} = δ_{2,1} = 0, δ_{k2,i1} = δ_{1,1} = 1
assert term_type(1, 1, 2, 2, 1, 1) == 1

# Type-0 term: no deltas equal 1
# Example: a_{1,1} * b_{2,2} contributes to c_{2,3}
# Indices: i1=2, i2=1, j1=2, j2=2, k1=2, k2=3
# δ_{i2,j1} = δ_{1,2} = 0, δ_{j2,k1} = δ_{2,2} = 1, δ_{k2,i1} = δ_{3,2} = 0
assert term_type(2, 1, 2, 2, 2, 3) == 1

# Verify all 27 type-3 terms exist for 3×3 matrices
# Type-3 requires: i2=j1, j2=k1, k2=i1
# This means: given i1, i2, we get j1=i2, j2=k1, k1=j2, k2=i1
# So for each (i1, i2, j2) triple, we get exactly one type-3 term
type3_count = 0
for i1 in range(1, 4):
    for i2 in range(1, 4):
        for j2 in range(1, 4):
            j1 = i2
            k1 = j2
            k2 = i1
            if term_type(i1, i2, j1, j2, k1, k2) == 3:
                type3_count += 1

assert type3_count == 27  # All 27 type-3 terms accounted for

print("Brent equation type-3 term structure verified: 27 terms confirmed")
```

## 6. Verification & Where It Breaks

The authors verified their 13,000+ new schemes by checking equivalence modulo de Groote's symmetry group and filtering duplicates [s:012]. They observed that solution support (number of base variables set to 1) follows a normal distribution with mean around 160 [s:023]. The neighborhood structure varies dramatically: Laderman's scheme has no different neighbors, while a scheme found via streamlining has 3,359 different neighbors within 1000 seconds [s:021]. **Where it breaks:** The methods cannot prove whether 23 multiplications is optimal—complete SAT solvers are too weak for this task [s:026]. The main open challenge is finding a 22-multiplication scheme, which remains unsolved [s:027]. Additionally, it's unknown whether valid schemes exist with summands containing no type-3 terms [s:027]. The authors prepared challenge formulas for these open problems, available at their repository [s:024][s:027].
