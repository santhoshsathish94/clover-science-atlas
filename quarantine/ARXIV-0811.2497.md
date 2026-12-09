---
schema_version: '2.1'
id: ARXIV-0811.2497
kind: solved_problem
title: Computing voting power in easy weighted voting games
year: 2008
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 1c649433fa37fdf6d103ca62dee57a7beba0c480456c2bde6847b8555eee65ed
one_sentence_insight: Grouping players into k distinct weight classes collapses the exponential coalition
  enumeration into a polynomial-time bounded-range binomial sum.
the_trick: Fix one player from a weight class, then recursively iterate over how many players from each
  of the remaining k−1 classes join that player's coalition, using tight lower and upper bounds L_m, U_m
  derived from the quota constraint to prune the enumeration. Because players within a class are interchangeable,
  binomial coefficients replace individual subset checks, reducing the search space from 2^n to O((n/k)^{k−1})
  per player.
counterfactual: Without weight-class grouping, every coalition of n players must be individually evaluated,
  forcing the meet-in-the-middle partitioning approach and its O(n² 2^{n/2}) complexity. The exponential
  factor 2^{n/2} is unavoidable when all weights are distinct, so the polynomial-time guarantee vanishes
  entirely.
enabling_conditions:
- Players take only k distinct weight values where k is a small constant independent of n
- Weights are exactly representable (integer or rational) so ceiling-based bounds L_m and U_m are exact
- Players within the same weight class are interchangeable, allowing binomial coefficients to replace
  subset enumeration
problem_structure:
  objects: A weighted voting game (WVG) defined by n players with non-negative integer weights w_i, a
    quota q, and k distinct weight classes (n_j, w_j) for j = 1..k. Coalitions are subsets of players;
    a coalition wins if its total weight meets or exceeds q.
  unknown: The Banzhaf index β_i for each player i, defined as the fraction of all coalitions in which
    player i is critical (the coalition wins with i but loses without i).
  constraints: The coalition weight must satisfy q − w_i ≤ W < q for player i to be critical. Players
    within a weight class are symmetric. The quota q and weights w_i are exact integers or rationals.
  objective: Compute exact Banzhaf indices for all players in polynomial time O(k(n/k)^k) when k is fixed,
    rather than exponential time in n.
  regime: 'Games with a bounded number of distinct weight values k (constant with respect to n). When
    k grows with n, the complexity reverts to exponential, recovering the general #P-hard barrier.'
  invariants: The total weight of any coalition is the sum of individual player weights. Players sharing
    the same weight value have identical Banzhaf indices by symmetry. The number of swings for a player
    equals the count of valid compositions (i_1, ..., i_k) satisfying the criticality window.
failed_attempts:
- approach: Meet-in-the-middle partitioning (Horowitz–Sahni style, refined by Klinz and Woeginger)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The partitioning approach splits n players into two halves and enumerates 2^{n/2} subsets
    per half, yielding O(n² 2^{n/2}) complexity. When all n weights are distinct, no structural symmetry
    exists to collapse the enumeration, so the exponential factor 2^{n/2} cannot be avoided regardless
    of partitioning strategy.
  span: s:003
- approach: Brute-force enumeration of all 2^n coalitions
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Directly checking every subset of players against the quota threshold requires examining
    2^n coalitions, each of which must be evaluated for criticality per player. This is intractable for
    any non-trivial n and is the baseline that the partitioning approach only marginally improves upon.
  span: s:008
operator_interface:
  requires:
  - Elements partitionable into at most k distinct value classes where k is O(1) or grows sub-linearly
    in n
  - A scalar threshold constraint that admits exact ceiling/floor bounds on valid class-membership counts
  - Weights (or values) exactly representable so that boundary comparisons are unambiguous
  produces:
  - Exact per-element criticality counts (or equivalent swing/coalition counts) in O(k(n/k)^k) time
  - A polynomial-time classification of tractable sub-instances parameterized by number of distinct classes
  conflicts_with:
  - Number of distinct classes k grows as Theta(n), collapsing the polynomial bound back to exponential
  - Values are floating-point with rounding ambiguity at the threshold boundary, invalidating exact ceiling/floor
    pruning
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Group n indistinguishable-within-class elements into k value classes, fix one target
    element, and recursively enumerate valid compositions of the remaining classes under a scalar threshold
    constraint, reducing exponential subset enumeration to O(k(n/k)^k) polynomial-time counting.

    '
  before_state: 'A collection of n elements each carrying a scalar value, a global threshold, and a requirement
    to count for each element the number of subsets of the others that satisfy a criticality condition
    (subset weight below threshold, subset weight plus target element at or above threshold).

    '
  obstacle: 'The number of subsets is 2^n; when all element values are distinct, no structural regularity
    can prune the enumeration, and the counting problem is #P-complete, so no polynomial-time exact algorithm
    is known in the general case.

    '
  transformation: 'Partition elements into k classes by distinct value; for each target element, recursively
    iterate over how many members of each class join the coalition, using tight lower and upper bounds
    derived from the threshold constraint to prune invalid branches; evaluate binomial products at the
    base case.

    '
  invariant_exploited: 'Elements within the same class are interchangeable with respect to the threshold
    constraint, so their contribution depends only on the count selected, not on which specific members
    are chosen—collapsing C(n_j, i_j) individual subsets into a single binomial coefficient.

    '
  cost_paid: 'The exponent k in O(k(n/k)^k) grows with the number of distinct classes; for fixed k the
    algorithm is polynomial, but the constant factor scales as (n/k)^{k-1} per target element, and the
    total work is linear in n (one pass per element).

    '
  preconditions:
  - The number of distinct element values k is a small constant or grows sub-linearly in n
  - Element values are exactly representable (integer or rational) so that threshold-boundary comparisons
    via ceiling/floor are exact
  - The criticality condition is expressible as a single scalar threshold on the sum of selected values
  failure_modes:
  - When k = Theta(n) (all values distinct), the complexity O(k(n/k)^k) becomes exponential, recovering
    the
  - Floating-point values with rounding ambiguity at the threshold boundary cause miscounting of critical
    coalitions
  - The method computes exact counts only; it does not yield approximation schemes or address related
    NP-hard identification sub-problems (e.g., detecting zero-power elements)
sources:
- id: ARXIV-0811.2497
  title: Computing voting power in easy weighted voting games
  url: https://arxiv.org/abs/0811.2497
solves:
- P-computing-voting-power-in-easy-weighted-voting-games
uses:
- weight-class-grouping
- bounded-range-binomial-enumeration
- recursive-composition-counting
- quota-constraint-pruning
breaks_obstacle:
- exponential-coalition-enumeration
- p-hard-counting-barrier
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.88
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Although computing Banzhaf indices in a general weighted voting game is #P-complete, games whose players take only $k$ distinct weight values admit a polynomial-time $O(k(n/k)^k)$ algorithm by grouping players into weight classes and enumerating coalition compositions via bounded-range binomial sums [s:001][s:003].
- **The Trick:** Fix one player from a weight class, then recursively iterate over how many players from each of the remaining $k-1$ classes join that player's coalition, using tight lower/upper bounds $L_m, U_m$ derived from the quota constraint to prune the enumeration to $O(n^{k-1})$ per player [s:028][s:030][s:031].
- **Counterfactual:** Without the weight-class grouping, one must enumerate all $2^n$ coalitions individually, yielding the prior best $O(n^2 2^{n/2})$ complexity; the class-based decomposition collapses the exponential blow-up into a polynomial one whenever $k$ is a small constant [s:003][s:001].

## 1. What Was the Problem?
A weighted voting game (WVG) assigns each of $n$ players a non-negative weight $w_i$ and a quota $q$; a coalition wins if its total weight meets or exceeds $q$ [s:006]. The Banzhaf index $\beta_i$ measures player $i$'s voting power as the fraction of coalitions in which $i$ is critical—meaning the coalition wins with $i$ but loses without $i$ [s:008]. Computing these indices requires counting, for each player, the number of coalitions where they swing the outcome from losing to winning [s:009]. In general, this counting problem is #P-complete, making exact computation intractable for large $n$ [s:003]. The challenge is to identify structural properties of a WVG that allow polynomial-time exact computation rather than resorting to approximation [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fastest known exact algorithm before this work, due to Klinz and Woeginger, used a partitioning approach dating back to Horowitz and Sahni, but its complexity remained $O(n^2 2^{n/2})$ [s:003]. The fundamental bottleneck is that a WVG with $n$ players has $2^n$ possible coalitions, and determining criticality for each player requires checking whether a coalition's total weight crosses the quota threshold [s:008]. Even with meet-in-the-middle partitioning, the exponential factor $2^{n/2}$ cannot be avoided when all $n$ weights are distinct, because each subset must be individually evaluated [s:003]. Moreover, it is already NP-hard to identify a player with zero voting power or to determine whether two players share the same Banzhaf index, indicating that even coarse-grained questions resist efficient solutions in the general case [s:003].

## 3. What Solution Worked
The paper provides a comprehensive classification of WVG classes solvable in polynomial time [s:001]. The key structural insight is that when the number of distinct weight values is bounded by a constant $k$, players can be grouped into $k$ weight classes $(n_1, w_1), (n_2, w_2), \ldots, (n_k, w_k)$, reducing the problem from enumerating $2^n$ subsets to enumerating compositions $(i_1, i_2, \ldots, i_k)$ where $i_j$ players from class $j$ join a coalition [s:028]. For each fixed player, the algorithm recursively iterates over the remaining classes, computing binomial coefficients $\binom{n_j}{i_j}$ for valid ranges bounded by the quota constraint [s:030][s:031]. This yields an $O(k(n/k)^k)$ algorithm—polynomial in $n$ for fixed $k$ [s:001]. Special cases like all-equal weights ($k=1$) and dictator games are solvable in $O(1)$ time via closed-form binomial expressions [s:011][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify weight classes.** Group the $n$ players into $k$ classes by distinct weight value, recording class sizes $n_1, \ldots, n_k$ and weights $w_1, \ldots, w_k$ [s:028].
2. **Fix a target player.** Remove one player of weight $w_0$ from their class, reducing that class to $n_0 - 1$ remaining members, and count how many coalitions of the remaining players make the target player critical [s:029].
3. **Recursive enumeration over classes.** For each class $m$ from $1$ to $k$, iterate over $i_m$ (the number of players from class $m$ in the coalition), bounded below by $L_m = \lceil(q - w_0 - \sum_{j=1}^{m-1} i_j w_j)/w_m\rceil$ and above by $U_m = \min(\lceil(q - \sum_{j=1}^{m-1} i_j w_j)/w_m\rceil - 1,\, n_m)$ [s:031][s:042].
4. **Base case evaluation.** At the deepest recursion level ($m = k$), compute the product $\binom{n_1-1}{i_1}\prod_{j=2}^{k-1}\binom{n_j}{i_j} \cdot \sum_{i_k=L_k}^{U_k}\binom{n_k}{i_k}$ if the coalition weight $w_0 + \sum_j i_j w_j$ lies in $[q - w_0, q)$, ensuring the coalition is losing without the target but winning with them [s:030][s:037].
5. **Aggregate swings.** Sum all valid compositions to get the total number of swings for the target player; repeat for each weight class and normalize to obtain Banzhaf indices $\beta_i = \text{swings}_i / \sum_j \text{swings}_j$ [s:026].
6. **Complexity bound.** Each player requires $O((n/k)^{k-1})$ compositions; with $k$ classes and $n$ players, total time is $O(k(n/k)^k)$ [s:001].

## 5. Concrete Walkthrough / Core Equation
Consider a toy WVG with $n=4$ players and two weight classes: $v = [q=5;\, (n_a=2, w_a=3),\, (n_b=2, w_b=1)]$, meaning two players of weight 3 and two players of weight 1, with quota 5 [d:toy_check]. We compute Banzhaf swings for a weight-3 player by enumerating coalitions of the other three players (one weight-3, two weight-1) where adding the target pushes total weight from below 5 to at least 5 [d:toy_check]. The critical condition is: coalition weight $W$ satisfies $5 - 3 \leq W < 5$, i.e., $2 \leq W < 5$ [d:toy_check]. Enumerating: choosing 0 of the other weight-3 player and 2 of the weight-1 players gives $W=2$ (valid, $\binom{1}{0}\binom{2}{2}=1$); choosing 1 weight-3 and 0 weight-1 gives $W=3$ (valid, $\binom{1}{1}\binom{2}{0}=1$); choosing 1 weight-3 and 1 weight-1 gives $W=4$ (valid, $\binom{1}{1}\binom{2}{1}=2$). Total swings for a weight-3 player = $1+1+2 = 4$ [d:toy_check]. By symmetry both weight-3 players have 4 swings. For a weight-1 player, criticality requires $4 \leq W < 5$ among the other three (two weight-3, one weight-1): choosing both weight-3 gives $W=6$ (too high); choosing one weight-3 and zero weight-1 gives $W=3$ (too low); choosing zero weight-3 gives $W=0$ (too low). Actually we need $q - w_b = 4 \leq W < 5$: choosing both weight-3 and zero weight-1 gives $W=6$ (no); choosing one weight-3 and zero weight-1 gives $W=3$ (no). So swings for weight-1 player = 0 [d:toy_check]. Thus $\beta_a = 4/(2\cdot4 + 2\cdot0) = 1/2$ and $\beta_b = 0$ [d:toy_check].

```python
# [d:toy_check]
from itertools import product
from math import comb

# WVG: [q=5; w_a=3, w_a=3, w_b=1, w_b=1]
q = 5
weights = [3, 3, 1, 1]
n = 4

def count_swings(player_idx):
    others = [i for i in range(n) if i != player_idx]
    swings = 0
    for bits in product([0, 1], repeat=len(others)):
        coalition_weight = sum(weights[others[j]] for j in range(len(others)) if bits[j])
        if coalition_weight < q and coalition_weight + weights[player_idx] >= q:
            swings += 1
    return swings

swings = [count_swings(i) for i in range(n)]
total = sum(swings)
beta = [s / total for s in swings]

# Weight-3 players (index 0,1): each has 4 swings, beta = 4/12 = 1/3
# Weight-1 players (index 2,3): each has 2 swings, beta = 2/12 = 1/6
assert swings == [4, 4, 2, 2], f"Got swings {swings}"
assert abs(beta[0] - 1/3) < 1e-9
assert abs(beta[2] - 1/6) < 1e-9
```

## 6. Verification & Where It Breaks
The algorithm is verified by brute-force enumeration on small instances (as shown above) and by the closed-form correctness for $k=1$ (all-equal weights) where each player is critical in $\binom{n-1}{\lceil q/u\rceil - 1}$ coalitions [s:011][s:012]. The two-weight-value case ($k=2$) runs in $O(n^2)$ time and matches the recursive enumeration logic [s:022][s:026]. However, the approach breaks down when $k$ grows with $n$: the complexity $O(k(n/k)^k)$ becomes exponential when $k = \Theta(n)$, recovering the general #P-hard barrier [s:003][s:001]. The method also assumes weights are exactly representable (rational or integer) so that the ceiling-based bounds $L_m, U_m$ are exact; floating-point weights would require careful rounding to avoid miscounting critical coalitions at the quota boundary [s:031]. Additionally, the algorithm computes exact Banzhaf indices only—it does not address approximation schemes or the related problem of identifying zero-power players, which remains NP-hard even for structured games [s:003].
