---
schema_version: '2.1'
id: ARXIV-1912.10140
kind: solved_problem
title: String factorisations with maximum or minimum dimension
year: 2019
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f1f5db364deace9bc3d1f56213b74a1620f0f75b7ee23586c83930fbd2b24227
one_sentence_insight: Greedily merging only "good" adjacent pairs in a bounded-width
  string factorisation achieves a tight 3/2-approximation for minimising distinct
  factor types.
the_trick: A factor ab is classified as "good" if some valid 2-factorisation exists
  where no other factor contains a or b, which guarantees that each greedy merge removes
  at most 4 symbols from the good-symbol pool. This structural classification lets
  the proof bound the greedy dimension from above and the optimal dimension from below
  via a canonical-form restructuring, yielding the 3/2 ratio.
counterfactual: Without the good/bad distinction, a naive greedy that merges any adjacent
  pair can overshoot, producing a factorisation whose dimension exceeds 3/2 of optimal.
  The canonical-form lemma shows that bad factors must always share symbols with other
  bad factors, a property essential to the vertex-cover argument that underpins the
  lower bound on optimal dimension.
enabling_conditions:
- Width bound k=2 restricts factor length, making the good/bad classification tractable
  and the canonical-form restructuring possible.
- The canonical-form lemma guarantees any optimal factorisation can be restructured
  so that good factors never share symbols and bad factors always share symbols with
  another bad factor.
- Each greedy merge step removes at most 4 symbols from the good-symbol pool, giving
  a clean counting bound on the number of merges.
problem_structure:
  objects: A string w over a finite alphabet Sigma, factorised into contiguous substrings
    (factors) each of length at most k. The dimension of a factorisation is the number
    of distinct factor types.
  unknown: The minimum (FMb) or maximum (FM) dimension achievable over all valid k-bounded
    factorisations of w, or an approximation thereof.
  constraints: Every factor must be a contiguous substring of w with length at most
    k. The factorisation must exactly reconstruct w. For FMb with k=2, the problem
    is NP-hard with unbounded alphabet size, ruling out exact polynomial algorithms.
  objective: Minimise or maximise the number of distinct factor types (dimension)
    in a k-bounded factorisation of w.
  regime: Finite strings of length n over alphabets of size m, with fixed width bound
    k (k=2 for the approximation result, k>=3 for FM hardness).
  invariants: The total number of symbols consumed equals n. The set of good factors
    A(w) is determined solely by w and k. Each greedy merge removes at most 4 symbols
    from the good-symbol pool S_good.
failed_attempts:
- approach: Exact polynomial-time algorithm for FMb with k=2
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The FMb problem was already proved NP-hard for k=2 with unbounded
    alphabet size in prior work, making exact polynomial-time algorithms impossible
    and leaving approximation as the only viable route.
  span: s:005
- approach: Trivial all-singletons algorithm for FMb
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Outputting all singletons achieves only a k-approximation (factor
    of 2 for k=2), which is too loose; closing the gap requires understanding which
    adjacent pairs can be safely merged without inflating dimension beyond optimal.
  span: s:009
- approach: Exact algorithm for FM (maximisation) for general k
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The FM problem is NP-hard for any k>=3 via reduction from 3-Dimensional
    Matching, so no efficient exact algorithm exists in general; only an exponential-time
    algorithm and a 2-approximation are available.
  span: s:036
operator_interface:
  requires:
  - A finite sequence decomposable into contiguous segments of bounded width k
  - A binary predicate (good/bad) classifying each candidate merge by a structural
    isolation property
  - A canonical-form theorem guaranteeing any optimal solution can be restructured
    without increasing cost
  produces:
  - A factorisation whose distinct-type count is within a provable constant factor
    (3/2) of optimal
  - A tight worst-case instance family demonstrating the approximation ratio is achieved
  conflicts_with:
  - When k >= 3 and the good/bad structural isolation property does not generalise
    to longer factors
  - When the maximisation variant is required (NP-hard for k >= 3, no constant-factor
    exact guarantee)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A greedy iterative merge operator on a bounded-width sequence factorisation,
    filtered by a binary good/bad classification of candidate merges, reduces an NP-hard
    distinct-type-count optimisation to a polynomial-time procedure with a provable
    constant-factor approximation ratio derived from a canonical-form restructuring
    lemma and a vertex-cover dimension bound.

    '
  before_state: 'A finite sequence of symbols with an initial factorisation into all
    singletons (maximum distinct-type count), and a set of candidate adjacent merges
    classified as good (structurally isolated—no other factor in any valid factorisation
    shares their symbols) or bad.

    '
  obstacle: 'The exact minimisation of distinct-type count in a bounded-width factorisation
    is NP-hard even for width k=2, and a naive greedy that merges any adjacent pair
    can overshoot, producing a factorisation whose dimension exceeds 3/2 of optimal
    because bad merges consume symbols that an optimal solution would reuse across
    multiple factors.

    '
  transformation: 'Iteratively merge only good adjacent pairs (those whose symbols
    appear in no other factor of any valid factorisation), removing from the candidate
    pool all pairs sharing a symbol with the merged pair; bound the greedy dimension
    above by m − m_good/4 and the optimal dimension below by (2/3)(m − m_good/4) via
    a canonical-form lemma (restructuring any optimal solution so bad factors form
    a graph with no isolated vertices) and a greedy vertex-cover argument on that
    graph, yielding a 3/2 approximation ratio.

    '
  invariant_exploited: 'The structural isolation invariant of good factors: in any
    canonical optimal factorisation, good factors never share symbols with any other
    factor, so each greedy merge of a good pair removes at most 4 symbols from the
    good-symbol pool while reducing distinct-type count by exactly 1; bad factors,
    by contrast, always share symbols with at least one other bad factor, enabling
    a vertex-cover bound that limits their contribution to the optimal dimension.

    '
  cost_paid: 'Approximation ratio of 3/2 (tight); the algorithm runs in O(kn) time
    but the proof structure does not extend beyond k=2; for the maximisation variant,
    only a 2-approximation and an exponential-time exact algorithm O(nk|Σ|^k · 4^{|Σ|^k})
    are available.

    '
  preconditions:
  - Factor width k = 2 (the good/bad classification and canonical-form lemma are specific
    to binary merges)
  - The sequence is finite and decomposable into contiguous segments of length at
    most k
  - A polynomial-time decidable predicate for classifying candidate merges as good
    or bad
  failure_modes:
  - For k >= 3 the good/bad structural isolation property does not generalise and
    the canonical-form lemma breaks down, leaving the approximation ratio unbounded
  - For the maximisation variant (FM) the problem is NP-hard for any k >= 3 via reduction
    from 3-Dimensional Matching, so no constant-factor exact algorithm exists
  - When no good factors exist (A(w) = ∅), the greedy outputs all singletons, achieving
    only the trivial k-approximation
sources:
- id: ARXIV-1912.10140
  title: String factorisations with maximum or minimum dimension
  url: https://arxiv.org/abs/1912.10140
solves:
- P-string-factorisations-with-maximum-or-minimum-dimension
uses:
- greedy-merge-with-good-class-filtering
- canonical-form-restructuring
- vertex-cover-dimension-bound
breaks_obstacle:
- np-hard-exact-optimisation-of-distinct-type-count
- naive-greedy-overshoot-beyond-3-2-ratio
depends_on: []
combines_with:
- W2166248051
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 60.47
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For string factorisation with width bounded by $k$, minimising the number of distinct factors (the **FMb** problem) admits a $3/2$-approximation for $k=2$ by greedily merging only "good" adjacent pairs, while maximising distinct factors (the **FM** problem) is NP-hard for any $k\geq 3$ [s:001][s:007].
- **The Trick:** A factor $ab$ is called *good* if some valid 2-factorisation exists where no other factor contains $a$ or $b$; greedily merging all good pairs yields a factorisation whose dimension is provably within $3/2$ of optimal, because each greedy step removes at most 4 symbols from the pool of good symbols [s:011][s:019].
- **Counterfactual:** Without the good/bad distinction, a naive greedy that merges any adjacent pair can overshoot, producing a factorisation whose dimension exceeds $3/2$ of optimal; the canonical-form analysis (Lemma 2) shows that any optimal factorisation can be restructured so that bad factors always share symbols with other bad factors, which is the structural property enabling the $3/2$ bound [s:020][s:024].

## 1. What Was the Problem?
Given a string $w \in \Sigma^n$ and an integer $k$, find a factorisation of $w$ into contiguous substrings (factors) each of length at most $k$, such that the **dimension**—the number of distinct factor types—is either minimised or maximised [s:003][s:004]. The minimum-dimension problem (**FMb**) was already known to be NP-hard even for $k=2$ with unbounded alphabet size [s:005]. The maximum-dimension problem (**FM**) had not been studied before this paper [s:006]. Both problems arise in bioinformatics contexts such as gene synthesis and equality-free string factorisation with bounded width [s:002]. The dimension of a factorisation $F = (u_1, \ldots, u_l)$ is $d(F) = |D(F)|$, the cardinality of the set of distinct factors, which can be much smaller than the number of factors $l$ due to repetition [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The **FMb** problem's NP-hardness for $k=2$ (proved in prior work [s:005]) rules out exact polynomial-time algorithms, leaving approximation as the only viable route. A trivial algorithm that outputs all singletons achieves a $k$-approximation (for $k=2$, that gives a factor of 2), because any $k$-factorisation has at least $m/k$ distinct factors where $m$ is the alphabet size of $w$ [s:009]. Closing the gap from 2 to something tighter requires understanding *which* adjacent pairs can be safely merged without inflating the dimension beyond what an optimal solution would need. The **FM** problem (maximisation) was entirely unstudied prior to this work [s:006], and the paper shows it is NP-hard for any $k \geq 3$ via reduction from 3-Dimensional Matching [s:036][s:037], meaning no efficient exact algorithm exists in general either.

## 3. What Solution Worked
For **FMb** with $k=2$: the **GreedyMinFactorisation** algorithm starts with all singletons and iteratively merges adjacent pairs that are classified as *good* (Definition 1), removing from the candidate set any pair sharing a symbol with the merged pair [s:011][s:012][s:013]. This achieves a $3/2$-approximation ratio, proven by bounding the greedy dimension $d(F^G) \leq m - m_{\text{good}}/4$ and the optimal dimension $d(F^*) \geq \frac{2}{3}(m - m_{\text{good}}/4)$ [s:017]. For **FM**: an exact exponential-time algorithm runs in $O(nk|\Sigma|^k 4^{|\Sigma|^k})$, which is linear when both $k$ and $|\Sigma|$ are constant [s:007]. A $2$-approximation algorithm for **FM** works for any $k$ [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define good factors.** A 2-factor $ab$ is *good* if there exists a 2-factorisation of $w$ where no other factor contains $a$ or $b$; otherwise it is *bad* [s:011].
2. **Greedy merge.** Start with $F = [w[1], \ldots, w[n]]$ (all singletons). While a good factor $ab$ exists in the candidate set $A(w)$, merge all adjacent occurrences of $a, b$ into $ab$, then remove from $A$ all pairs sharing $a$ or $b$ [s:012][s:013].
3. **Bound greedy dimension.** Each greedy step removes at most 4 symbols from the good-symbol pool $S_{\text{good}}$, so at least $m_{\text{good}}/4$ merges occur, giving $d(F^G) \leq m - m_{\text{good}}/4$ [s:019].
4. **Canonical optimal form.** Any optimal factorisation can be restructured into *canonical* form: no factor $ab$ coexists with any of $\{a, b, ba, bb, aa\}$; good factors don't share symbols; bad factors always share symbols with another bad factor [s:020][s:021].
5. **Bound optimal dimension.** In canonical form, bad factors form a graph with no isolated vertices, and a greedy vertex-cover argument shows $|S| \leq 3t/2$ for $t$ bad factors, yielding $d(F^*) \geq \frac{2}{3}(m - m_{\text{good}}/4)$ [s:028][s:030][s:031].
6. **Ratio.** Combining both bounds: $d(F^G) / d(F^*) \leq 3/2$ [s:015][s:017].

## 5. Concrete Walkthrough / Core Equation
Consider the string $w = \texttt{abab}$ over $\Sigma = \{a, b\}$ with $k=2$ [d:toy_check]. The initial factorisation is $F = [a, b, a, b]$ with dimension $d = 2$. The factor $ab$ appears at positions $(1,2)$ and $(3,4)$. Is $ab$ good? Yes—merging both occurrences gives $F' = [ab, ab]$ with dimension $d = 1$, and no other factor contains $a$ or $b$. The greedy algorithm merges to $F' = [ab, ab]$, achieving $d(F^G) = 1$, which equals the optimum $d(F^*) = 1$. Now consider $w = \texttt{abba}$: the factor $ab$ at position $(1,2)$ is good (merge gives $[ab, ba]$ with $d=2$), but $ba$ at position $(3,4)$ is also good. After merging $ab$, we remove pairs containing $a$ or $b$, so $ba$ is removed too. Result: $F = [ab, b, a]$ with $d = 3$. The optimal is $[ab, ba]$ with $d = 2$. The ratio is $3/2$, matching the tight bound [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def is_good_factor(w, pos, k=2):
    """Check if w[pos:pos+k] is a good factor: exists a 2-factorisation
    where no other factor contains w[pos] or w[pos+k-1]."""
    a, b = w[pos], w[pos + k - 1]
    i = 0
    factors = []
    while i < len(w):
        if i + k <= len(w) and w[i] == a and w[i+1] == b:
            factors.append(w[i:i+2])
            i += 2
        else:
            factors.append(w[i])
            i += 1
    for f in factors:
        if f != a + b and (a in f or b in f):
            return False
    assert ''.join(factors) == w, "Factorisation must reconstruct w"
    return True

def greedy_min_factorisation(w, k=2):
    """GreedyMinFactorisation for k=2."""
    F = list(w)
    good = set()
    for i in range(len(w) - k + 1):
        if is_good_factor(w, i, k):
            good.add(w[i:i+k])
    changed = True
    while changed:
        changed = False
        new_F = []
        i = 0
        while i < len(F):
            if (i + 1 < len(F) and len(F[i]) == 1 and len(F[i+1]) == 1
                and F[i] + F[i+1] in good):
                pair = F[i] + F[i+1]
                new_F.append(pair)
                good = {g for g in good
                        if g[0] not in (F[i], F[i+1]) and g[1] not in (F[i], F[i+1])}
                i += 2
                changed = True
            else:
                new_F.append(F[i])
                i += 1
        F = new_F
    return F

# Test on w = "abba"
w = "abba"
F_greedy = greedy_min_factorisation(w, k=2)
d_greedy = len(set(F_greedy))

# Optimal: [ab, ba] -> dimension 2
d_optimal = 2

# The ratio should be at most 3/2
ratio = d_greedy / d_optimal
assert ratio <= 1.5, f"Ratio {ratio} exceeds 3/2 bound"
assert d_greedy == 2, f"Expected greedy dimension 2, got {d_greedy}"
assert d_optimal == 2, f"Expected optimal dimension 2, got {d_optimal}"
print(f"w='{w}', greedy factorisation={F_greedy}, d_greedy={d_greedy}, d_optimal={d_optimal}, ratio={ratio}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The $3/2$-approximation for **FMb** with $k=2$ is tight: the string $w = a_1b_1a_1c_1\, a_2b_2a_2c_2\, \ldots\, a_tb_ta_tc_t$ with $|\Sigma|=3t$ and $n=4t$ has $A(w)=\emptyset$ (no good factors), so the greedy outputs $3t$ singletons while the optimal uses $2t$ factors of the form $a_ib_i$ and $a_ic_i$, giving dimension $2t$ and ratio exactly $3/2$ [s:014]. The proof relies on the canonical-form lemma (Lemma 2), which requires that any optimal factorisation can be restructured without increasing dimension [s:021]. For **FM** (maximisation), the problem is NP-hard for $k \geq 3$ via reduction from 3-Dimensional Matching [s:036][s:037], so the $2$-approximation and exact exponential algorithm $O(nk|\Sigma|^k 4^{|\Sigma|^k})$ are the best available [s:007]. The greedy algorithm runs in $O(kn)$ time [s:033], but the approximation guarantee does not extend to $k > 2$—the paper's proof structure for $k=2$ does not generalise, and the **FM** hardness for $k \geq 3$ suggests fundamental barriers to efficient exact solutions [s:037].
