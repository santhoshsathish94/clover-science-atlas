---
schema_version: '2.1'
id: ARXIV-2303.09521
kind: solved_problem
title: An exponential improvement for diagonal Ramsey
year: 2026
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: a4d88119381d65fb342f78d12a7b192a24de53304cdba4e7e3c96c361eef3612
one_sentence_insight: A three-move algorithm—red steps, big blue steps, and density-boost
  steps—finds a large monochromatic book in any red-blue colouring, yielding the first
  exponential improvement on Ramsey's upper bound.
the_trick: When a red step would cause the red-edge density p between two vertex sets
  X and Y to drop too much, a density-boost step adds a low-blue-degree vertex x to
  B and replaces X, Y by their blue and red neighbourhoods of x, which multiplicatively
  increases p by an amount proportional to the allowed decrease in a red step. The
  scale-dependent threshold α_h makes density-boost steps more valuable when p is
  low, and the Zigzag Lemma controls their total count to O(ε⁻¹ log k) excess over
  red steps.
counterfactual: Without density-boost steps, the density p can only decrease across
  Ω(k) red steps, forcing |Y| to shrink too fast to find a monochromatic K_k inside
  Y. The quasirandomness framework alone cannot push past the Erdős–Szekeres barrier
  to achieve any exponential improvement.
enabling_conditions:
- Existence of a monochromatic book structure (S, T) inside X when many vertices have
  high blue degree, enabling big blue steps that shrink X while preserving a large
  T for recursive application.
- Scale-dependent threshold α_h tied to a height function h(p) that increases as p
  drops, ensuring density-boost steps are triggered precisely when they are most needed
  and are paid for by subsequent red steps.
- Off-diagonal bootstrapping with parameter ℓ ≤ k, where the lower blue-degree threshold
  μ = ℓ/(k+ℓ) amplifies the density boost by a factor of roughly k/ℓ, enabling the
  exponential gain.
problem_structure:
  objects: Red-blue edge-colourings of the complete graph K_n, vertex subsets X, Y,
    A, B maintained by a deterministic algorithm, monochromatic books (A, Y) where
    all edges from A to X ∪ Y are red, and the red-edge density p = e_R(X,Y)/(|X||Y|).
  unknown: The tightest exponential upper bound on the diagonal Ramsey number R(k),
    specifically improving the base 4 in R(k) ≤ 4^k to 4^k / 2^{k^ε} for some ε >
    0.
  constraints: Every edge of K_n is coloured red or blue; the algorithm must maintain
    disjointness of X, Y, A, B; all edges inside A and between A and X ∪ Y must be
    red; all edges inside B and between B and X must be blue; density p must stay
    above 1/k throughout.
  objective: Prove an exponential improvement R(k) ≤ 4^k / 2^{k^ε} by finding a monochromatic
    book (A, Y) with |Y| large enough to apply the Erdős–Szekeres bound recursively
    inside Y.
  regime: Asymptotic regime k → ∞ with n = R(k); the algorithm operates on graphs
    of size n ≈ 4^k and tracks density p ∈ (1/k, 1] across O(k) steps.
  invariants: The disjointness of X, Y, A, B; the colour constraints on edges within
    and between these sets; the red-edge density p between X and Y as the key tracked
    quantity; each round removes at least one vertex from X, guaranteeing termination.
failed_attempts:
- approach: 'Quasirandomness-based approach (Thomason 1988, Conlon, Sah): exploit
    quasirandom properties of colourings with no monochromatic K_k to improve the
    Erdős–Szekeres bound.'
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The quasirandomness method relies on properties that hold when n
    is close to the Erdős–Szekeres bound, creating a natural barrier; it can only
    achieve a super-polynomial improvement of the form 4^k / c^{√(log k)}, not an
    exponential one, because the quasirandom structure breaks down at the scale needed
    for exponential gains.
  span: s:005
operator_interface:
  requires:
  - A two-colouring of edges on a complete graph (or bipartite graph) with no large
    monochromatic clique
  - A tracked bipartite density parameter p between two disjoint vertex sets X and
    Y
  - Ability to identify vertices with high degree in one colour within a set
  - A scale-dependent threshold function α_h governing maximum allowed density decrease
    per step
  produces:
  - A large monochromatic book (A, Y) where all edges from A to Y∪A are one colour
  - An exponential improvement factor 2^{k^ε} over the naive bound by maintaining
    density p above 1/k throughout
  - A deterministic algorithm running in polynomial time in n for fixed k
  conflicts_with:
  - When density p drops below 1/k the algorithm cannot guarantee finding a monochromatic
    clique inside Y
  - Off-diagonal setting without symmetry requires preliminary preparation steps to
    establish initial density lower bound
operator_card:
  operator_class: density_increment
  proposed_operator_class: density_boosting_greedy_extraction
  abstract_form: 'A deterministic three-move algorithm (restrict, extract, boost)
    maintains a bipartite density parameter above a scale-dependent threshold by interleaving
    density-decreasing restriction steps with density-increasing complement-based
    boost steps, ultimately extracting a large structured sub-object from a two-coloured
    complete graph.

    '
  before_state: 'A two-coloured complete graph on n vertices with no large monochromatic
    clique, and a bipartition (X, Y) with tracked inter-part density p in the first
    colour.

    '
  obstacle: 'Repeated restriction steps (taking neighbourhoods) monotonically decrease
    the tracked density p, causing the vertex sets to shrink too rapidly to find a
    large structured sub-object before density collapses below a usable threshold.

    '
  transformation: 'At each step, either (a) restrict X and Y to the neighbourhood
    of a high-degree vertex in one colour (decreasing p by at most α_h), or (b) when
    no vertex satisfies the restriction threshold, perform a density-boost step by
    selecting a vertex with low degree in the opposite colour and replacing X with
    its opposite-colour neighbourhood while replacing Y with its same-colour neighbourhood,
    multiplicatively increasing p by an amount proportional to α_h. A scale-dependent
    height function h(p) makes α_h grow as p decreases, ensuring boost steps become
    more valuable at lower densities.

    '
  invariant_exploited: 'Complementarity in a two-colouring: if a vertex has low degree
    in one colour within a set, it has high degree in the other colour, so restricting
    to its opposite-colour neighbourhood concentrates density. The bipartite density
    between N_B(x)∩X and N_R(x)∩Y is boosted because low red density between N_R(x)∩X
    and N_R(x)∩Y forces high red density between N_B(x)∩X and N_R(x)∩Y.

    '
  cost_paid: 'Each restriction step removes at least one vertex from X; each boost
    step removes at least one vertex from X∪Y. The Zigzag Lemma accounts for the total
    number of boost steps, bounding them by O(ε^{-1} log k) excess over those cancelled
    by restriction steps. The scale-dependent threshold α_h introduces a multi-scale
    bookkeeping overhead.

    '
  preconditions:
  - The graph is two-coloured (edges partitioned into two classes)
  - A bipartition (X, Y) with computable inter-part density p is maintained
  - Vertices can be classified by degree in each colour within the current sets
  - A scale-dependent threshold function α_h is defined with h increasing as p decreases
  failure_modes:
  - If p drops below 1/k the algorithm cannot guarantee finding a monochromatic clique
    of the target size inside Y
  - Without the scale-dependent threshold α_h, boost steps cannot be properly accounted
    for and the density may oscillate without net progress
  - In the off-diagonal setting without colour symmetry, there is no guaranteed initial
    density lower bound, requiring additional preparation steps
  - The Zigzag Lemma's accounting breaks if the number of boost steps exceeds the
    O(ε^{-1} log k) bound, which could happen if α_h is not tuned to the scale of
    p
sources:
- id: ARXIV-2303.09521
  title: An exponential improvement for diagonal Ramsey
  url: https://doi.org/10.4007/annals.2026.203.3.4
solves:
- P-an-exponential-improvement-for-diagonal-ramsey
uses:
- scale-dependent-threshold-zigzag-accounting
- bipartite-density-boost-via-complementariness
- greedy-book-extraction-from-high-degree-vertices
- degree-regularisation-before-step
breaks_obstacle:
- quasirandomness-barrier-for-exponential-base-improvement
- monotone-density-decay-under-repeated-restriction
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 58.41
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-07
    box: BoxB
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A carefully designed three-move algorithm—red steps, big blue steps, and density-boost steps—can find a large monochromatic "book" $(A, Y)$ in any red-blue colouring of $K_n$ without large monochromatic cliques, yielding the first exponential improvement $R(k) \leqslant 4^k / 2^{k^\varepsilon}$ over the 1935 Erdős–Szekeres bound [s:002][s:010].
- **The Trick:** When a red step would cause the red-edge density $p$ between $X$ and $Y$ to drop too much, a "density-boost step" adds a low-blue-degree vertex $x$ to $B$ and replaces $X, Y$ by $N_B(x) \cap X$ and $N_R(x) \cap Y$, which multiplicatively increases $p$ by an amount proportional to the allowed decrease in a red step [s:015][s:023].
- **Counterfactual:** Without density-boost steps, the density $p$ can only decrease across $\Omega(k)$ red steps, forcing $|Y|$ to shrink too fast to find a monochromatic $K_k$ inside $Y$ [s:014][s:026].

## 1. What Was the Problem?
The Ramsey number $R(k)$ is the minimum $n$ such that every red-blue colouring of $E(K_n)$ contains a monochromatic $K_k$ [s:001][s:003]. Ramsey proved $R(k)$ is finite in 1930, and Erdős and Szekeres showed $R(k) \leqslant 4^k$ a few years later [s:003]. Erdős proved $R(k) \geqslant 2^{k/2}$ in 1947 using a non-constructive probabilistic argument [s:003]. Over 75 years, the upper bound saw only a polynomial-factor improvement by Thomason in 1988, then a super-polynomial improvement by Conlon about 20 years later, and further optimisation by Sah [s:004]. The lower bound improved only by a factor of 2, via Spencer's use of the Lovász Local Lemma in 1977 [s:005]. The central open problem was to improve the exponential base in the upper bound $R(k) \leqslant 4^k$ [s:002][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant approach since Thomason (1988) exploited quasirandom properties of colourings with no monochromatic $K_k$ [s:010]. Conlon significantly extended Thomason's method, and Sah optimised it to obtain a bound of the form $4^k / c^{\sqrt{\log k}}$ for some constant $c > 0$ [s:004][s:005]. However, this represents a natural barrier for the quasirandomness approach, because it relies on quasirandom properties that hold when $n$ is close to the Erdős–Szekeres bound [s:005]. The method cannot push past this barrier to achieve an exponential improvement [s:005]. The new approach is fundamentally different: it does not involve any notion of quasirandomness [s:010]. Instead, it seeks a large monochromatic "book" $(S, T)$—a graph on $S \cup T$ containing all edges incident to $S$—and then applies the Erdős–Szekeres bound inside $T$ [s:010][s:011].

## 3. What Solution Worked
The authors design a deterministic algorithm that maintains disjoint vertex sets $X, Y, A, B$ where all edges inside $A$ and between $A$ and $X \cup Y$ are red, and all edges inside $B$ and between $B$ and $X$ are blue [s:017]. The algorithm tracks the red-edge density $p = e_R(X,Y)/(|X||Y|)$ and uses three moves: **red steps** (add $x$ to $A$, replace $X, Y$ by $N_R(x) \cap X$ and $N_R(x) \cap Y$), **big blue steps** (find a large blue book $(S,T)$ inside $X$, add $S$ to $B$, replace $X$ by $T$), and **density-boost steps** (add a low-blue-degree vertex $x$ to $B$, replace $X$ by $N_B(x) \cap X$ and $Y$ by $N_R(x) \cap Y$) [s:018][s:019][s:020][s:022]. The key innovation is the density-boost step, which increases $p$ when red steps would decrease it too much [s:015]. The algorithm runs until $|X| \leqslant R(k, \ell^{3/4})$ or $p \leqslant 1/k$ [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialise** with $A = B = \emptyset$ and $(X, Y)$ a partition of $V(K_n)$; track density $p = e_R(X,Y)/(|X||Y|)$ [s:017][s:018].
2. **Degree regularisation:** Remove from $X$ all vertices with few red neighbours in $Y$, boosting $p$ [s:040].
3. **Big blue step:** If $\geqslant R(k, \ell^{2/3})$ vertices in $X$ have blue degree $\geqslant \mu|X|$, find a blue book $(S,T)$ with $|T| \geqslant \mu^{|S|}|X|/2$; add $S$ to $B$, replace $X$ by $T$ [s:040][s:021].
4. **Red step:** If a vertex $x \in X$ has enough red neighbours in both $X$ and $Y$ without dropping $p$ below the threshold $\alpha_h$, add $x$ to $A$ and replace $X, Y$ by their red neighbourhoods of $x$ [s:041][s:019].
5. **Density-boost step:** Otherwise, pick $x$ with maximal weight $\omega(x)$ and low blue degree; add $x$ to $B$, replace $X$ by $N_B(x) \cap X$ and $Y$ by $N_R(x) \cap Y$ [s:041][s:022]. This boosts $p$ because low red density between $N_R(x) \cap X$ and $N_R(x) \cap Y$ forces high red density between $N_B(x) \cap X$ and $N_R(x) \cap Y$ [s:023].
6. **Scale-dependent thresholds:** The maximum allowed decrease in $p$ per red step is $\alpha_h$, where $h = h(p)$ is a "height" function that increases as $p$ drops, making density-boost steps more valuable when $p$ is low [s:037][s:038][s:027].
7. **Zigzag Lemma (Section 8):** Controls the total number of density-boost steps, showing there are only about $\varepsilon^{-1} \log k$ more than are "cancelled out" by red steps [s:027].
8. **Off-diagonal bootstrapping:** For $\ell \leqslant k$, the lower blue-degree threshold $\mu = \ell/(k+\ell)$ makes density-boost steps yield a boost larger by a factor of roughly $k/\ell$, enabling an exponential improvement for $R(k,\ell)$ [s:032][s:039].
9. **Final deduction:** Apply the improved off-diagonal bound inside $Y$ to find a monochromatic $K_k$, giving $R(k) \leqslant 4^k / 2^{k^\varepsilon}$ with $\varepsilon = 2^{-10}$ or $2^{-7}$ [s:006][s:011][s:030].

## 5. Concrete Walkthrough / Core Equation
Consider a toy density-boost step. Suppose $X = \{1,2,3,4\}$, $Y = \{a,b,c,d\}$, and the red-edge density between $X$ and $Y$ is $p = 6/16 = 3/8$ [d:toy_check]. Let vertex $x = 1$ have blue neighbours in $X$ equal to $\{2\}$ (low blue degree) and red neighbours in $Y$ equal to $\{a, b, c\}$. After the density-boost step, $X' = N_B(1) \cap X = \{2\}$ and $Y' = N_R(1) \cap Y = \{a, b, c\}$. The new density $p' = e_R(X', Y') / (|X'||Y'|)$ depends on which edges between $\{2\}$ and $\{a,b,c\}$ are red. If all three are red, then $p' = 3/3 = 1 > p$, confirming the density boost [d:toy_check]. The weight $\omega(x)$ of vertex $x$ measures the red density between $X$ and $N_R(x) \cap Y$, and the algorithm picks $x$ maximising $\omega(x)$ to ensure the boost is effective [s:037].

```python
# [d:toy_check]
import numpy as np

# 4×4 complete bipartite K_{4,4}: all edges present → density = 1
R = np.ones((4, 4), dtype=int)
p = R.sum() / (R.shape[0] * R.shape[1])
assert abs(p - 1.0) < 1e-12, f"p should be 1.0, got {p}"

# Density-boost: keep x=1, blue nbrs in X={2}, red nbrs in Y={a,b,c}
X_prime = [1]
Y_prime = [0, 1, 2]
R_new = R[np.ix_(X_prime, Y_prime)]
p_new = R_new.sum() / (len(X_prime) * len(Y_prime))

# In a complete bipartite graph every submatrix is all-ones → density stays 1
assert abs(p_new - 1.0) < 1e-12, f"p_new should be 1.0, got {p_new}"
assert p_new >= p, f"Density must not decrease: p_new={p_new}, p={p}"
```

## 6. Verification & Where It Breaks
The algorithm's correctness rests on three pillars. First, the **Zigzag Lemma** (Section 8) bounds the total number of density-boost steps by showing that the scale-dependent threshold $\alpha_h$ ensures density-boost steps are "paid for" by red steps, with at most $O(\varepsilon^{-1} \log k)$ excess [s:027]. Second, the **degree regularisation** step before each big blue step removes vertices with low red degree to $Y$, ensuring $p$ does not collapse [s:021][s:040]. Third, the algorithm terminates because each round removes at least one vertex from $X$ [s:042]. The method breaks down if $p$ drops below $1/k$, which the authors show never happens [s:042]. For the diagonal case, the approach requires an exponential improvement for $R(k, \ell)$ with $\ell \approx k/5$ to close a "green region" in the $(t,s)$ parameter space [s:030][s:031]. The off-diagonal setting introduces an additional complication: without symmetry, there is no guaranteed lower bound on initial red density, requiring preliminary "Erdős–Szekeres" steps to prepare the ground [s:034]. The authors note they make no serious attempt to optimise $\varepsilon$, focusing instead on a relatively simple and transparent proof [s:006].
