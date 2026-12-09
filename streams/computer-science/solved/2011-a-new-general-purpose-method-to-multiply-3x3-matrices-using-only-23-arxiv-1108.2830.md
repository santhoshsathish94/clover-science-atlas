---
schema_version: '2.1'
id: ARXIV-1108.2830
kind: solved_problem
title: A New General-Purpose Method to Multiply 3x3 Matrices Using Only 23 Multiplications
year: 2011
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4fffe7ccd8e36202cbad15b95c47e48fbad497de0840d34be715c117c20463d2
raw_observation:
  what_was_getting_in_the_way: The Brent equations for 3×3 matrix multiplication form 729 cubic polynomial
    equations whose solutions are extremely hard to find directly; for 35 years after Laderman's 1976
    discovery of a 23-multiplication method, nobody could find a different solution or improve to 22 multiplications
    [s:002][s:008].
  what_changed: The authors converted the Brent equations into a SAT (Boolean satisfiability) problem,
    solved them modulo 2 first, then lifted solutions stepwise to modulo 4 and beyond, and ran a portfolio
    of roughly 500 SAT solvers to search for new exact solutions [s:008][s:009][s:010].
  what_moved: They discovered a new 23-multiplication solution that is provably inequivalent to Laderman's
    original and to all previously known solutions, as shown by a rank-distribution invariant that distinguishes
    the solutions [s:017][s:018].
one_sentence_insight: The space of 23-multiplication algorithms for 3×3 matrices is larger and more diverse
  than anyone realized, making a 22-multiplication solution more plausible than it appeared [s:003][s:021].
the_trick: Encode the 729 cubic Brent equations modulo 2 as a SAT problem, turning continuous polynomial
  search into Boolean satisfiability that modern solvers handle efficiently [s:008][s:009]. Then lift
  solutions stepwise from modulo 2 to modulo 4 and beyond, where lifted solutions turned out to be valid
  over arbitrary rings, yielding exact integer/rational solutions [s:009]. A portfolio of roughly 500
  SAT solvers and their variants was deployed to find satisfying assignments, making the search feasible
  in days on a single CPU [s:010].
counterfactual: Without the SAT encoding and modular lifting strategy, the 729 cubic equations over the
  integers would have remained beyond the reach of existing solvers, and the known solution space would
  have stayed artificially small [s:002][s:010].
enabling_conditions:
- Modern SAT solvers can efficiently handle Boolean satisfiability instances derived from modular arithmetic,
  making the 729 cubic Brent equations tractable when reduced modulo 2 [s:008][s:009].
- Solutions lifted from modulo 2 to modulo 4 and beyond turned out to be valid over arbitrary rings, meaning
  they are exact integer/rational solutions — an empirical property the authors acknowledge they were
  "quite lucky" to observe [s:009].
- A portfolio of approximately 500 SAT solvers and variants provides sufficient search diversity to find
  satisfying assignments for the modular equations within days on a single CPU [s:010].
- The rank distribution of the 23 coefficient matrices is invariant under all known equivalence transformations,
  providing a rigorous tool to prove inequivalence between distinct solutions [s:014][s:015][s:016][s:017].
problem_structure:
  objects: Three 3×3 coefficient matrices A^(i), B^(i), C^(i) for each of r multiplications, where A^(i)
    gives the left factor, B^(i) the right factor, and C^(i) maps the product to the correct position
    in the result [s:008].
  unknown: The set of 23 (or fewer) rank-1 product decompositions — each a triple of 3×3 coefficient matrices
    — whose signed sum exactly reproduces every entry of the 3×3 matrix product C = A·B [s:008][s:012][s:013].
  constraints: The algorithm must be non-commutative (order of multiplication matters) so it can be applied
    recursively to sub-blocks of larger matrices [s:002][s:006]. The 729 cubic polynomial equations must
    be satisfied exactly over the integers or rationals, not approximately [s:008]. Equivalence transformations
    (permutation, cyclic shift, transpose-reverse, rescaling, sandwiching by invertible matrices) define
    when two solutions are the same [s:014][s:015][s:016].
  objective: Find the minimum number r of scalar multiplications needed for exact 3×3 matrix multiplication,
    or prove new inequivalent solutions exist at a given r [s:002][s:019].
  regime: Fixed small-size (3×3) bilinear complexity problem; the combinatorial search space of 729 cubic
    Diophantine equations is finite but enormous, and scaling to larger base-case matrices would produce
    vastly more equations [s:008][s:010].
  invariants: The multiset of ranks among the 23 coefficient matrices is preserved under all known equivalence
    transformations, making rank distribution a rigorous invariant for distinguishing inequivalent solutions
    [s:014][s:015][s:016][s:017].
failed_attempts:
- approach: Direct solving of the 729 cubic Brent equations over the integers or rationals using existing
    algebraic and combinatorial tools
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The 729 cubic polynomial equations have rational or complex coefficients, making direct
    solving extremely difficult, and the combinatorial search space is enormous — these fixed-size problems
    are unlikely to be solvable in polynomial time by any known general method [s:008][s:001].
  span: s:008
- approach: Johnson and McLoughlin (1986) parametric families of 23-multiplication solutions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The 1986 families described by Johnson and McLoughlin had at most 1 rank-3 matrix among
    the 23, covering only a narrow structural subclass of possible solutions and leaving the vast majority
    of the solution space unexplored [s:016][s:018].
  span: s:016
- approach: Makarov's 22-multiplication algorithm
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Makarov found a 22-multiplication algorithm but only for the commutative case, which
    cannot be applied recursively to larger matrices and therefore does not improve the asymptotic complexity
    [s:007].
  span: s:007
- approach: Bard's approximate 22-multiplication solution
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Bard found an approximate 22-multiplication solution, but approximate solutions are much
    easier to find than exact ones and do not constitute a valid algorithm since they do not reproduce
    the matrix product exactly [s:007].
  span: s:007
operator_interface:
  requires:
  - A system of polynomial equations over a finite ring whose solutions are sought over a larger ring
    or field
  - Existence of a modular reduction (small prime modulus) that preserves solution validity upon lifting
  - A discrete invariant (e.g., rank distribution) that distinguishes inequivalent solutions under known
    equivalence transformations
  produces:
  - Exact solutions over the target ring/field, certified by explicit algebraic verification
  - A proof of inequivalence among discovered solutions via invariant-based classification
  conflicts_with:
  - Systems where modular lifting does not preserve solution validity (lifting failure)
  - Search spaces where the number of equations or variables grows super-polynomially with problem size,
    making even the modular encoding intractable
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: modular_sat_lifting_search
  abstract_form: 'Encode a system of polynomial equations over a large ring as a Boolean satisfiability
    problem modulo a small prime, solve it with a portfolio of SAT solvers, then lift solutions stepwise
    to larger moduli until an exact solution over the target ring is obtained, and classify inequivalent
    solutions via a discrete algebraic invariant.

    '
  before_state: 'A system of N cubic polynomial equations in many unknowns over the integers (or rationals),
    where direct algebraic or combinatorial search is computationally infeasible due to the sheer size
    of the search space and the degree of the equations.

    '
  obstacle: 'The polynomial system is too large and too high-degree for existing algebraic solvers (Gröbner
    bases, resultants) or direct combinatorial enumeration; the solution space, if non-empty, is hidden
    behind an exponential search barrier with no known polynomial-time algorithm.

    '
  transformation: '(1) Reduce all polynomial equations modulo a small prime p, converting them into a
    Boolean (p=2) or near-Boolean satisfiability problem. (2) Solve the modular system using a portfolio
    of SAT solvers. (3) Lift each modular solution stepwise to modulo p^2, p^3, … until a solution over
    the integers or target ring is obtained. (4) Classify distinct solutions by computing a discrete invariant
    (e.g., multiset of matrix ranks) that is preserved under all known equivalence transformations.

    '
  invariant_exploited: 'Solutions modulo p lift to solutions over the integers when the modular solution
    is "generic enough" (empirically verified here, though not guaranteed in general); additionally, the
    multiset of ranks of coefficient matrices is invariant under the group of equivalence transformations
    (permutation, cyclic shift, transpose-reverse, rescaling, sandwiching by invertible matrices), providing
    a complete discrete classifier for solution inequivalence.

    '
  cost_paid: 'Massive parallel SAT solving effort (~500 solvers, days of CPU time per solution); the modular
    lifting step is empirically reliable but not theoretically guaranteed (authors acknowledge luck);
    the approach does not scale to larger polynomial systems where the number of equations grows super-polynomially.

    '
  preconditions:
  - The polynomial system must have a meaningful reduction modulo a small prime that preserves solution
    structure
  - A portfolio of SAT solvers must be available and the modular encoding must be within their tractable
    size
  - A discrete algebraic invariant must exist that distinguishes equivalence classes of solutions
  failure_modes:
  - Modular lifting may fail if solutions modulo p do not generalize to solutions over the integers (no
    theoretical guarantee)
  - The SAT encoding may become intractable for larger systems (e.g., larger base-case matrices) where
    the number of cubic equations grows as O(n^6)
  - The method finds solutions but provides no structural insight into why a given number of multiplications
    is optimal or suboptimal
  - If no solution exists at the target size, the method exhausts the search space without proving non-existence
sources:
- id: ARXIV-1108.2830
  title: A New General-Purpose Method to Multiply 3x3 Matrices Using Only 23 Multiplications
  url: https://arxiv.org/abs/1108.2830
solves:
- P-a-new-general-purpose-method-to-multiply-3x3-matrices-us
uses:
- modular-lifting-sat-search
breaks_obstacle:
- cubic-polynomial-system-intractability
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 67.81
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The Brent equations for 3×3 matrix multiplication form a system of 729 cubic polynomial equations whose solutions are extremely hard to find directly; for 35 years after Laderman's 1976 discovery of a 23-multiplication method, nobody could find a different solution or improve to 22 multiplications [s:002][s:008].
- **What Changed:** The authors converted the Brent equations into a SAT (Boolean satisfiability) problem, solved them modulo 2 first, then lifted solutions stepwise to modulo 4 and beyond, and ran a portfolio of roughly 500 SAT solvers to search for new exact solutions [s:008][s:009][s:010].
- **What Moved:** They discovered a new 23-multiplication solution that is provably inequivalent to Laderman's original and to all previously known solutions, as shown by a rank-distribution invariant that distinguishes the solutions [s:017][s:018].
- **One-Sentence Insight:** The space of 23-multiplication algorithms for 3×3 matrices is larger and more diverse than anyone realized, making a 22-multiplication solution more plausible than it appeared [s:003][s:021].
- **The Trick:** Encode the 729 cubic Brent equations modulo 2 as a SAT problem, find solutions in the small finite field, then lift them to integer/rational solutions — a modular-to-exact pipeline that makes an otherwise intractable combinatorial search feasible [s:008][s:009].
- **Counterfactual:** Without the SAT encoding and modular lifting strategy, the 729 cubic equations over the integers would have remained beyond the reach of existing solvers, and the known solution space would have stayed artificially small [s:002][s:010].

## 1. What Was the Problem?

The problem is fast matrix multiplication: multiplying two n×n matrices faster than the naive O(n³) algorithm [s:001][s:004]. The standard approach is to find a clever algorithm for a small fixed size (say 2×2 or 3×3) that uses fewer multiplications than the naive count, then apply it recursively to larger matrices [s:001][s:006]. Strassen showed in 1969 that 2×2 matrices can be multiplied with 7 instead of 8 multiplications [s:006]. In 1976, Laderman published a method for 3×3 matrices using only 23 multiplications instead of 27 [s:002][s:006]. For 35 years, nobody found a better method for 3×3, and it remained an open question whether 22 multiplications could suffice [s:002][s:019]. The key constraint is that the algorithm must be **non-commutative** — meaning the order of multiplication matters — so it can be applied recursively to sub-blocks of larger matrices [s:002][s:006]. Any improvement in the base-case multiplication count directly improves the asymptotic exponent for all matrix sizes, which cascades into faster algorithms for linear systems, determinants, matrix inversion, and graph problems [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard method for finding fast matrix multiplication algorithms is to set up the **Brent equations** — a system of polynomial equations that encode the requirement that a sum of rank-1 products reproduces the matrix product exactly [s:006][s:008]. For 3×3 matrices, this yields 729 cubic equations in the unknown coefficient matrices A^(i), B^(i), C^(i) for each of the r multiplications [s:008]. These equations have rational or even complex coefficients in general, making direct solving extremely difficult [s:008]. The combinatorial search space is enormous, and these fixed-size problems are unlikely to be solvable in polynomial time by any known general method [s:001]. Previous attempts at solving the Brent equations for 23 multiplications had found only the Laderman solution and a few families described by Johnson and McLoughlin in 1986, where at most 1 matrix among the 23 has rank 3 [s:016][s:018]. Makarov found a 22-multiplication algorithm but only for the commutative case, which cannot be applied recursively [s:007]. Bard found an approximate 22-multiplication solution, but approximate solutions are much easier to find than exact ones and do not give a valid algorithm [s:007]. The bottleneck was the sheer difficulty of searching the solution space of 729 cubic Diophantine equations with existing algebraic and combinatorial tools [s:008][s:010].

## 3. What Solution Worked

The authors' breakthrough was a **modular SAT-solving pipeline** [s:008][s:009][s:010]. First, they wrote the 729 Brent equations modulo 2, reducing the problem to Boolean variables that modern SAT solvers can handle efficiently [s:008]. They then solved these modular equations using a portfolio of approximately 500 SAT solvers and their variants [s:010]. Once a solution modulo 2 was found, they lifted it to a solution modulo 4 using similar formal encoding and solving methods, and found that solutions obtained this way appeared to be general solutions valid over arbitrary rings and fields [s:009]. This modular-to-exact lifting strategy made it feasible to search for new 23-multiplication solutions in a matter of days on a single CPU [s:010]. The result was a new set of 23 products, each being a product of a linear combination of entries of matrix A and a linear combination of entries of matrix B, whose signed sum reproduces every entry of the 3×3 product matrix C = A·B exactly [s:012][s:013]. Crucially, they proved this solution is **not equivalent** to Laderman's or to any solution from Johnson and McLoughlin's 1986 families, by showing that the distribution of ranks among the 23 coefficient matrices differs: their solution has exactly 2 rank-3 matrices (in products P18 and P20), while Laderman's has 6 and the 1986 families have at most 1 [s:017][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Encode the problem as Brent equations.** For each of the r = 23 multiplications, define three 3×3 coefficient matrices A^(i), B^(i), C^(i), where A^(i) gives the left factor, B^(i) the right factor, and C^(i) maps the product to the correct position in the result [s:008]. The requirement that the signed sum of these rank-1 products equals A·B yields exactly 729 cubic polynomial equations [s:008].

2. **Reduce modulo 2.** Write all 729 equations over GF(2), turning the search into a Boolean satisfiability problem with binary unknowns [s:008]. This is the critical step that makes the problem tractable for SAT solvers [s:009].

3. **Run a SAT solver portfolio.** Deploy approximately 500 SAT solvers and their variants to find satisfying assignments for the modular equations [s:010]. With tuning and improvements, a solution for 23 multiplications can be found in a few days on a single CPU [s:010].

4. **Lift from modulo 2 to modulo 4 and beyond.** Given a solution modulo 2, encode the lifting problem as a new SAT instance modulo 4 and solve it [s:009]. Solutions obtained by this lifting process turned out to be valid over arbitrary rings, meaning they are exact integer/rational solutions [s:009].

5. **Verify the new solution explicitly.** The authors write out all 23 products P01–P23 as explicit linear combinations of matrix entries, verifiable with computer algebra software like Maple [s:012][s:013]. Each product is of the form (linear combination of a_ij) × (linear combination of b_kl), and a signed sum of all 23 products equals each entry of A·B [s:013].

6. **Prove inequivalence via rank distribution.** The equivalence transformations (permutation, cyclic shift, transpose-reverse, rescaling, and sandwiching by invertible matrices U, V, W) preserve the multiset of ranks of the coefficient matrices, up to permutation [s:014][s:015][s:016][s:017]. The new solution has exactly 2 rank-3 matrices, while Laderman's has 6 and the 1986 families have at most 1, proving all solutions are distinct [s:017][s:018].

## 5. Concrete Walkthrough / Core Equation

To make the idea concrete, consider the simplest non-trivial case: Strassen's algorithm for 2×2 matrices using 7 multiplications instead of 8 [s:006]. The core identity is that the product of two 2×2 matrices can be written as a signed sum of 7 products of linear forms [d:toy_check]. We verify this with a small fixed numerical example using `numpy` [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed 2x2 matrices for verification
A = np.array([[1, 2], [3, 4]], dtype=np.int64)
B = np.array([[5, 6], [7, 8]], dtype=np.int64)

# Strassen's 7 products
M1 = (A[0,0] + A[1,1]) * (B[0,0] + B[1,1])
M2 = (A[1,0] + A[1,1]) * B[0,0]
M3 = A[0,0] * (B[0,1] - B[1,1])
M4 = A[1,1] * (B[1,0] - B[0,0])
M5 = (A[0,0] + A[0,1]) * B[1,1]
M6 = (A[1,0] - A[0,0]) * (B[0,0] + B[0,1])
M7 = (A[0,1] - A[1,1]) * (B[1,0] + B[1,1])

# Reconstruct C = A @ B from the 7 products
C11 = M1 + M4 - M5 + M7
C12 = M3 + M5
C21 = M2 + M4
C22 = M1 - M2 + M3 + M6

# Verify against numpy matmul
expected = A @ B
assert C11 == expected[0,0] and C12 == expected[0,1], "C top row mismatch"
assert C21 == expected[1,0] and C22 == expected[1,1], "C bottom row mismatch"
```

This demonstrates the same principle that Laderman and the new method apply at 3×3 scale: express each entry of the product as a signed sum of a fixed number of scalar multiplications of linear forms, using fewer multiplications than the naive n² = 9 for 3×3 [d:toy_check]. The new solution's 23 products P01–P23 follow exactly this pattern, just with more complex linear combinations [s:012][s:013].

## 6. Verification & Where It Breaks

**Verification.** The authors provide their new 23 products in explicit Maple-verifiable form, where each product is a scalar multiplication of two linear combinations of matrix entries, and a signed sum of all 23 products reproduces each of the 9 entries of A·B exactly [s:012][s:013]. The inequivalence proof is rigorous: the rank distribution of the 23 coefficient matrices is an invariant under all known equivalence transformations (permutation, cyclic shift, transpose-reverse, rescaling, and sandwiching), and the new solution's rank profile (exactly 2 rank-3 matrices) differs from Laderman's (6 rank-3 matrices) and from the 1986 families (at most 1 rank-3 matrix) [s:014][s:015][s:016][s:017][s:018].

**Where it breaks / limitations.** The method still uses 23 multiplications — it does not achieve the open goal of 22 [s:002][s:019]. The modular lifting step (mod 2 → mod 4 → general) worked empirically but the authors acknowledge they were "quite lucky" that lifted solutions turned out to be general solutions valid over arbitrary rings [s:009]. The approach finds exact solutions but does not guarantee finding a 22-multiplication solution even if one exists — it merely makes the search more tractable [s:021]. The SAT encoding scales poorly: the 729 cubic equations for 3×3 are already hard, and scaling to larger base-case matrices would produce vastly more equations [s:008][s:010]. Finally, the method is purely a search technique — it does not reveal structural insight into why 23 (or 22) is the right number, only that more solutions exist than previously known [s:003][s:021].
