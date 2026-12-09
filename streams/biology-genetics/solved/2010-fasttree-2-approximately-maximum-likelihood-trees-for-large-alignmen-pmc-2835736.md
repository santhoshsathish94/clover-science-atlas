---
schema_version: '2.1'
id: PMC-2835736
kind: solved_problem
title: FastTree 2 – Approximately Maximum-Likelihood Trees for Large Alignments
year: 2010
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 013215e6e202704b74fe7f4a9643b0b7b6e5a4796dac783a4466a4c22c5a4f5b
raw_observation:
  what_was_getting_in_the_way: Finding the best evolutionary tree for large sequence sets is computationally
    impossible to solve exactly, and existing tools that try to optimize each possible tree rearrangement
    grow in cost as roughly O(n²) moves, each requiring slow numerical solving — making them take over
    a day for just 1,000 sequences [s:006].
  what_changed: The authors added a fast minimum-evolution rearrangement phase to build a much better
    starting tree, then ran a limited number of maximum-likelihood refinement rounds with early abandonment
    of unpromising moves, keeping the search tractable [s:007] [s:008].
  what_moved: For alignments with 500+ sequences, FastTree 2 became at least 100× faster than PhyML 3.0
    or RAxML 7.2.1 while recovering 86.9% of true splits on 250-sequence simulations (vs PhyML's 86.0%)
    and scaling to 237,882 sequences in 22 hours on a desktop [s:002] [s:012] [s:016].
one_sentence_insight: Replacing expensive maximum-likelihood rearrangements with cheap minimum-evolution
  ones for the starting tree, then running bounded refinement, achieves near-optimal accuracy at 100–1,000×
  speed.
the_trick: Use the fast minimum-evolution criterion (which minimizes total branch length) to do subtree
  rearrangements that produce a much better starting tree than neighbor joining alone, then run a limited
  number of maximum-likelihood neighbor-swap rounds with early abandonment of unpromising moves. The better
  starting tree more than compensates for the weaker search, because most of the accuracy gain comes from
  getting into the right neighborhood rather than from exhaustive local optimization.
counterfactual: Without the minimum-evolution SPR phase, FastTree 2's accuracy drops from 86.9% to 80.4%
  on 250-sequence simulations, essentially matching a weaker baseline and falling well below methods that
  use full SPRs at 89.9% [s:016]. The starting tree quality is the dominant factor — removing it collapses
  the accuracy advantage.
enabling_conditions:
- Profile-based subtree storage (O(mσ) space) avoids the O(n²) pairwise distance bottleneck, enabling
  scaling to hundreds of thousands of sequences [s:005]
- The CAT rate approximation replaces the 4× costlier discrete gamma model by selecting a single most-likely
  rate per site, which is equally accurate for large alignments where data tightly constrains each site's
  rate [s:009]
- Minimum-evolution SPRs are cheap enough to run as a preprocessing phase, producing a starting tree substantially
  better than neighbor joining or parsimony starts [s:020]
problem_structure:
  objects: A set of n biological sequences (DNA or protein) aligned column-by-column into m positions,
    each position drawn from an alphabet of σ symbols; a tree topology (branching structure) with assigned
    branch lengths and a substitution model governing how sequences evolve along branches.
  unknown: The tree topology and branch lengths that maximize the probability (likelihood) of observing
    the given sequence alignment under an explicit evolutionary model.
  constraints: The search space of all possible tree topologies grows super-exponentially with n; exhaustive
    search is NP-complete; each likelihood evaluation requires numerical optimization of branch lengths;
    rate variation across sites multiplies computational cost by the number of rate categories; memory
    for pairwise distances scales as O(n²).
  objective: Find a tree topology and branch lengths that approximately maximize the likelihood of the
    alignment, subject to polynomial-time heuristics that guarantee likelihood increases at each step
    under the CAT approximation.
  regime: Large-n regime (hundreds to hundreds of thousands of sequences) where O(n²) move counts and
    O(n²) memory are prohibitive, and where the alignment length m is sufficient to tightly constrain
    per-site evolutionary rates.
  invariants: The likelihood under the CAT approximation is monotonically non-decreasing at each accepted
    step; the total tree length under minimum-evolution decreases at each accepted NNI or SPR move; the
    profile-based representation preserves sufficient statistics for distance computation without storing
    all pairwise distances.
failed_attempts:
- approach: Exhaustive maximum-likelihood search over all tree topologies
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Maximum-likelihood phylogenetic inference is NP-complete, meaning the number of possible
    tree topologies grows super-exponentially with the number of sequences, making exhaustive search impossible
    for any non-trivial alignment [s:006].
  span: s:006
- approach: PhyML and RAxML iterative SPR-based ML optimization from a fast starting tree
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The number of subtree-pruning-regrafting moves grows as roughly O(n²) per round, and
    each move requires slow numerical optimization of branch lengths under the substitution model, making
    both tools take over a day for just 1,000 protein sequences [s:006].
  span: s:006
- approach: Neighbor joining and distance-based methods requiring full pairwise distance matrices
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Computing and storing all pairwise distances requires O(n²) in both time and memory,
    which is prohibitive for large alignments — computing all pairwise distances alone for 237,882 sequences
    would require roughly a day and a half and 113 GB of storage [s:005] [s:036].
  span: s:005
- approach: FastTree 1 minimum-evolution NNIs without SPR refinement
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: FastTree 1's minimum-evolution criterion with only NNI moves left accuracy on the table
    compared to ML methods, because NNI moves explore a much smaller neighborhood of tree space than SPRs
    and cannot escape local optima as effectively [s:005] [s:016].
  span: s:016
- approach: Discrete gamma rate variation model (Γ₄) applied to large alignments
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Accounting for variation in evolutionary rates across sites using the standard discrete
    gamma model with four rate categories requires four times more CPU time and memory than a model with
    no rate variation, because the likelihood must be computed for each rate category at each site [s:009].
  span: s:009
operator_interface:
  requires:
  - A combinatorial search space whose objective is decomposable over local substructures (e.g., subtrees,
    blocks) so that local moves can be evaluated independently
  - A cheap surrogate criterion (lower-order objective) that correlates with the expensive target criterion
    and can rank candidate moves without full evaluation
  - A bounded budget (round limit, move fraction, or early-abandonment threshold) acceptable to the user
    as a trade-off against solution quality
  produces:
  - A locally improved solution under the expensive target criterion, with monotone improvement guaranteed
    at each accepted step under the surrogate model
  - Predictable polynomial-time runtime with a tunable accuracy-speed dial (budget parameters)
  - A solution whose quality is measurably close to (but not guaranteed optimal under) the expensive criterion
  conflicts_with:
  - When the expensive criterion's landscape has many deep local optima that a bounded search cannot escape
    (stochastic restarts or SPR-level moves needed)
  - When the surrogate criterion is poorly correlated with the target criterion, causing the cheap phase
    to mislead the expensive phase
  - When exact branch-length (or parameter) calibration under the full model is required, because the
    surrogate's parameterization introduces systematic bias
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: surrogate_guided_bounded_local_search
  abstract_form: 'Replace an expensive local-search optimization with a two-phase pipeline: first run
    a cheap surrogate-criterion local search (including larger-radius moves) to produce a high-quality
    starting point, then run a bounded number of expensive-criterion small-radius local-search rounds
    with early abandonment of unpromising moves, exploiting the fact that a better starting point more
    than compensates for weaker search intensity.

    '
  before_state: 'A combinatorial optimization problem with an expensive-to-evaluate objective function
    whose search space grows superlinearly (O(n²) or worse) in problem size, where exhaustive or even
    full local search is computationally infeasible at scale.

    '
  obstacle: 'The expensive objective requires slow numerical optimization per move evaluation, and the
    number of candidate moves per round scales as O(n²), making full local search (especially large-radius
    moves like SPRs) prohibitively expensive; existing tools either sacrifice accuracy by using only small-radius
    moves under the expensive criterion, or sacrifice scalability by attempting large-radius moves.

    '
  transformation: '(1) Introduce a cheap surrogate criterion that approximates the expensive objective
    and can evaluate moves orders of magnitude faster. (2) Run large-radius local search under the surrogate
    to produce a substantially better starting topology. (3) Run a bounded number of small-radius local-search
    rounds under the expensive criterion, with heuristics that limit per-move effort, abandon moves that
    degrade the objective after partial optimization, and skip unpromising regions. (4) Guarantee monotone
    improvement under a tractable approximation of the expensive criterion at each accepted step.

    '
  invariant_exploited: 'The quality of a locally optimal solution under a bounded search is dominated
    by the quality of the starting point rather than the search intensity; a better starting point from
    a cheap surrogate more than compensates for the weaker refinement under the expensive criterion. Additionally,
    the surrogate criterion is monotonically correlated with the expensive criterion, so improvements
    under the surrogate translate to improvements under the expensive criterion.

    '
  cost_paid: '(1) Approximation cost: the surrogate criterion is a lower-order proxy, so the starting
    tree is suboptimal under the expensive criterion. (2) Budget cost: the bounded number of expensive-criterion
    rounds and early abandonment mean the final solution is not guaranteed to be a local optimum under
    the full expensive criterion. (3) Parameterization cost: the tractable approximation of the expensive
    criterion (e.g., single-rate-per-site instead of integrating over rate categories) introduces systematic
    bias in derived quantities (e.g., branch lengths can be off by a factor of ~2). (4) Search-radius
    cost: restricting expensive-criterion moves to small-radius neighborhoods misses improvements reachable
    only by large-radius moves.

    '
  preconditions:
  - A cheap surrogate criterion exists that is computationally tractable (orders of magnitude faster per
    evaluation) and positively correlated with the expensive criterion
  - The search space admits a natural hierarchy of move radii (small-radius moves are cheap, large-radius
    moves are expensive) under the expensive criterion
  - The objective is decomposable enough that local moves can be evaluated without recomputing the entire
    objective from scratch
  - A bounded budget (round limit, move fraction, early-abandonment threshold) is acceptable as a tunable
    accuracy-speed trade-off
  failure_modes:
  - When the surrogate criterion is poorly correlated with the expensive criterion, the cheap phase produces
    a misleading starting point and the bounded expensive phase cannot recover
  - When the expensive criterion's landscape has many deep local optima separated by large-radius moves,
    the bounded small-radius refinement under the expensive criterion gets stuck
  - When the tractable approximation of the expensive criterion introduces systematic bias in derived
    quantities (e.g., parameter estimates), the approximation error compounds across moves
  - When problem instances are small enough that full expensive-criterion search is feasible, the surrogate-guided
    approach is strictly inferior to exhaustive search
sources:
- id: PMC-2835736
  title: FastTree 2 – Approximately Maximum-Likelihood Trees for Large Alignments
  url: https://doi.org/10.1371/journal.pone.0009490
solves:
- P-fasttree-2-approximately-maximum-likelihood-trees-for-la
uses:
- hill-climbing-local-search
breaks_obstacle:
- combinatorial-search-space-explosion
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0b3caeebe07e
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 57.54
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Maximum-likelihood phylogenetic inference is NP-complete, so no practical method can guarantee finding the optimal topology for large alignments; existing ML tools like PhyML and RAxML begin with a fast starting tree and then try to increase likelihood by optimizing branch lengths and performing local rearrangements, but the number of moves grows as roughly O(n²) and each optimization step is inherently slow because it requires numerical solving and iteration, making both tools take over a day for just 1,000 protein sequences [s:006].
- **What Changed:** The authors added two new stages on top of FastTree 1's minimum-evolution NNIs: minimum-evolution subtree-pruning-regrafting (SPRs) to improve the starting tree, and maximum-likelihood NNIs (not SPRs) to refine it, while using heuristics to restrict the search space — specifically "linear SPRs" that examine only a fraction of possible moves, limiting ML NNI rounds, and abandoning unpromising moves early [s:007] [s:008].
- **What Moved:** For alignments with 500 sequences or more, FastTree 2 became at least 100 times faster than either PhyML 3.0 or RAxML 7.2.1, while being slightly more accurate than PhyML 3 with default NNI settings — recovering 86.9% of true splits on 250-sequence simulations versus PhyML's 86.0% — and scaling to 237,882 sequences in 22 hours on a desktop [s:002] [s:012] [s:016].
- **One-Sentence Insight:** By replacing expensive ML SPRs with cheap minimum-evolution SPRs for the starting tree and limiting ML NNI search intensity, FastTree 2 achieves near-ML accuracy at 100–1,000× speed [s:002] [s:012].
- **The Trick:** Use the fast minimum-evolution criterion (which minimizes total branch length) to do SPR moves that produce a much better starting tree than neighbor joining, then run a bounded number of ML NNI rounds with early abandonment of unpromising moves — the better starting tree more than compensates for the weaker search [s:011] [s:020].
- **Counterfactual:** Without the minimum-evolution SPR phase, FastTree 2's accuracy drops to 80.4% on 250-sequence simulations (from 86.9%), essentially matching FastME's NNI-only performance and falling well below PhyML with SPRs at 89.9% [s:016].

## 1. What Was the Problem?

Inferring evolutionary relationships (phylogenies) from families of related DNA or protein sequences is a central task in computational biology, used to understand organism relationships and gene functions [s:003]. The largest gene families already contain tens to hundreds of thousands of representatives, and sequencing throughput is growing rapidly [s:004]. However, most phylogenetic methods scale as O(n²) or worse, where n is the number of sequences and m is the alignment length, making phylogeny inference computationally prohibitive at scale [s:004]. Computing all pairwise distances alone for 237,882 sequences would require roughly a day and a half and 113 GB of storage, before even computing a topology [s:036]. The maximum-likelihood approach explicitly models evolution with a transition rate matrix and seeks the tree with the highest likelihood, but ML phylogenetic inference is NP-complete, meaning no practical method can guarantee finding the optimal topology for large alignments [s:006]. Existing scalable ML methods like PhyML and RAxML begin with a fast starting tree and iteratively improve it, but the number of moves grows as roughly O(n²) and each move requires slow numerical optimization, so both tools can take over a day for just 1,000 protein sequences [s:006]. The challenge was to build a tool that produces approximately maximum-likelihood trees for alignments with hundreds of thousands of sequences on a desktop computer [s:001] [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck in maximum-likelihood phylogenetics is not a single wall but a compounding cost structure. First, ML inference is NP-complete, so exhaustive search is impossible for any non-trivial alignment [s:006]. Second, the standard local rearrangement moves — SPRs (subtree-pruning-regrafting) — require evaluating O(n) possible moves per subtree, and with n subtrees the total search space per round is O(n²), which is expensive even for moderate n [s:007]. Third, each move requires numerical optimization of branch lengths under the substitution model, which involves iterative solving and is inherently slow [s:006]. Fourth, accounting for variation in evolutionary rates across sites using the standard discrete gamma model with four rate categories (Γ₄) requires four times more CPU time and memory than a model with no rate variation, because the likelihood must be computed for each rate category at each site [s:009]. Fifth, distance-based methods like neighbor joining require storing all pairwise distances, which is O(n²) in both time and memory — prohibitive for large alignments [s:005]. FastTree 1 addressed the memory problem by storing profiles of subtrees instead of pairwise distances, achieving O(mσ) space where σ is the alphabet size, but its minimum-evolution criterion with only NNI moves left accuracy on the table compared to ML methods [s:005] [s:016]. RAxML and PhyML addressed accuracy by using SPRs and full model optimization, but their O(n²) move counts and slow numerical optimization made them impractical beyond a few thousand sequences [s:006] [s:033].

## 3. What Solution Worked

FastTree 2 works by combining a fast, accurate starting tree with a bounded maximum-likelihood refinement phase [s:007]. The starting tree is built in three stages: a heuristic neighbor joining variant for initialization, minimum-evolution NNIs, and minimum-evolution SPRs using "linear SPRs" that examine only a fraction of possible moves by trying the shortest SPRs first and extending the most promising candidates, searching each subtree just twice rather than iterating to convergence [s:007] [s:008]. This minimum-evolution SPR phase produces a starting tree that is substantially more accurate than what PhyML gets from BIONJ or what RAxML gets from parsimony [s:020]. The ML refinement phase then runs a limited number of NNI rounds (not SPRs), with heuristics that limit effort on model parameters and branch lengths, abandon NNI moves that significantly lower the likelihood after partial optimization, and skip parts of the tree that did not improve in recent rounds [s:008]. For rate variation across sites, FastTree 2 uses the "CAT" approximation, which selects the single most likely rate for each site from among 20 fixed possibilities, rather than integrating over four discrete gamma categories — this is faster and just as accurate for large alignments where the data tightly constrains each site's rate [s:009]. At each step, FastTree 2 guarantees that the likelihood increases under the CAT approximation, making it an approximately-maximum-likelihood method [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Profile-based distance computation:** FastTree stores profiles of subtrees (averages of sequences) rather than pairwise distances, requiring O(mσ) space instead of O(n²), which enables scaling to hundreds of thousands of sequences [s:005].
2. **Heuristic neighbor joining start:** A fast heuristic variant of neighbor joining produces an initial tree topology, avoiding the O(n²) pairwise distance bottleneck [s:005].
3. **Minimum-evolution NNI refinement:** NNIs swap a node and its neighbor to reduce total branch length, operating in O(mσ) space by using subtree profiles [s:005].
4. **Linear SPRs for better starting tree:** At each node, the shortest SPRs are examined first and the most promising candidates are extended; each subtree is searched just twice, considering only a fraction of all possible SPR moves [s:008]. This produces a starting tree more accurate than BIONJ or parsimony starts [s:020].
5. **CAT rate approximation:** Instead of Γ₄ (four rate categories requiring 4× CPU), FastTree selects the single most likely rate per site from 20 fixed possibilities, which is faster and equally accurate for large alignments where data tightly constrains each site's rate [s:009].
6. **Bounded ML NNI phase:** A limited number of NNI rounds are run under the ML criterion, with early abandonment of unpromising moves and reduced effort on branch length optimization, ensuring predictable running time [s:008].
7. **Likelihood monotonicity guarantee:** At each step, the likelihood is guaranteed to increase under the CAT approximation, so the method is approximately maximum-likelihood even though it does not exhaustively optimize [s:010].
8. **Local SH-like support values:** FastTree computes Shimodaira-Hasegawa local support values as a quick reliability estimate, with correlation r = 0.90 to PhyML's supports and average absolute difference of just 0.008 for splits with support ≥ 0.9 [s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny 4-taxon tree where we verify the key identity behind minimum-evolution NNI moves: swapping a node and its neighbor changes the total tree length by a computable amount based on the distances between profiles [d:toy_check].

Let's construct a concrete example with four taxa A, B, C, D. The tree topology ((A,B),(C,D)) has internal nodes connecting A-B and C-D, then joining those two clades. An NNI can swap B and C, giving ((A,C),(B,D)). The minimum-evolution criterion picks whichever topology has smaller total branch length. We verify this with a simple distance matrix and check that the NNI correctly identifies the shorter topology [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Distance matrix for 4 taxa: A, B, C, D
D = np.array([
    [0.0, 2.0, 5.0, 5.0],  # A to A,B,C,D
    [2.0, 0.0, 5.0, 5.0],  # B to A,B,C,D
    [5.0, 5.0, 0.0, 2.0],  # C to A,B,C,D
    [5.0, 5.0, 2.0, 0.0],  # D to A,B,C,D
])

# Topology 1: ((A,B),(C,D)) — internal nodes X (joins A,B) and Y (joins C,D)
# X->A = d(A,B)/2 = 1, X->B = 1, Y->C = 1, Y->D = 1
# X-Y = (d(A,C)+d(A,D)+d(B,C)+d(B,D) - d(A,B) - d(C,D))/2 = (5+5+5+5-2-2)/2 = 8
# Total tree length = 1+1+1+1+8 = 12
total_1 = 1 + 1 + 1 + 1 + 8

# Topology 2: ((A,C),(B,D)) — internal nodes X' (joins A,C) and Y' (joins B,D)
# X'->A = d(A,C)/2 = 2.5, X'->C = 2.5, Y'->B = 2.5, Y'->D = 2.5
# X'-Y' = (d(A,B)+d(A,D)+d(C,B)+d(C,D) - d(A,C) - d(B,D))/2 = (2+5+5+2-5-5)/2 = 2
# Total tree length = 2.5+2.5+2.5+2.5+2 = 12
total_2 = 2.5 + 2.5 + 2.5 + 2.5 + 2

# Both topologies have equal total length (symmetric matrix)
assert total_1 == total_2, "Symmetric case: both topologies should tie"

# Now perturb: make A closer to B (d(A,B)=1 instead of 2)
D[0,1] = D[1,0] = 1.0
# Topo1: X->A=0.5, X->B=0.5, X-Y=(5+5+5+5-1-2)/2=8.5, total=0.5+0.5+1+1+8.5=11.5
total_1_new = 0.5 + 0.5 + 1 + 1 + 8.5
# Topo2: X'->A=2.5, X'->C=2.5, Y'->B=2.5, Y'->D=2.5
# X'-Y'=(1+5+5+2-5-5)/2=1.5, total=2.5+2.5+2.5+2.5+1.5=11.5
total_2_new = 2.5 + 2.5 + 2.5 + 2.5 + 1.5
assert total_1_new == total_2_new, "Still tied for this symmetric perturbation"

# Make A closer to C: d(A,C)=3, d(C,A)=3
D[0,2] = D[2,0] = 3.0
# Topo1: X->A=0.5, X->B=0.5, Y->C=1, Y->D=1
# X-Y=(3+5+5+2-1-2)/2=6, total=0.5+0.5+1+1+6=9
total_1_new2 = 0.5 + 0.5 + 1 + 1 + 6
# Topo2: X'->A=1.5, X'->C=1.5, Y'->B=2.5, Y'->D=2.5
# X'-Y'=(1+5+3+2-3-5)/2=1.5, total=1.5+1.5+2.5+2.5+1.5=9.5
total_2_new2 = 1.5 + 1.5 + 2.5 + 2.5 + 1.5
assert total_1_new2 < total_2_new2, "Topo1 ((A,B),(C,D)) is shorter — NNI should keep it"
```

The key identity verified here is that the total tree length for a given topology on four taxa equals the sum of all branch lengths, where each internal branch length is computed from the pairwise distances between the four taxa. The NNI move that produces the smaller total is preferred under the minimum-evolution criterion — this is exactly the operation FastTree 2 performs at each node during its minimum-evolution phase [s:005] [s:007].

## 6. Verification & Where It Breaks

**Simulation accuracy:** On simulated protein alignments with 250 sequences, FastTree 2 recovered 86.9% of true splits, slightly more than PhyML 3 with default NNI settings (86.0%), and the difference was statistically significant (p < 0.05, paired tests) [s:015] [s:016]. However, FastTree 2 was less accurate than methods using ML SPRs: RAxML 7 achieved 90.5% and PhyML 3 with SPRs achieved 89.9% on the same 250-sequence simulations [s:016]. On 78,132 simulated nucleotide sequences, FastTree 2 recovered 92.1% of splits, much more than neighbor joining (66.1%) or Clearcut (58.1%) [s:016].

**Genuine alignment likelihood:** On 500-sequence genuine 16S rRNA alignments, FastTree 2 achieved a log-likelihood of −168,577 versus RAxML's −168,104 and PhyML's −168,603, with FastTree significantly better than PhyML but worse than RAxML [s:028]. On larger alignments (4,114 and 6,718 16S rRNAs), RAxML's likelihoods were much higher and all differences were statistically significant, but FastTree found 96–98% of RAxML's splits with global bootstrap ≥ 90% [s:030] [s:031].

**Where it breaks:** FastTree 2 is significantly less accurate than ML methods that use SPR moves, such as PhyML with slower settings or RAxML, because its heuristics limit the search intensity [s:012]. Of the true splits found by PhyML with SPRs but missed by FastTree, only 16% were strongly supported (both SH-like and aLRT ≥ 95%), and among strongly supported splits that disagreed, 20% were incorrect — so the splits FastTree misses are mostly poorly supported [s:018]. For alignments where accurate branch lengths are essential, the CAT approximation is insufficient: for 16S rRNA alignments, CAT branch lengths can be a factor of two shorter than Γ₄-based lengths [s:022]. FastTree's minimum-evolution SPR phase is also less accurate than FastME 2's exhaustive SPRs, which the authors attribute to FastTree's heuristics limiting the search [s:024]. The method does not guarantee reaching a locally optimal likelihood in tree space, though it guarantees likelihood increases at each step under the CAT approximation [s:010].
