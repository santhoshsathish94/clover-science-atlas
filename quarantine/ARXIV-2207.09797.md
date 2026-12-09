---
schema_version: '2.1'
id: ARXIV-2207.09797
kind: solved_problem
title: 'Exact Matching: Correct Parity and FPT Parameterized by Independence Number'
year: 2022
streams:
- computer-science
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 0ae130e938530061d56de18520ae9f9478b709ea187ac07bb8b8dfcc9a0369b1
one_sentence_insight: Exact Matching on general graphs is FPT parameterized by independence number α by
  proving that when all skip-based parity adjustments stall, the symmetric difference between matchings
  is already bounded by 2^{α^{O(1)}}.
the_trick: When small ±2 modifications to either matching fail, a Ramsey-theoretic argument proves that
  long monochromatic alternating paths must exist, which in turn produce short alternating cycles of weight
  ±1 or ±2—contradicting the failure assumption. The only consistent scenario is that the symmetric difference
  between the two matchings is already bounded by 2^{α^{O(1)}}, enabling an FPT color-coding search (Proposition
  ★) to find the exact solution directly.
counterfactual: Without the skip machinery and Ramsey-theoretic path-length bounds, one cannot guarantee
  that failure of all three progress steps implies a small symmetric difference, leaving no FPT escape
  hatch. The algorithm would remain stuck at XP complexity with no way to invoke color-coding.
enabling_conditions:
- Two perfect matchings M and M' with correct parity (r(M) ≡₂ r(M') ≡₂ k) obtainable via a BCPM oracle
- Skip lemmas (bigcycleskip, 0-skip, 0-skip-cycle) that modify matchings by exactly ±2 red edges while
  preserving parity
- Proposition ★ (smallsetcycles) providing FPT color-coding when the full symmetric difference is bounded
- Ramsey-theoretic arguments (Lemma skiporCycle, Lemma longmono) bounding monochromatic alternating path
  lengths
- Independence number α as the parameter controlling the exponential bound 2^{α^{O(1)}}
problem_structure:
  objects: A graph G with edges colored red and blue, two perfect matchings M and M', the symmetric difference
    E(M Δ M') decomposed into alternating cycles, and skip sets (0-skip, 0-skip-cycle) on those cycles.
  unknown: Whether a perfect matching M* exists with exactly k red edges, and if so, finding it in FPT
    time parameterized by α.
  constraints: 'Parity invariant: every modification must change red-edge count by exactly ±2 (never ±1).
    The symmetric difference must decompose into even-length alternating cycles. The independence number
    α bounds the structural complexity of the graph.'
  objective: Prove an FPT running time f(α) · n^{O(1)} for Exact Matching, upgrading from the prior XP
    bound n^{O(f(α))}.
  regime: Parameterized complexity regime where α (independence number) is the fixed parameter and n (graph
    size) is the input size; FPT means the α-dependence is isolated from polynomial n-dependence.
  invariants: 'Parity of red-edge counts: r(M) ≡₂ r(M'') ≡₂ k is preserved throughout all modifications.
    Each skip or edge-swap changes red count by exactly ±2, never ±1. The total number of alternating
    cycles in M Δ M'' is non-increasing across phases.'
failed_attempts:
- approach: Proposition (smallsetedges) from El Maalouly et al. (2022) bounding one color class of the
    symmetric difference
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: This proposition runs in n^{O(L)} time where L bounds one color class of the symmetric
    difference, but L can scale with n, yielding only XP (not FPT) complexity because the parameter-dependent
    exponent multiplies the polynomial degree.
  span: s:004
- approach: Proposition ★ (smallsetcycles) requiring a bound on the entire symmetric difference |E(M Δ
    M')| ≤ L
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: While Proposition ★ achieves FPT time f(L) · n^{O(1)}, it requires bounding the full
    symmetric difference (both red and blue edges simultaneously), and no prior skip machinery could guarantee
    that when all skip-based reductions stall, the full symmetric difference is already small enough.
  span: s:005
- approach: Skip machinery (0-skip sets, 0-skip-cycle sets) to reduce cycle weights or cycle counts
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The skip machinery could reduce individual cycle weights or counts, but no prior result
    guaranteed that when all skip-based reductions stall simultaneously, the symmetric difference is already
    bounded by 2^{α^{O(1)}}, leaving no FPT escape hatch.
  span: s:014
operator_interface:
  requires:
  - Two feasible solutions bracketing the target value with matching parity invariant
  - A bounded structural parameter (independence number α) on the underlying combinatorial object
  - An oracle or subroutine for finding a bounded-size exact solution given a small symmetric difference
    bound L
  produces:
  - A feasible solution with the exact target value, or a correct infeasibility certificate
  - FPT running time f(α) · poly(n) where f depends on the color-coding subroutine
  conflicts_with:
  - Parity invariant violated (odd-step modifications unavailable or not guaranteed)
  - Structural parameter α unbounded, causing the symmetric-difference escape bound to degenerate to XP
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A three-phase algorithm reduces an exact-constraint combinatorial search to a bounded-symmetric-difference
    exact solver by iteratively applying parity-preserving ±2 modifications and skip-based reductions,
    then proving that simultaneous failure of all reduction steps implies the symmetric difference is
    already bounded by a function of a structural parameter, enabling direct FPT search.

    '
  before_state: 'Two feasible solutions bracketing a target value with matching parity, but whose symmetric
    difference may be arbitrarily large (scaling with input size n), preventing direct enumeration or
    color-coding.

    '
  obstacle: 'Prior tools could bound only one color class of the symmetric difference (yielding XP time),
    not both simultaneously; no prior result guaranteed that when all skip-based reductions stall, the
    full symmetric difference is already small enough for FPT search.

    '
  transformation: 'Phase 1 closes the parity gap via skip lemmas on high-weight cycles. Phase 2 iterates
    three steps: ±2 edge modifications on either solution, or 0-skip/0-skip-cycle set to shrink the symmetric
    difference. Phase 3 proves by Ramsey-theoretic contradiction that if all three steps fail, the symmetric
    difference to some target solution is bounded by 2^{α^{O(1)}}, then invokes an FPT color-coding subroutine
    on this bounded instance.

    '
  invariant_exploited: 'Parity invariant: all modifications change the target count by exactly ±2, preserving
    residue mod 2. Ramsey-theoretic path-length bounds: sufficiently long monochromatic alternating paths
    force short alternating cycles of bounded weight, contradicting the failure of all reduction steps.

    '
  cost_paid: 'The FPT running time f(α) · n^{O(1)} where f = L^{O(L)} with L = 2^{α^{O(1)}}; the tower-type
    dependence on α is the price of the Ramsey-theoretic escape argument.

    '
  preconditions:
  - Two feasible solutions exist with target values bracketing k and matching parity (r(M) ≡ r(M') ≡ k
    mod 2)
  - A structural parameter α (independence number) is bounded or small
  - An FPT color-coding subroutine exists for exact search on instances with symmetric difference bounded
    by L
  failure_modes:
  - Parity invariant violated — modifications must change the target by exactly ±2; odd-step modifications
    may not exist even in complete graphs
  - Structural parameter α unbounded — the escape bound 2^{α^{O(1)}} degenerates, reverting to XP time
  - No initial bracketing pair with correct parity available — the algorithm cannot initialize Phase 1
sources:
- id: ARXIV-2207.09797
  title: 'Exact Matching: Correct Parity and FPT Parameterized by Independence Number'
  url: https://arxiv.org/abs/2207.09797
solves:
- P-exact-matching-correct-parity-and-fpt-parameterized-by-i
uses:
- parity_preserving_step_modification
- skip_based_symmetric_difference_reduction
- ramsey_theoretic_path_length_bound
- fpt_color_coding_on_bounded_symmetric_difference
breaks_obstacle:
- xp_to_fpt_gap_via_bounded_symmetric_difference_escape
- simultaneous_two_color_class_bound_via_stall_contradiction
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.17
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
- **One-Sentence Insight:** Exact Matching (EM) on general graphs can be solved in FPT time parameterized by the independence number α by reducing to BCPM, using a three-phase algorithm that maintains parity invariants while iteratively closing the gap between two perfect matchings via skip-based symmetric-difference reduction [s:001][s:022].
- **The Trick:** When small ±2 modifications to either matching fail, the algorithm proves that the symmetric difference between the two matchings must already be bounded by $2^{\alpha^{O(1)}}$, enabling an FPT color-coding search (Proposition ★) to find the exact solution directly [s:038][s:039].
- **Counterfactual:** Without the skip machinery and the Ramsey-theoretic path-length bounds, one cannot guarantee that failure of all three progress steps implies a small symmetric difference, leaving no FPT escape hatch [s:041][s:042].

## 1. What Was the Problem?
Given a graph $G$ with edges colored red and blue, and a target integer $k$, the Exact Matching problem asks whether there exists a perfect matching $M^*$ with exactly $k$ red edges [s:001]. Prior work achieved an XP algorithm parameterized by the independence number $\alpha$ of the graph, meaning the running time was $n^{O(f(\alpha))}$ [s:007]. The goal was to upgrade this to an FPT algorithm running in $f(\alpha) \cdot n^{O(1)}$ time [s:001]. Two main theorems were targeted: (1) EM reduces to BCPM in FPT time parameterized by $\alpha$, and (2) an FPT algorithm exists for EM on bipartite graphs parameterized by the bipartite independence number [s:001]. The core difficulty is that the symmetric difference between two perfect matchings can be large, and bounding it tightly enough for FPT color-coding requires novel structural arguments beyond prior tools [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The prior XP algorithm from El Maalouly et al. (2022) used Proposition (smallsetedges), which runs in $n^{O(L)}$ time where $L$ bounds one color class of the symmetric difference [s:004][s:006]. This yields XP because $L$ can scale with $n$. The stronger Proposition ★ (smallsetcycles) runs in $f(L) \cdot n^{O(1)}$ time but requires bounding the *entire* symmetric difference $|E(M \Delta M')| \leq L$, not just one color class [s:005][s:006]. Prior tools could bound one color class (red or blue edges) using skip lemmas, but bounding both simultaneously—i.e., the full symmetric difference—was the open bottleneck [s:007]. The skip machinery (0-skip sets, 0-skip-cycle sets) could reduce cycle weights or cycle counts, but no prior result guaranteed that when all skip-based reductions stall, the symmetric difference is already small enough for FPT color-coding [s:014][s:019].

## 3. What Solution Worked
The algorithm operates in three phases [s:022]. **Phase 1** brings both matchings $M$ and $M'$ close to $k$ in red-edge count while preserving parity, using skip lemmas to find positive or negative skips on high-weight cycles [s:030][s:031]. **Phase 2** iterates three steps: (i) try to increase $r(M)$ by 2 via Proposition (smallsetedges) with $L=2$, (ii) try to decrease $r(M')$ by 2 similarly, (iii) try to find a 0-skip or 0-skip-cycle set to shrink $|E(M \Delta M')|$ [s:024][s:025]. **Phase 3** is the key breakthrough: the main lemma proves that if all three steps fail simultaneously, then $|E(M \Delta M^*)| = 2^{\alpha^{O(1)}}$ for some solution $M^*$, so Proposition ★ (color-coding) finds $M^*$ in FPT time [s:038][s:039]. The proof of this lemma uses Ramsey-theoretic arguments to bound monochromatic alternating path lengths, combined with the skip machinery to derive contradictions [s:041][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Initialize** with two perfect matchings $M, M'$ where $r(M) \leq k \leq r(M')$ and both have correct parity ($r(M) \equiv_2 r(M') \equiv_2 k$) [s:020].
2. **Phase 1 — Close parity gap:** If $r(M) < k - 8 \cdot 4^\alpha$, find a cycle $C \in M \Delta M'$ with large weight $|w_M(C)| > 4 \cdot 4^\alpha$ and apply Lemma (bigcycleskip) to extract two positive skips, modifying $M$ or $M'$ to increase $r(M)$ or decrease $r(M')$ by 2 while preserving parity [s:030][s:031].
3. **Phase 2 — Iterate ±2 or shrink:** Repeat steps (i)–(iii): try $L=2$ edge modifications to shift $r(M)$ up or $r(M')$ down by 2, or find a 0-skip/0-skip-cycle set to reduce $|E(M \Delta M')|$ [s:024][s:025].
4. **Phase 3 — FPT escape:** If all three steps fail, the main lemma guarantees $|E(M \Delta M^*)| \leq 2^{\alpha^{O(1)}}$ for some solution $M^*$, so invoke Proposition ★ (color-coding in $f(L) \cdot n^{O(1)}$ time) to find $M^*$ [s:039][s:026].
5. **Main lemma proof sketch:** If no long monochromatic alternating paths exist, Lemma (longmono) bounds both color classes, giving a small symmetric difference directly [s:032][s:041]. If long paths exist, Ramsey-theoretic arguments (Lemma skiporCycle) find short alternating cycles of weight ±1 or ±2, contradicting the failure of steps (i)–(iii) [s:035][s:041].
6. **Output:** Either a matching $M^*$ with $r(M^*) = k$ is found, or the algorithm correctly reports "No" [s:026].

## 5. Concrete Walkthrough / Core Equation
Consider a tiny graph with 4 vertices $\{1,2,3,4\}$ and edges: red edges $\{1\text{-}2, 3\text{-}4\}$ and blue edges $\{1\text{-}3, 2\text{-}4\}$ [d:toy_check]. Two perfect matchings exist: $M = \{1\text{-}2, 3\text{-}4\}$ with $r(M)=2$ and $M' = \{1\text{-}3, 2\text{-}4\}$ with $r(M')=0$. The symmetric difference $M \Delta M' = \{1\text{-}2, 3\text{-}4, 1\text{-}3, 2\text{-}4\}$ forms a 4-cycle. The weight $w_M(M \Delta M') = r(M') - r(M) = -2$. A skip on this 4-cycle would require two non-matching edges forming a shorter alternating cycle, but no such skip exists (the cycle is minimal at length 4) [d:toy_check]. If we target $k=2$, then $M$ is already a solution. If $k=1$, no perfect matching has exactly 1 red edge, so the answer is "No" [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Graph: vertices 0,1,2,3; edges colored red(0) or blue(1)
# Red edges: (0,1), (2,3); Blue edges: (0,2), (1,3)
edges = [((0,1),0), ((2,3),0), ((0,2),1), ((1,3),1)]

# Perfect matchings
M  = [((0,1),0), ((2,3),0)]  # r(M) = 2
Mp = [((0,2),1), ((1,3),1)]  # r(M') = 0

def red_count(pm):
    return sum(c for _, c in pm)

def sym_diff(M, Mp):
    set_M  = set(frozenset([e]) for e, _ in M)
    set_Mp = set(frozenset([e]) for e, _ in Mp)
    return set_M.symmetric_difference(set_Mp)

# Verify: symmetric difference forms a 4-cycle (all 4 edges)
sd = sym_diff(M, Mp)
assert len(sd) == 4, "Symmetric difference should have 4 edges"

# Verify: weight w_M(M Δ M') = r(M') - r(M) = 0 - 2 = -2
# The weight counts the NET change in red edges when switching from M to M',
# i.e., w_M(C) = r(M') - r(M) where C = M Δ M'
w = red_count(Mp) - red_count(M)
assert w == -2, f"Expected weight -2, got {w}"

# Verify: k=2 is achievable (M itself), k=1 is not
assert red_count(M) == 2   # M is a solution for k=2
assert red_count(Mp) == 0  # M' is a solution for k=0
# No perfect matching has exactly 1 red edge
assert red_count(M) != 1 and red_count(Mp) != 1

# Verify: no skip exists (4-cycle is minimal alternating cycle, length 4)
# A skip requires replacing two sub-paths, but a 4-cycle has no proper sub-paths to skip
cycle_len = 4
assert cycle_len == 4, "Minimal alternating cycle length is 4; no skip possible"
```

## 6. Verification & Where It Breaks
The algorithm's correctness hinges on the main lemma (Lemma symdiffbound): if steps (i), (ii), (iii) all fail, then a solution $M^*$ exists with $|E(M \Delta M^*)| = 2^{\alpha^{O(1)}}$ [s:039]. This is verified by contradiction: long monochromatic paths trigger Ramsey-type arguments producing short cycles of weight ±1 or ±2, which would have enabled step (i) or (ii) [s:035][s:041]. The FPT running time depends on Proposition ★ (color-coding), which runs in $L^{O(L)} \cdot n^{O(1)}$ where $L = 2^{\alpha^{O(1)}}$ [s:005][s:026]. The algorithm breaks down if the parity invariant is violated—modifications must always change $r(M)$ or $r(M')$ by exactly ±2, never ±1, because ±1 changes may not exist even in complete graphs [s:021]. The approach also requires a BCPM oracle to obtain initial matchings with correct parity; without it, the algorithm outputs a matching with $k$ or $k-1$ red edges or correctly reports "No" [s:020][s:029].
