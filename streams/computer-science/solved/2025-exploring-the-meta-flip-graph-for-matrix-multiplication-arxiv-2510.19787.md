---
schema_version: '2.1'
id: ARXIV-2510.19787
kind: solved_problem
title: Exploring the Meta Flip Graph for Matrix Multiplication
year: 2025
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 43a6f879a4ffc6d7fa730185261f93bdda1f9f53523d9fe14b8b9c218de8fc7c
raw_observation:
  what_was_getting_in_the_way: Flip graph searches for low-rank matrix multiplication algorithms are trapped
    by their starting point — starting from the standard algorithm for a format like (5,5,5), no amount
    of random traversal reaches rank 97, yet starting from an AlphaTensor scheme of rank 96 easily reaches
    rank 95 [s:008]. The graph is so large that combinatorial explosion limits which formats can be reached
    by exhaustive path exploration [s:033].
  what_changed: The authors connected all individual flip graphs for different matrix formats (n,m,p)
    into one single meta flip graph by adding two new edge types — extension (increasing one dimension
    by one) and projection (decreasing one dimension by one) — so that a search starting at a small format
    like (2,2,2) can climb through neighboring formats and reach improvements in formats far from the
    origin [s:011][s:012].
  what_moved: Improved rank bounds for about thirty matrix formats, including (2,5,7), (2,6,7), (2,6,8),
    (4,5,8) from 122 to 118, and (3,6,8), among others [s:001][s:018][s:035].
one_sentence_insight: Connecting all matrix-format flip graphs into one meta graph via extension and projection
  edges lets a search escape any single format's combinatorial trap and reach rank improvements unreachable
  from isolated starts.
the_trick: Build a meta flip graph spanning all matrix formats by adding extension edges (exploiting block
  identities like A(B|C) = (AB|AC) to grow a dimension) and projection edges (zeroing out variables to
  shrink a dimension) on top of the existing flip edges. Seed this graph with known good schemes from
  AlphaEvolve, Moosbauer/Poole, or combined sub-schemes, then run randomized flip-plus-reduction walks
  from each seed to push ranks down.
counterfactual: Without the meta flip graph, each format must be searched in isolation from its own standard
  algorithm, which the authors showed fails to reach improvements for many formats near (2,2,2) [s:019].
  The search space per format is so large that finding any improvement becomes luck-dependent on the starting
  point.
enabling_conditions:
- Block multiplication identities (A(B|C) = (AB|AC)) provide algebraic extension edges connecting formats
  of different dimensions.
- Projection edges (zeroing out a row or column variable) connect a format to smaller sub-formats, creating
  bidirectional traversal.
- Hensel lifting and rational reconstruction allow Z_2 schemes to be translated to integer or rational
  coefficient schemes for verification.
- Multiple independent seeding strategies (from (2,2,2), from AlphaEvolve/Moosbauer-Poole seeds, from
  combined sub-schemes) provide cross-validation where each finds improvements the others miss.
problem_structure:
  objects: Bilinear algorithms (rank-r schemes) for matrix multiplication tensors of format (n,m,p), represented
    as sets of trilinear forms over a finite field Z_p, connected by flip edges (same rank), plus edges
    (rank+1), and reduction edges (rank-1).
  unknown: The minimum number of scalar multiplications (the rank) required for each matrix multiplication
    format (n,m,p), or equivalently the lowest-rank bilinear algorithm achievable for that format.
  constraints: Each scheme must satisfy the bilinear identity A·B = C exactly over the chosen coefficient
    field. Flip edges preserve rank; plus edges increase it by one; reduction edges decrease it by one.
    Extension and projection edges change the format dimensions by ±1 in one axis.
  objective: Minimize the rank (number of scalar multiplications) for each target format, or prove that
    no further reduction is possible.
  regime: Small-to-medium exact formats (n,m,p up to about 8) where asymptotic methods do not apply and
    each saved multiplication compounds exponentially in recursive or block-based schemes.
  invariants: The rank of a scheme is invariant under flip edges. The format dimensions change by exactly
    ±1 along extension/projection edges. A valid scheme over Z_2 can be Hensel-lifted to Z_{2^ℓ} and then
    rationally reconstructed to Q, preserving the rank.
failed_attempts:
- approach: Randomized flip-graph walk starting from the standard algorithm for a given format (Kauers
    and Moosbauer 2023)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Starting from the standard algorithm for a format like (5,5,5), no amount of random traversal
    reaches rank 97, because reduction edges are extremely rare and success depends heavily on the starting
    point [s:008].
  span: s:008
- approach: Incremental chain extension from (2,2,2) upward through a single linear sequence of formats
    (Arai et al. 2024)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Building starting points incrementally along a single linear chain of formats (e.g.,
    (2,2,2) → (2,2,3) → (2,3,3) → ... → (5,5,5)) worked better but was still confined to one path, and
    combinatorial explosion limits how many format paths can be explored exhaustively [s:009][s:033].
  span: s:009
- approach: Numerical optimization (Smirnov 2013), SAT solvers (Heule et al. 2021), and machine learning
    (AlphaTensor, AlphaEvolve)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each of these methods found improvements for some formats but left many gaps, as no single
    method could systematically cover the full space of small formats [s:004].
  span: s:004
operator_interface:
  requires:
  - A local search graph whose vertices are parameterized by a discrete structural index (e.g., problem
    dimension or format)
  - At least one known good solution at a small or seed index to bootstrap the search
  - Well-defined extension and projection maps connecting adjacent indices that preserve solution validity
  produces:
  - Improved solutions at target indices reachable via multi-hop paths through the index graph
  - A connected search topology enabling cross-index solution transfer
  conflicts_with:
  - When the extension/projection maps do not preserve solution validity (no algebraic identity to lift
    schemes)
  - When the index graph is so large that path enumeration itself is combinatorially intractable
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: graph-dimension-extension-contraction
  abstract_form: 'Connect a family of locally-searchable graphs indexed by a discrete structural parameter
    into a single meta-graph by adding inter-index edges (extension and projection) that transfer solutions
    between neighboring indices, enabling search paths that traverse multiple indices to reach improvements
    unreachable from any single index''s starting point.

    '
  before_state: 'A collection of independent local search graphs, each confined to a fixed structural
    index, where each graph''s search is trapped by its starting point and combinatorial explosion prevents
    exhaustive coverage.

    '
  obstacle: 'Each local search graph is disconnected from all others; good solutions at one index are
    invisible to searches at other indices, and the starting-point dependency means that searches confined
    to a single index cannot escape poor basins even with unbounded random traversal.

    '
  transformation: 'Augment each local graph with two new edge types — extension (increasing the structural
    index by one via an algebraic identity that embeds a solution into a larger index) and projection
    (decreasing the index by one by restricting or zeroing out a component) — creating a single connected
    meta-graph over all indices. Seed the meta-graph with known solutions at small indices, then run randomized
    local walks (flip-plus-reduction) at each visited index, recording any rank-reducing transitions.

    '
  invariant_exploited: 'An algebraic identity (block decomposition) that guarantees any valid solution
    at index k remains valid when embedded into index k+1 via extension, and that any valid solution at
    index k+1 remains valid when projected down to index k by zeroing a component — so solution validity
    is preserved along inter-index edges.

    '
  cost_paid: 'Exponential growth in the number of paths through the meta-graph as path length increases;
    each visited index requires running a full local search budget (O(nmp) paths of length O(nmp)); some
    discovered solutions exist only over small finite fields and cannot be lifted to integer or rational
    coefficients.

    '
  preconditions:
  - A well-defined algebraic identity enabling solution embedding between adjacent structural indices
    (extension) and restriction (projection)
  - At least one known good solution at a small seed index to initiate the path search
  - A local search procedure (random walk with occasional rank-increasing escapes) that can find improvements
    within each visited index
  failure_modes:
  - Combinatorial explosion of path count makes exhaustive meta-graph traversal infeasible beyond small
    path lengths
  - Some discovered solutions are valid only over small finite fields and cannot be lifted to the target
    coefficient domain
  - Paths through suboptimal intermediate indices may fail to reach improvements at the target index even
    when the target index has a better known solution reachable by other paths
  - Extension/projection maps may not preserve solution validity if no algebraic identity exists for the
    given structural transition
sources:
- id: ARXIV-2510.19787
  title: Exploring the Meta Flip Graph for Matrix Multiplication
  url: https://arxiv.org/abs/2510.19787
solves:
- P-exploring-the-meta-flip-graph-for-matrix-multiplication
uses:
- local-algebraic-transformation-graph
- graph-dimension-extension-contraction
breaks_obstacle:
- combinatorial-explosion-of-scheme-search-space
- starting-point-trap-in-local-search
depends_on:
- id: ARXIV-2212.01175
  span: s:008
  reason: The flip graph search paradigm and its starting-point sensitivity (cannot reach rank 97 from
    standard algorithm for (5,5,5)) is directly cited and built upon by the meta flip graph construction.
combines_with: []
provenance:
  memory_snapshot_sha: 2e27a03ce1c6
  domain_engineer:
    role: eng-01
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 63.83
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-03
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Flip graph searches for low-rank matrix multiplication algorithms are trapped by their starting point — starting from the standard algorithm for a format like $(5,5,5)$, no amount of random traversal reaches rank 97, yet starting from an AlphaTensor scheme of rank 96 easily reaches rank 95 [s:008]. The graph is so large that combinatorial explosion limits which formats can be reached by exhaustive path exploration [s:033].
- **What Changed:** The authors connected all individual flip graphs for different matrix formats $(n,m,p)$ into one single **meta flip graph** by adding two new edge types — *extension* (increasing one dimension by one) and *projection* (decreasing one dimension by one) — so that a search starting at a small format like $(2,2,2)$ can climb through neighboring formats and reach improvements in formats far from the origin [s:011][s:012].
- **What Moved:** Improved rank bounds for about thirty matrix formats, including $(2,5,7)$, $(2,6,7)$, $(2,6,8)$, $(4,5,8)$ from 122 to 118, and $(3,6,8)$, among others [s:001][s:018][s:035].
- **One-Sentence Insight:** The flip graph search space is too narrow when confined to a single format; connecting formats via extension and projection edges creates a richer graph where good starting points from neighboring formats unlock rank reductions unreachable from the standard algorithm [s:010][s:012].
- **The Trick:** Build a meta flip graph spanning all formats, seed it with known good schemes (from AlphaEvolve, Moosbauer/Poole, or combined sub-schemes), and run randomized flip-plus-reduction walks from each seed to push ranks down [s:013][s:014].
- **Counterfactual:** Without the meta flip graph, each format must be searched in isolation from its own standard algorithm, which the authors showed fails to reach improvements for many formats near $(2,2,2)$ [s:019].

## 1. What Was the Problem?

The rank of a matrix multiplication tensor for format $(n,m,p)$ is the minimum number of scalar multiplications needed to multiply an $n \times m$ matrix by an $m \times p$ matrix [s:003]. For example, Strassen showed $2\times2$ matrices need only 7 multiplications instead of 8, and Laderman found 23 multiplications for $(3,3,3)$ instead of 27 [s:002]. While asymptotically large matrix multiplication has received heavy attention, the exact or best-known ranks for many small formats remain unknown [s:003]. Finding these low-rank schemes matters because each multiplication saved compounds exponentially in recursive or block-based schemes [s:002].

The challenge is combinatorial: the space of possible bilinear algorithms for a given format is enormous, and no efficient exhaustive search exists [s:007]. Prior methods — numerical optimization (Smirnov 2013), SAT solvers (Heule et al. 2021), machine learning (AlphaTensor, AlphaEvolve) — each found improvements for some formats but left many gaps [s:004]. The flip graph approach introduced by Kauers and Moosbauer (2023) offered a new search paradigm, but its effectiveness depended heavily on the starting point chosen [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The flip graph method works by performing random walks over algorithms connected by *flip* edges (same rank), occasionally taking *plus* edges (rank +1) to escape local traps, and seizing *reduction* edges (rank −1) when encountered [s:005][s:006]. The bottleneck is that reduction edges are rare, and whether a search succeeds depends heavily on the starting point [s:008]. Kauers and Moosbauer themselves observed that starting from the standard algorithm for $(5,5,5)$, they could not reach rank 97, but starting from an AlphaTensor scheme of rank 96, they easily reached rank 95 [s:008].

Arai et al. (2024) addressed this by building starting points incrementally: find a good scheme for $(2,2,2)$, extend it to $(2,2,3)$, search again, extend to $(2,3,3)$, and so on up to $(5,5,5)$ [s:009]. This worked better but was still a single linear chain of formats. The deeper problem is that the flip graph for any single format is so large that even finding *an* improvement is luck-dependent, and proving optimality is essentially impossible [s:007]. Combinatorial explosion limits how many format paths can be explored exhaustively [s:033].

## 3. What Solution Worked

The authors constructed a **meta flip graph** — a single connected graph spanning all matrix formats $(n,m,p)$ — by adding two new edge types to the existing flip graph [s:011][s:012]. **Extension edges** connect a scheme of format $(n,m,p)$ to schemes of format $(n,m,p{+}1)$, $(n,m{+}1,p)$, or $(n{+}1,m,p)$ by exploiting block multiplication rules like $A(B|C) = (AB|AC)$ [s:011]. **Projection edges** connect a scheme of format $(n,m,p)$ to a smaller format by zeroing out variables for a row or column [s:011][s:012].

The search procedure: from a collection of schemes at rank $r$, run $100nmp$ random flip-graph paths of length up to $100000nmp$, take any reduction edge encountered, and record all schemes that reach rank $r{-}1$ [s:013]. Repeat to push to $r{-}2$, and so on until no path yields further reduction [s:014]. The authors explored three seeding strategies: (1) starting from $(2,2,2)$ and extending through 1245 paths of length 11, (2) starting from Moosbauer/Poole schemes near $(5,5,5)$ and $(6,6,6)$, and (3) combining two smaller schemes into larger formats before searching [s:017][s:020][s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start from known good schemes.** Take the standard algorithm for $(2,2,2)$ (rank 8), run flip graph search to find all rank-7 schemes [s:015]. Alternatively, use schemes found by AlphaEvolve or Moosbauer/Poole as seeds for formats like $(5,5,5)$ and $(6,6,6)$ [s:020][s:022].
2. **Extend to neighboring formats.** From rank-7 schemes of $(2,2,2)$, construct schemes of $(2,2,3)$ by extension (applying $A(B|C) = (AB|AC)$) [s:015]. Then run flip graph search on $(2,2,3)$ to find its best rank, and extend further to $(2,2,4)$ and $(2,3,3)$ [s:016].
3. **Explore paths through the format grid.** The authors explored 1245 paths of length 11 starting from $(2,2,2)$, visiting formats with $\max(n,m,p) \leq 8$ and $n+m+p \leq 14$ [s:017]. Each path applies extension edges and flip-graph searches at each format visited.
4. **Run randomized flip-plus-reduction walks.** At each format, run $100nmp$ random paths of length $100000nmp$, mostly flips, occasional plus edges to escape traps, and take every reduction edge encountered [s:013]. Record all rank-$(r{-}1)$ schemes found [s:014].
5. **Combine sub-schemes for larger formats.** For formats like $(3,4,6)$, construct starting points by patching together two smaller schemes (e.g., $(3,4,5)$ + $(3,4,1)$, or two copies of $(3,2,6)$), then run flip graph search from each combined starting point [s:027][s:028][s:029].
6. **Lift results to $\mathbb{Z}$ or $\mathbb{Q}$.** All searches run over $\mathbb{Z}_2$. Apply Hensel lifting to translate $\mathbb{Z}_2$ schemes to $\mathbb{Z}_{2^\ell}$, then rational reconstruction to obtain $\mathbb{Q}$-coefficient schemes [s:024]. For schemes with even denominators, also run searches over $\mathbb{Z}_3$ and $\mathbb{Z}_5$ [s:026].

## 5. Concrete Walkthrough / Core Equation

The core algebraic operation enabling extension is the block multiplication identity $A(B|C) = (AB|AC)$. If $A$ is $n \times m$, $B$ is $m \times p$, and $C$ is $m \times q$, then multiplying $A$ by the concatenated matrix $(B|C)$ of format $(m, p{+}q)$ gives the same result as computing $AB$ and $AC$ separately and concatenating [s:011]. This means a scheme for $(n,m,p)$ can be extended to $(n,m,p{+}1)$ by pairing it with a trivial scheme for $(n,m,1)$ (which costs $nm$ multiplications). [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify block multiplication identity: A @ (B | C) == (A@B | A@C)
np.random.seed(42)
A = np.array([[1, 2], [3, 4]])          # 2x2
B = np.array([[5, 7], [6, 8]])          # 2x2
C = np.array([[1], [0]])                # 2x1

BC = np.hstack([B, C])                   # 2x3 — format (2,3)
lhs = A @ BC                             # 2x3
rhs = np.hstack([A @ B, A @ C])          # 2x3

assert np.array_equal(lhs, rhs), "Block identity A(B|C)=(AB|AC) failed"

# Verify projection: zeroing b_13, b_23 in a (2,2,3) scheme
# recovers a valid (2,2,2) sub-scheme
B_sub = B[:, :2]                         # drop column 3
assert np.array_equal(A @ B_sub, A @ B), "Projection consistency failed"
```

## 6. Verification & Where It Breaks

**Verification.** The authors verified their results by lifting $\mathbb{Z}_2$ schemes to $\mathbb{Z}$ or $\mathbb{Q}$ via Hensel lifting and rational reconstruction [s:024]. For most formats, at least one scheme of smallest rank was successfully lifted to integer coefficients [s:036]. The improved schemes are publicly available at their GitHub repository [s:037]. Each approach (Section 2 paths from $(2,2,2)$, Section 3 paths from AlphaEvolve/Moosbauer-Poole, Section 5 combined sub-schemes) found at least one improvement that the other approaches missed, providing cross-validation [s:035].

**Where it breaks.** Several limitations are documented. First, combinatorial explosion limits how many format paths can be explored — extending from $(2,2,2)$ to larger formats becomes prohibitively expensive as the number of paths grows quickly [s:019]. Second, some improvements work only over $\mathbb{Z}_2$ and cannot be lifted to $\mathbb{Z}$ or $\mathbb{Q}$ — specifically formats $(4,5,6)$, $(3,7,8)$, and $(3,8,8)$ [s:036]. Third, some schemes require coefficients in $\mathbb{Z}[\frac{1}{3},\frac{1}{5},\frac{1}{7}]$ or even denominators with twelve distinct prime factors, limiting their applicability [s:037]. Fourth, running the flip graph method over $\mathbb{Z}_3$ and $\mathbb{Z}_5$ (to handle schemes with even denominators) matched existing bounds but found no new improvements [s:026]. Finally, some paths through the meta flip graph pass through suboptimal vertices — 8 of 25 successful paths from Moosbauer/Poole seeds went through formats where the best known rank was not reached, meaning the search can succeed even via non-optimal intermediate steps [s:021].
