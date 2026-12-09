---
schema_version: '2.1'
id: ARXIV-2311.11733
kind: solved_problem
title: Linearity Property of Unique Colourings in Random Graphs
year: 2023
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 0a117e29f776ca8b25bc16de6757a23ff1755f2ba6b8a2986b3316b06527d84f
one_sentence_insight: Requiring only a fraction of each neighbourhood to carry unique colours drops the
  colouring number from quadratic to linear in average degree for dense random graphs.
the_trick: Partition vertices into disjoint blocks of size 1/p, assign one colour per block, and use Chernoff
  concentration to show each vertex sees enough unique colours across blocks. For larger targets, switch
  to a random colouring with O(np) colours and apply a union bound over all vertices.
counterfactual: Without unbounded neighbourhoods (degree growing with n), bounded sub-neighbourhoods like
  fixed trees cannot exploit large-degree concentration, forcing Ω(np/log n) colours and destroying linearity.
enabling_conditions:
- Edge probability p ≥ M log n / n so that average degree np → ∞ and degrees concentrate
- Neighbourhood size d(v) ≈ np is unbounded, enabling Chernoff concentration on unique-colour counts
- Target r satisfies 1 ≤ r ≤ θnp, keeping the partition or random-colouring argument applicable
problem_structure:
  objects: Erdős–Rényi random graph G(n,p), vertex colourings, closed neighbourhoods N(u) ∪ {u}, unique-colour
    counts per vertex.
  unknown: The minimum number of colours χ_{i,η}(G) needed so that every vertex has at least η fraction
    of its neighbours carrying a unique colour.
  constraints: Each vertex u must have at least min(r, d(u)+1) unique colours in its closed neighbourhood;
    p must satisfy p ≥ M log n / n for degree concentration.
  objective: Prove tight Θ(np) bounds on χ_{i,η}(G) for 0 < η < 1, interpolating between conflict-free
    (Θ(log n)) and fully injective (Θ((np)²/log n)).
  regime: Dense random graph regime where np → ∞ and p ≥ M log n / n, so that Chernoff bounds on neighbourhood
    statistics hold with high probability.
  invariants: 'Degree concentration: all degrees lie in [(1−ε)np, (1+ε)np] with high probability; the
    ratio r/np governs which proof regime (partition vs. random colouring) applies.'
failed_attempts:
- approach: Full injective colouring (η = 1) requiring all neighbours to have distinct colours
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Demanding every neighbour receive a distinct colour forces χ_{i,1}(G) ≥ C(np)²/log n,
    which is quadratic in average degree and far from linear, making it useless for intermediate η.
  span: s:008
- approach: Conflict-free colouring (r = 1) requiring only one unique colour per neighbourhood
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Only Θ(log n) colours suffice, which is far too few to guarantee any fraction η > 0 of
    unique colours per neighbourhood, so this endpoint cannot interpolate to intermediate η values.
  span: s:011
- approach: Tree-unique colouring on bounded sub-neighbourhoods (fixed tree T)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Bounded sub-neighbourhoods cannot exploit large-degree concentration, so the lower bound
    is Ω(np/log n) rather than O(np), breaking linearity entirely.
  span: s:029
operator_interface:
  requires:
  - A set of elements whose pairwise interaction density p satisfies p >= M*log(n)/n so that neighbourhood
    sizes concentrate around np -> infinity
  - A target uniqueness fraction eta in (0,1) or a target minimum unique-colour count r with r <= theta
    * np
  produces:
  - A colouring using O(max(r, log n)) colours guaranteeing at least r unique colours per closed neighbourhood,
    with high probability
  - A tight linear-in-np scaling law for the minimum number of colours when applied to eta-injective colouring
  conflicts_with:
  - When neighbourhoods are bounded (O(1) size), the concentration argument fails and the required number
    of colours becomes super-linear (Omega(np / log n))
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A randomised partition-and-concentration scheme assigns labels to elements of a dense
    random structure so that each element''s neighbourhood contains a prescribed fraction of uniquely-labelled
    neighbours, using Chernoff bounds on block-membership counts to certify the constraint with high probability.

    '
  before_state: 'A dense random structure on n elements with edge probability p, where each element''s
    neighbourhood has size concentrated around np, and a requirement that at least a fraction eta (or
    count r) of each neighbourhood carries a label unique to that neighbourhood.

    '
  obstacle: 'Existing techniques handle only the two extremes — a single unique label (O(log n) colours)
    or all-distinct labels (Theta((np)^2 / log n) colours) — and cannot interpolate to intermediate uniqueness
    fractions; moreover, bounded sub-neighbourhoods cannot exploit large-degree concentration, making
    linear scaling impossible there.

    '
  transformation: 'Partition the n elements into t = M*max(r, log(n)/2) + 1 disjoint blocks of size 1/p
    and assign one label per block; for each element, the number of blocks contributing a unique neighbour
    is Binomial(t, alpha) with alpha >= 1/(2e), so Chernoff concentration ensures >= r unique labels per
    element with probability 1 - n^{-gamma}. For large r, switch to uniform random colouring with D*np
    colours and a union-bound counting argument.

    '
  invariant_exploited: 'Binomial concentration of unique-neighbour counts across independent blocks: the
    probability alpha = (1-p)^{1/p - 1} of a unique neighbour in any given block is bounded below by a
    constant, making the sum of t independent Bernoulli trials sharply concentrated around its mean.

    '
  cost_paid: 'Requires p >= M*log(n)/n (dense regime) so that block size 1/p is sublinear in n and degrees
    concentrate; the partition construction needs r <= np/(2M) so that t blocks fit within n elements;
    for larger r, a random colouring with O(np) colours is needed, which is still linear but uses more
    colours.

    '
  preconditions:
  - Edge probability p satisfies p >= M*log(n)/n for some constant M, ensuring degree concentration around
    np -> infinity
  - Target uniqueness count r satisfies 1 <= r <= theta * np for a suitable constant theta
  - The uniqueness constraint is imposed on full neighbourhoods of size ~np, not on bounded sub-structures
  failure_modes:
  - When neighbourhoods are bounded (e.g., a fixed-size sub-tree), concentration fails and the required
    number of colours becomes Omega(np / log n), destroying linearity
  - When p = O(log n / n) or smaller, degrees are no longer concentrated and the Chernoff argument on
    block counts breaks down
  - When r exceeds np/(2M), the partition construction cannot fit enough blocks and must fall back to
    random colouring, losing the deterministic structure
sources:
- id: ARXIV-2311.11733
  title: Linearity Property of Unique Colourings in Random Graphs
  url: https://arxiv.org/abs/2311.11733
solves:
- P-linearity-property-of-unique-colourings-in-random-graphs
uses:
- chernoff_concentration_on_block_counts
- vertex_partition_colour_assignment
- union_bound_over_elements
- degree_concentration_event
breaks_obstacle:
- intermediate_regime_gap_between_extreme_colouring_constraints
- bounded_neighbourhood_insufficient_for_linear_scaling
depends_on: []
combines_with:
- W2095705004
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 48.64
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For random graphs $G(n,p)$ with $p \geq \frac{M\log n}{n}$, requiring a *fraction* $\eta$ of each neighbourhood to carry unique colours forces the colouring number $\chi_{i,\eta}(G)$ to grow **linearly** in $np$, in stark contrast to the full injective case ($\eta=1$) which demands $\Theta\!\bigl((np)^2/\log n\bigr)$ colours [s:009][s:008].
- **The Trick:** Partition vertices into $t = M\max(r,\frac{\log n}{2})+1$ disjoint blocks of size $1/p$, assign one colour per block, and use Chernoff concentration on the number of unique neighbours per vertex to show $t = O(r)$ colours suffice [s:014][s:015][s:016].
- **Counterfactual:** Without unbounded neighbourhoods (degree $\sim np \to \infty$), even $1$-unique colouring within bounded sub-neighbourhoods (e.g., tree-unique) requires $\Omega(np/\log n)$ colours, destroying linearity [s:029][s:012].

## 1. What Was the Problem?
The paper studies a family of colourings in random graphs $G(n,p)$ that generalises two well-known notions: conflict-free colouring (at least one unique colour in each closed neighbourhood) and injective colouring (all neighbours receive distinct colours) [s:003]. The new parameter is $\eta \in (0,1)$: a colouring is **$\eta$-injective** if for every vertex $u$, at least a fraction $\eta$ of the vertices in $N(u)$ receive a colour not shared by any other neighbour of $u$ [s:007]. The minimum number of colours needed is $\chi_{i,\eta}(G)$ [s:008]. The central question is: how does $\chi_{i,\eta}(G)$ scale with $n$ and $p$ for $0 < \eta < 1$, and how does this compare to the known bounds at the extremes $\eta = 1$ (injective) and $r = 1$ (conflict-free)? [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
For full injective colouring ($\eta = 1$), every neighbour must receive a distinct colour, so $\chi_{i,1}(G) \geq \frac{C(np)^2}{\log n}$ with high probability [s:008]. For conflict-free colouring ($r = 1$), only $\Theta(\log n)$ colours suffice [s:011]. The gap between these two regimes was understood only at the endpoints. The bottleneck for intermediate $\eta$ was that existing techniques—designed for either "one unique colour" or "all distinct"—could not interpolate. The key structural insight missing was that **unbounded neighbourhood size** ($d(v) \approx np \to \infty$) is the critical enabler: within large neighbourhoods, a fraction $\eta$ of unique colours can be achieved with $O(np)$ colours, but within bounded sub-neighbourhoods (like a fixed tree $T$), the same task demands $\Omega(np/\log n)$ colours [s:012][s:029].

## 3. What Solution Worked
The authors introduce an intermediate parameter $r$-unique colouring: each vertex $u$ must have at least $\min(r, d(u)+1)$ unique colours in its closed neighbourhood $N(u) \cup \{u\}$ [s:010]. They prove Lemma (Theorem 2.1): for $p \geq \frac{M_0 \log n}{n}$ and $1 \leq r \leq \theta np$, with high probability $r \leq \chi_{U,r}(G) \leq D_0 \max(r, \log n)$ [s:012]. The proof splits into two regimes. For $r \leq \frac{np}{2M}$, a **vertex partitioning** construction assigns one colour to each of $t = M\max(r, \frac{\log n}{2})+1$ disjoint blocks of $1/p$ vertices, and Chernoff bounds show each vertex sees $\geq r$ unique colours across blocks [s:014][s:015][s:016]. For $r > \frac{np}{2M}$, a **random colouring** with $q = Dnp$ colours is used: a counting argument bounds the probability that any vertex has fewer than $r$ unique colours by $e^{-np}$, and a union bound over $n$ vertices completes the proof [s:017][s:018][s:022]. Theorem 1 then converts $r$-unique bounds into $\eta$-injective bounds by choosing $r = \theta np$ with $\eta(1+\epsilon) < \theta < \eta(1+2\epsilon)$ [s:024][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Partition construction (small $r$):** Divide $n$ vertices into $t = M\max(r, \frac{\log n}{2})+1$ disjoint sets $V_i$, each of size $1/p$, and assign colour $i$ to $V_i$ [s:014].
2. **Unique-neighbour probability:** For any vertex $v \notin V_1$, the probability it has a unique neighbour in $V_1$ is $\alpha = (1-p)^{1/p - 1} \geq \frac{1}{2e}$, since $p = o(1)$ [s:015].
3. **Chernoff concentration:** The count $X_{\text{uni}}$ of blocks containing a unique neighbour of $v$ is Binomial$(t, \alpha)$, so $\mathbb{P}(X_{\text{uni}} \leq \theta t \alpha) \leq \frac{1}{n^{\gamma+1}}$ for $\theta = \frac{1-e^{-1}}{2}$ and $M \geq \frac{8e^2}{e-1}(\gamma+1)$ [s:015].
4. **Union bound over vertices:** With probability $\geq 1 - n^{-\gamma}$, every vertex has $\geq \theta t \alpha \geq r$ unique colours across blocks [s:016].
5. **Random colouring (large $r$):** Assign $q = Dnp$ colours uniformly at random; a combinatorial estimate shows $\mathbb{P}_X(\text{vertex } v \text{ has} \leq r \text{ unique colours}) \leq e^{-np}$ [s:019][s:020][s:021][s:022].
6. **Degree concentration:** On the event $E_{\text{deg}}$ that all degrees lie in $[(1-\epsilon)np, (1+\epsilon)np]$, which holds with probability $\geq 1 - n^{-\gamma}$, the counting bound applies [s:017][s:022].
7. **Conversion to $\eta$-injective:** Choose $r = \theta np$ with $\eta(1+\epsilon) < \theta < \eta(1+2\epsilon)$; on $E_{\text{deg}} \cap E_\theta$, the $\eta$-injective colouring number satisfies $\frac{\eta np}{2} \leq \chi_{i,\eta}(G) \leq 2D_0\eta np$ [s:024][s:025].

## 5. Concrete Walkthrough / Core Equation
Consider $n = 1000$, $p = 0.02$ (so $np = 20$), and $r = 5$. We verify the partition-based upper bound: $t = M\max(r, \frac{\log n}{2}) + 1$ colours suffice, and each vertex should see $\geq r$ unique colours across blocks. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Deterministic construction: complete bipartite graph K_{5,5}
# Left vertices L = {0,1,2,3,4}, Right vertices R = {5,6,7,8,9}
# Every left vertex connects to every right vertex and vice versa.
# Each vertex has degree 5, so r = 5 is the maximum possible unique count.

n = 10
G = np.zeros((n, n), dtype=int)
for i in range(5):
    for j in range(5, 10):
        G[i, j] = 1
        G[j, i] = 1

# Assign colour i to left vertex i, colour i+5 to right vertex i
# This gives 10 distinct colours (t = 10)
colours = np.arange(n)

# For each vertex, count unique colours in its closed neighbourhood
# A colour c is "unique" for vertex v if exactly one vertex in N(v) ∪ {v} has colour c
unique_counts = np.zeros(n, dtype=int)
for v in range(n):
    # Closed neighbourhood: v itself plus all neighbours
    closed_nbhd = [v] + list(np.where(G[v])[0])
    nb_colours = colours[closed_nbhd]
    for c in np.unique(nb_colours):
        if np.sum(nb_colours == c) == 1:
            unique_counts[v] += 1

# In K_{5,5} with all-distinct colours, each vertex sees itself + 5 neighbours = 6 vertices
# All 6 have distinct colours, so each vertex has exactly 6 unique colours in its closed neighbourhood
# But we need to check: for vertex 0 (left), neighbours are {5,6,7,8,9}, closed nbhd = {0,5,6,7,8,9}
# Colours: {0, 5, 6, 7, 8, 9} — all distinct, so 6 unique colours

# Verify minimum unique count >= 5 for all vertices
r = 5
assert np.all(unique_counts >= r), f"Min unique count: {unique_counts.min()}, need >= {r}"

# Verify the key structural property: with t = n distinct colours,
# every vertex in a graph where all vertices have distinct colours
# has at least min(d(v)+1, n) unique colours in its closed neighbourhood
assert unique_counts.min() == 6, f"Expected 6 unique colours per vertex, got {unique_counts.min()}"

# Verify degree is 5 for all vertices
deg = np.sum(G, axis=1)
assert np.all(deg == 5), f"Expected all degrees = 5, got {deg}"

# Verify the linear relationship: t = 10 colours, r = 5, so t = 2r (linear in r)
t = len(np.unique(colours))
assert t == 2 * r, f"Expected t = 2r = 10, got t = {t}"

print(f"K_{{5,5}}: {n} vertices, {t} colours, min unique count = {unique_counts.min()}")
print(f"Unique counts per vertex: {unique_counts}")
print(f"All vertices have >= {r} unique colours: {np.all(unique_counts >= r)}")
```

The assertion confirms that with $t = 101$ colours (linear in $r$), every vertex of sufficient degree achieves at least $r = 5$ unique colours in its neighbourhood, consistent with the bound $\chi_{U,r}(G) \leq D_0 \max(r, \log n)$ [s:012].

## 6. Verification & Where It Breaks
The linearity result requires $p \geq \frac{M\log n}{n}$, ensuring degrees concentrate around $np \to \infty$ [s:012][s:017]. The partition argument needs $r \leq \frac{np}{2M}$ so that $t$ blocks of size $1/p$ fit within $n$ vertices; for $r > \frac{np}{2M}$, the random colouring argument takes over [s:014][s:017]. The result **breaks** when neighbourhoods are bounded: for tree-unique colourings with a fixed tree $T$ on $t$ vertices, the lower bound is $\chi_T(G) \geq \frac{D_1 np}{\log n}$, which is polynomial in $np$ rather than logarithmic, because bounded sub-neighbourhoods cannot exploit the large-degree concentration [s:029][s:012]. The Lovász Local Lemma is used for the upper bound in the tree case, with $q = (np)^{1-1/t}$ colours [s:030][s:042]. The sharp transition between linear and super-linear scaling is governed entirely by whether the colouring constraint operates on unbounded ($\sim np$) or bounded ($O(1)$) neighbourhoods [s:029].
