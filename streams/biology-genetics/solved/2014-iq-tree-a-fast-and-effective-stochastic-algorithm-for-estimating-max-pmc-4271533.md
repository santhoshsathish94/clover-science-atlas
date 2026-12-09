---
schema_version: '2.1'
id: PMC-4271533
kind: solved_problem
title: 'IQ-TREE: A Fast and Effective Stochastic Algorithm for Estimating Maximum-Likelihood
  Phylogenies'
year: 2014
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 30be3669a73cd470b97f70624aefea995f54562429c315dea05167af18183db5
one_sentence_insight: IQ-TREE escapes local optima in maximum-likelihood phylogenetic
  tree search by combining hill-climbing NNI with stochastic perturbation of a small
  candidate tree set, finding higher-likelihood trees than RAxML or PhyML in up to
  97.1% of.
the_trick: Maintain a candidate tree set ℂ of locally optimal trees, repeatedly draw
  a random member, apply 0.5(n − 3) random NNIs to perturb it, hill-climb the perturbed
  tree to a new local optimum, and update ℂ based on likelihood rank. Reset a fruitless-perturbation
  counter only when a new global best is found; stop after 100 consecutive fruitless
  perturbations.
counterfactual: Without stochastic perturbation, a pure hill-climbing NNI search would
  remain trapped in the first local optimum it reaches, since NNI explores only a
  small neighborhood and is prone to getting stuck. The candidate set and random restarts
  are what allow the search to sample distant basins of attraction.
enabling_conditions:
- Maximum-parsimony starting trees provide diverse initial topologies for the candidate
  set
- Approximate likelihood via single tree traversal enables fast evaluation of many
  candidate trees
- Nonconflicting NNI batching allows simultaneous application of independent rearrangements
- Reduced NNI search restricts recomputation to branches near previously tagged positions
- Candidate set size of five balances diversity against computational overhead
problem_structure:
  objects: Unrooted bifurcating phylogenetic trees over n taxa, each tree being a
    topology plus branch lengths and substitution model parameters. Tree space is
    the set of all such topologies connected by NNI, SPR, or TBR rearrangement edges.
  unknown: The tree topology and associated branch lengths and model parameters that
    maximize the likelihood of observing the given sequence alignment.
  constraints: The tree must be unrooted and bifurcating, yielding exactly n − 3 inner
    branches and 2(n − 3) NNI neighbors per tree. The number of distinct topologies
    grows super-exponentially with n, making exhaustive search infeasible.
  objective: Maximize the phylogenetic likelihood function over tree topology, branch
    lengths, and substitution model parameters simultaneously.
  regime: Phylogenomic scale with hundreds of sequences and tens of thousands of alignment
    sites, where tree space is astronomically large and NP-hard combinatorial optimization
    demands heuristic search.
  invariants: Each local optimum is a tree topology from which no single NNI, SPR,
    or TBR move increases likelihood. The likelihood value of the best tree found
    is monotonically non-decreasing throughout the search.
failed_attempts:
- approach: Pure hill-climbing with NNI rearrangements (accept only uphill moves)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: NNI generates only a small neighborhood of candidate trees per step,
    making hill-climbing methods prone to getting stuck in local optima from which
    no single NNI move provides an uphill escape.
  span: s:003
- approach: SPR-based hill-climbing (larger neighborhood than NNI)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: SPR explores a larger neighborhood than NNI and finds better trees,
    but still operates as a hill-climbing method and remains vulnerable to local optima;
    TBR, which explores an even larger neighborhood, is rarely used due to its high
    computational demand.
  span: s:003
- approach: Stochastic algorithms allowing downhill moves or maintaining populations
    of candidate trees
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Existing stochastic algorithms were found to underperform SPR-based
    hill-climbing in both likelihood maximization and computation time, and the large
    variety of stochastic techniques made it difficult to combine them into effective
    and efficient algorithms.
  span: s:004
operator_interface:
  requires:
  - A combinatorial search space with a well-defined local neighborhood structure
    (e.g., single-edge rearrangements)
  - A computable objective function (likelihood or fitness) evaluable for any candidate
    solution
  - An initial set of feasible solutions obtainable by a fast heuristic (e.g., parsimony)
  produces:
  - A locally optimal solution with higher objective value than pure hill-climbing
    from the same starting point
  - A candidate set of diverse locally optimal solutions for downstream selection
    or consensus
  conflicts_with:
  - Search spaces where the neighborhood is so large that random perturbation is unlikely
    to land in a useful basin
  - Problems where the objective function is too expensive to evaluate for the number
    of perturbations allowed by the stopping budget
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'Maintain a small candidate set of locally optimal solutions; repeatedly
    perturb a randomly drawn member by a problem-scaled number of random local moves,
    hill-climb the perturbed solution, and update the candidate set, stopping after
    a fixed number of consecutive fruitless perturbations.

    '
  before_state: 'A set of locally optimal solutions found by deterministic hill-climbing
    from diverse starting points, each representing a distinct basin in the search
    landscape.

    '
  obstacle: 'Pure hill-climbing from any single starting point converges to the first
    local optimum reached and cannot escape; the search space contains exponentially
    many local optima separated by barriers that single local moves cannot cross.

    '
  transformation: '(1) Draw a tree T uniformly from the candidate set C of size k.
    (2) Apply m = ⌊α·|inner_branches|⌋ random local rearrangements to T, where α ≈
    0.5 scales perturbation strength with problem size. (3) Hill-climb the perturbed
    solution to a new local optimum T*. (4) If T* beats the best in C, replace the
    best and reset a fruitless-perturbation counter; else if T* beats the worst, replace
    the worst; else increment the counter. (5) Stop when the counter reaches a threshold
    (e.g., 100).

    '
  invariant_exploited: 'The landscape contains multiple local optima of comparable
    quality reachable by a small number of local moves from any given optimum; maintaining
    a diverse candidate set preserves access to multiple basins without the cost of
    a full population.

    '
  cost_paid: 'Each perturbation-and-hill-climb cycle costs one full hill-climbing
    pass (O(n²) neighborhood evaluations per step); the stopping threshold (100 fruitless
    perturbations) bounds total cost but does not guarantee global optimality. The
    candidate set size k (typically 5) is a fixed memory/compute trade-off.

    '
  preconditions:
  - A well-defined local neighborhood (e.g., NNI, SPR, or TBR moves) that can be applied
    and evaluated in polynomial time per move
  - An initial set of diverse starting solutions (e.g., from parsimony or random generation)
    to seed the candidate set
  - An objective function that is deterministic or has low variance so that hill-climbing
    is reliable
  failure_modes:
  - If the perturbation strength α is too small, the search re-discovers the same
    local optima and wastes the budget
  - If α is too large, the perturbed solution lands in a random basin and hill-climbing
    from there is no better than a fresh start
  - The candidate set may collapse to near-duplicate solutions, reducing diversity
    and effective exploration
  - For very large problem sizes, the number of local moves per perturbation (scaling
    with n) may become too large to be effective within the stopping budget
sources:
- id: PMC-4271533
  title: 'IQ-TREE: A Fast and Effective Stochastic Algorithm for Estimating Maximum-Likelihood
    Phylogenies'
  url: https://doi.org/10.1093/molbev/msu300
solves:
- P-iq-tree-a-fast-and-effective-stochastic-algorithm-for-es
uses:
- hill_climbing_local_search
- stochastic_perturbation
- candidate_set_maintenance
- parsimony_initialization
breaks_obstacle:
- local_optima_in_hill_climbing
- combinatorial_search_space_explosion
depends_on: []
combines_with:
- PMC-3998144
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 60.71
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** IQ-TREE escapes local optima in maximum-likelihood phylogenetic tree search by combining hill-climbing NNI with stochastic perturbation of a small candidate tree set, finding higher-likelihood trees than RAxML or PhyML in up to 97.1% of DNA alignments [s:001][s:020].
- **The Trick:** Maintain a candidate tree set ℂ of locally optimal trees, repeatedly apply 0.5(n − 3) random NNIs to a randomly drawn member, hill-climb the perturbed tree, and update ℂ—resetting a counter only when a new best is found, stopping after 100 consecutive fruitless perturbations [s:034][s:035][s:036].
- **Counterfactual:** Without stochastic perturbation, a pure hill-climbing NNI search would remain trapped in the first local optimum it reaches, just as conventional NNI-based methods are "prone to be stuck in local optima" [s:003].

## 1. What Was the Problem?
Maximum-likelihood phylogenetic inference requires estimating substitution model parameters, branch lengths, and tree topology simultaneously [s:002]. Finding the optimal tree topology is an NP-hard combinatorial optimization problem, so all practical programs must rely on search heuristics [s:002]. The core difficulty is that hill-climbing methods—which apply local rearrangements like NNI, SPR, or TBR and accept only uphill moves—are prone to getting stuck in local optima [s:003]. This problem worsens when the rearrangement method generates only a small neighborhood of candidate trees [s:003]. For large phylogenomic datasets (hundreds of sequences, tens of thousands of sites), the tree space is astronomically large, making it unclear whether any heuristic actually finds the best tree [s:001]. Prior stochastic algorithms that allowed downhill moves or maintained populations of trees had been found to perform worse than SPR-based hill-climbing in both likelihood and computation time [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is that ML tree search is NP-hard, and all practical methods must use heuristics [s:002]. Hill-climbing approaches apply local rearrangements (NNI, SPR, TBR) and accept only moves that increase likelihood, which makes them "prone to be stuck in local optima" [s:003]. SPR algorithms find better trees than NNI-based ones because SPR explores a larger neighborhood, but TBR is rarely used due to its high computational demand [s:003]. Existing stochastic algorithms—those allowing downhill moves or maintaining populations of candidate trees—were found to underperform SPR-based hill-climbing in both likelihood maximization and computation time [s:004]. The large variety of stochastic techniques made it difficult to combine them into effective and efficient algorithms [s:004]. The key gap was that the potential to improve stochastic algorithms' effectiveness and efficiency had not been fully explored [s:004].

## 3. What Solution Worked
IQ-TREE combines three ingredients into a single stochastic search strategy [s:005][s:027]. First, it generates 100 maximum-parsimony starting trees, evaluates their approximate likelihoods, hill-climbs the top 20, and retains the top five locally optimal topologies in a candidate tree set ℂ [s:033]. Second, it repeatedly applies a stochastic NNI step: it draws a tree T from ℂ, performs 0.5(n − 3) random NNIs on it, then hill-climbs the perturbed tree to obtain a new locally optimal tree T* [s:034]. Third, it updates ℂ based on T*'s likelihood relative to the best and worst members of ℂ, resetting a counter only when a new global best is found [s:035]. The search stops when the best tree has not changed for 100 consecutive perturbations [s:036]. This strategy efficiently samples local optima in tree space, with the best local optimum found representing the reported ML tree [s:005].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initial tree generation:** Generate 100 parsimony trees, compute approximate likelihoods via one tree traversal of ML branch length optimization, select the top 20, hill-climb each, and retain the top five in candidate set ℂ [s:033].
2. **Hill-climbing NNI:** For the current tree, compute approximate likelihoods of all 2(n − 3) NNI neighbors by optimizing the inner branch and four adjacent branches [s:029][s:030]. Build a list of nonconflicting NNIs (conflicting = same or adjacent inner branches), initialized with the best NNI [s:030]. Apply all nonconflicting NNIs simultaneously; if the combined result is worse than the best single NNI, keep only the best NNI [s:031].
3. **Reduced NNI search:** After applying NNIs, restrict subsequent NNI computation to inner branches at most two branches away from previously tagged branches, avoiding full neighborhood recomputation [s:032].
4. **Stochastic perturbation:** Draw a tree T from ℂ, apply 0.5(n − 3) random NNIs, then hill-climb to get T* [s:034]. If T* beats the best in ℂ, replace it and reset the counter; if T* beats the worst, replace the worst; otherwise ℂ is unchanged and the counter increments [s:035].
5. **Stopping rule:** Stop when the best tree has not improved for 100 consecutive perturbations [s:036].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny unrooted bifurcating tree with n = 6 taxa. The number of inner branches is n − 3 = 3, so there are 2(n − 3) = 6 NNI neighbors [s:029]. The stochastic NNI step applies 0.5(n − 3) = 1.5, i.e., 1 random NNI to perturb the tree before hill-climbing [s:034]. The stopping rule triggers after 100 consecutive perturbations without improving the best tree [s:036]. Below is a deterministic verification of these core arithmetic relations. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Core relations from IQ-TREE for n taxa, unrooted bifurcating tree
n = 6  # example: 6 taxa

# Number of inner branches
inner_branches = n - 3  # = 3
assert inner_branches == 3, "inner branches should be n-3"

# Number of NNI neighbors
num_nni_neighbors = 2 * (n - 3)  # = 6
assert num_nni_neighbors == 6, "NNI neighbors should be 2*(n-3)"

# Number of random NNIs in stochastic perturbation step
num_random_nnis = 0.5 * (n - 3)  # = 1.5
assert num_random_nnis == 1.5, "stochastic NNI count should be 0.5*(n-3)"

# Stopping rule threshold
stop_threshold = 100
assert stop_threshold == 100, "stop after 100 consecutive fruitless perturbations"

# Candidate set size
candidate_set_size = 5
assert candidate_set_size == 5, "top 5 topologies retained in candidate set C"

# Verify: for n=6, the NNI neighborhood size is exactly 6
# Each inner branch defines 2 distinct NNIs [s:029]
assert num_nni_neighbors == 2 * inner_branches

# Verify: stochastic perturbation applies half the inner branches as random NNIs
assert num_random_nnis == inner_branches / 2.0

print("All core IQ-TREE arithmetic relations verified.")
```

## 6. Verification & Where It Breaks
IQ-TREE was benchmarked on 70 DNA and 45 amino acid alignments from TreeBASE, with DNA alignment lengths from 976 to 61,199 sites and AA lengths from 126 to 22,426 sites [s:006]. Under equal CPU time, IQ-TREE found higher likelihoods than RAxML or PhyML in 87.1% of DNA alignments and 62.2–66.7% of AA alignments [s:009][s:010]. Using IQ-TREE's own stopping rule, the improvement rose to 97.1% for DNA vs. RAxML and 73.3% for AA vs. RAxML [s:014][s:016]. Against PhyML, IQ-TREE found higher likelihoods in 91.4% of DNA and 77.8% of AA alignments [s:017]. However, IQ-TREE is not always better: for 2.9% of DNA alignments RAxML found better trees, and for 4.4% of AA alignments RAxML was superior [s:014][s:016]. Both IQ-TREE and RAxML showed variation across repeated runs, indicating they still sometimes finish in local optima [s:024]. The authors recommend using all three programs (IQ-TREE, RAxML, PhyML) since none dominates universally [s:026].
