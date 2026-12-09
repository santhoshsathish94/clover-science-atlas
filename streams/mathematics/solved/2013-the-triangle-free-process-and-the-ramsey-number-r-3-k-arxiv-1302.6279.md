---
schema_version: '2.1'
id: ARXIV-1302.6279
kind: solved_problem
title: The triangle-free process and the Ramsey number $R(3,k)$
year: 2013
streams:
- mathematics
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 1741b6ca20c6d22a5dc2983de2cf2f4d93685e4efec548d3d77a9dc7413e2b9b
raw_observation:
  what_was_getting_in_the_way: Prior work could only follow the triangle-free process for a constant fraction
    of its lifespan because the error terms in tracking key graph parameters (like Q(m), the number of
    open edges) grew too large to control the process to its end [s:013][s:024].
  what_changed: The authors exploited the self-correcting nature of a three-dimensional system (Q, X̄,
    Ȳ) using a Lyapunov function, and introduced higher-order "derivative" variables V_e^(k)(m) that track
    walk-distance averages in the Y-graph with exponentially decreasing error bounds [s:025][s:026].
  what_moved: The triangle-free process is followed all the way to (1/2√2 − ε)n^{3/2}√(log n) steps, yielding
    a lower bound on R(3,k) within a factor of 4+o(1) of Shearer's upper bound, significantly improving
    Kim's 1995 result [s:003][s:007].
one_sentence_insight: The triangle-free process is self-correcting in a coupled three-variable system,
  even though no single variable is self-correcting alone [s:025].
the_trick: Track Q(m), X̄(m), and Ȳ(m) jointly via a Lyapunov function that reveals a whirlpool-like contraction
  in the coupled system, proving self-correction even though Q alone is not self-correcting [s:025]. Then
  introduce higher-order variables V_e^(k)(m) — weighted averages of Y_f(m) over walk-distance k in the
  Y-graph — whose error bounds decrease exponentially in k, enabling super-exponentially shrinking absolute
  error that keeps the process analyzable to its asymptotic end [s:026][s:024].
counterfactual: Without the self-correction mechanism and the V_e^(k) hierarchy, the error in tracking
  Y_e(m) would have overwhelmed the process before reaching the end, leaving the process unanalyzable
  past a constant fraction of its duration [s:024][s:040].
enabling_conditions:
- The coupled three-variable system (Q, X̄, Ȳ) admits a Lyapunov function proving joint self-correction
  despite no single variable being self-correcting [s:025].
- Random walks on the Y-graph mix in constant time, which is vital for the exponential error decay in
  the V_e^(k) hierarchy [s:026].
- All small subgraph counts are tracked using building sequences to control martingale increments, enabling
  Freedman's inequality to keep all parameters within predicted bounds with probability 1 − n^{−log n}
  [s:027][s:020][s:021].
- The error term for Q(m) decreases super-exponentially in t = m·n^{−3/2}, which is what allows the process
  to be followed to its asymptotic end [s:024][s:031].
problem_structure:
  objects: 'A random graph process on n vertices: edges of K_n are added one by one uniformly at random,
    skipping any that would create a triangle, producing a maximal triangle-free graph G_{n,△}. Key tracked
    quantities include Q(m) (open edges), X_e(m) (triangle-forming open edges per edge e), and Y_e(m)
    (open edges closed by adding e).'
  unknown: The number of edges e(G_{n,△}) at termination and the independence number α(G_{n,△}), which
    together determine a lower bound on the Ramsey number R(3,k).
  constraints: The graph must remain triangle-free at every step; edges are added uniformly at random
    from non-edges that do not create triangles; the process ends when no such edge exists (maximal triangle-free).
  objective: Prove that e(G_{n,△}) ≥ (1/4√2 − o(1))n^{3/2}√(log n) and that α(G_{n,△}) is small enough
    to yield R(3,k) = Ω(k²/log k) with a constant within factor 4+o(1) of Shearer's upper bound.
  regime: Large-n asymptotic regime with m up to (1/2√2 − ε)n^{3/2}√(log n) steps; the process runs for
    a superconstant but sub-quadratic number of steps where the graph density is p ≈ 2m/n² and the open-edge
    proportion decays as e^{−4t²}.
  invariants: The graph remains triangle-free throughout; the coupled system (Q, X̄, Ȳ) evolves in a self-correcting
    fashion governed by a Lyapunov function; the predicted trajectory Q(m) ≈ e^{−4t²}·C(n,2) holds with
    super-exponentially shrinking error in t = m·n^{−3/2}.
failed_attempts:
- approach: Bohman (2009) followed the triangle-free process for a constant proportion of its duration,
    tracking Q(m) with absolute error bounds only.
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Bohman could only maintain absolute error bounds on Q(m), X̄(m), and Ȳ(m), not the much
    smaller relative error needed to push the process to its end; the coupled system of Y_e(m) variables
    allowed errors to compound without a self-correction mechanism, so the tracking broke down before
    the process finished [s:024][s:013].
  span: s:013
- approach: Tracking Y_e(m) for each open edge e directly, without higher-order walk-distance variables.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The expected change of Y_e(m) depends on other Y_f(m) variables, creating a coupled system
    where errors compound superlinearly; without the V_e^(k) hierarchy providing exponentially decreasing
    error bounds in walk-distance k, the accumulated error overwhelmed the process [s:040][s:042][s:026].
  span: s:040
operator_interface:
  requires:
  - A stochastic process whose key parameters form a closed coupled system (each variable's expected change
    depends only on the others at the same step)
  - A natural time-scale parameter t such that the process duration scales predictably with system size
  - A graph or combinatorial structure supporting walk-distance filtration for defining higher-order derivative
    variables
  produces:
  - Tight trajectory tracking of all coupled parameters to the asymptotic end of the process with super-exponentially
    shrinking absolute error
  - A provable bound on the process endpoint (e.g., number of surviving elements) via concentration of
    the coupled system around its predicted trajectory
  conflicts_with:
  - Regime where the coupled system approaches a degenerate fixed point (e.g., one variable vanishes),
    causing relative error to diverge
  - Systems where the coupling graph lacks sufficient mixing (random walks do not mix in constant time),
    breaking the exponential decay of higher-order variable errors
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'A coupled multi-variable stochastic system is shown to be self-correcting via a Lyapunov
    function on the joint state, with a hierarchy of higher-order "derivative" variables defined by walk-distance
    averaging whose error bounds decrease exponentially in walk-distance, enabling tight tracking of the
    entire system to its asymptotic endpoint.

    '
  before_state: 'A stochastic process governed by multiple interdependent parameters, where each parameter''s
    expected evolution depends on the others, forming a closed but tightly coupled system. Prior analysis
    could track only absolute error bounds, which grew too large to sustain the process to completion.

    '
  obstacle: 'Error terms in tracking key parameters of a coupled stochastic system compound over time
    because no single variable is self-correcting in isolation; the interdependence creates a feedback
    loop where accumulated error in one variable propagates and amplifies through the others, causing
    the analysis to break down before the process reaches its natural endpoint.

    '
  transformation: '(1) Construct a Lyapunov function on the joint state of the coupled system, proving
    that the system as a whole is self-correcting even though no individual component is. (2) Define a
    hierarchy of higher-order variables V^{(k)} as weighted averages over walk-distance k in the coupling
    graph, with error bounds decreasing exponentially in k. (3) Show that random walks on the coupling
    graph mix in constant time, ensuring the hierarchy converges. (4) Apply martingale concentration to
    show all tracked parameters stay within predicted trajectories with high probability, with absolute
    error decreasing super-exponentially in the rescaled time parameter.

    '
  invariant_exploited: 'The coupled system possesses a hidden contraction structure (Lyapunov function)
    that is invisible at the level of any single variable; additionally, the exponential mixing of random
    walks on the coupling graph ensures that walk-distance-averaged variables converge rapidly, giving
    exponentially decreasing error bounds in the walk-distance index k.

    '
  cost_paid: 'Introduction of an infinite hierarchy of higher-order variables V^{(k)} (truncated at a
    depth sufficient for the proof), requiring tracking of all small subgraph counts via building sequences,
    and application of Freedman''s martingale inequality at each level; the method does not extend to
    the final vanishing phase where one variable approaches zero and relative error becomes unmanageable.

    '
  preconditions:
  - The coupled system must be closed — the expected change of each variable depends only on the other
    variables at the same step, not on external inputs
  - The coupling graph must exhibit constant-time mixing of random walks, ensuring exponential decay of
    walk-distance-averaged errors
  - A rescaled time parameter t must exist such that the process duration and error bounds scale predictably
    with system size
  - Martingale concentration inequalities (e.g., Freedman's) must be applicable to the increments of each
    tracked variable
  failure_modes:
  - Near the endpoint where one variable approaches zero, relative error tracking becomes unmanageable
    and the method breaks down
  - If the coupling graph lacks sufficient mixing (e.g., near-percolation thresholds), the exponential
    decay of higher-order variable errors fails
  - If the system is not closed (external dependencies leak in), the Lyapunov argument does not apply
  - The super-exponential error decay holds only in the regime where the rescaled time t remains bounded
    away from the critical endpoint
sources:
- id: ARXIV-1302.6279
  title: The triangle-free process and the Ramsey number $R(3,k)$
  url: https://arxiv.org/abs/1302.6279
solves:
- P-the-triangle-free-process-and-the-ramsey-number-r-3-k
uses:
- lyapunov-coupled-self-correction
- hierarchical-walk-distance-smoothing
breaks_obstacle:
- compounding-error-in-coupled-stochastic-system
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: bb2ff020459e
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.54
  clarity_editor:
    role: eng-08
    exec_on: eng-00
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
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Prior work could only follow the triangle-free process for a constant fraction of its lifespan because the error terms in tracking key graph parameters (like $Q(m)$, the number of open edges) grew too large to control the process to its end [s:013][s:024].
- **What Changed:** The authors exploited the self-correcting nature of a three-dimensional system $(Q, \overline{X}, \overline{Y})$ using a Lyapunov function, and introduced higher-order "derivative" variables $V_e^{(k)}(m)$ that track walk-distance averages in the $Y$-graph with exponentially decreasing error bounds [s:025][s:026].
- **What Moved:** The triangle-free process is followed all the way to $(1/2\sqrt{2} - \varepsilon)n^{3/2}\sqrt{\log n}$ steps, yielding a lower bound on $R(3,k)$ within a factor of $4+o(1)$ of Shearer's upper bound, significantly improving Kim's 1995 result [s:003][s:007].
- **One-Sentence Insight:** The triangle-free process is self-correcting in a coupled three-variable system, even though no single variable is self-correcting alone [s:025].
- **The Trick:** Track $Q(m)$, $\overline{X}(m)$, and $\overline{Y}(m)$ jointly via a Lyapunov function, plus higher-order variables $V_e^{(k)}(m)$ whose error bounds decrease exponentially in walk-distance $k$, enabling super-exponentially shrinking absolute error [s:024][s:026].
- **Counterfactual:** Without the self-correction mechanism and the $V_e^{(k)}$ hierarchy, the error in tracking $Y_e(m)$ would have overwhelmed the process before reaching the end, leaving the process unanalyzable past a constant fraction of its duration [s:024][s:040].

## 1. What Was the Problem?
The Ramsey number $R(3,k)$ is the smallest $n$ such that every red-blue edge coloring of $K_n$ contains a red triangle or a blue $K_k$ [s:005]. Erdős and Szekeres proved $R(3,k) = O(k^2)$ in 1935, and Ajtai–Komlós–Szemerédi improved this to $O(k^2/\log k)$ in 1980 [s:006]. The lower bound $R(3,k) = \Omega(k^2/\log k)$ was proved by Kim in 1995 using the semi-random method [s:006]. The triangle-free process — adding edges of $K_n$ one by one at random, skipping any that would create a triangle — was proposed by Bollobás and Erdős in 1990 as a potential source of better lower bounds [s:012]. The final graph $G_{n,\triangle}$ is a maximal triangle-free graph whose independence number gives a lower bound on $R(3,k)$ [s:011][s:016]. The key question was: how large is $e(G_{n,\triangle})$, and what is the independence number of $G_{n,\triangle}$? [s:012][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Bohman (2009) followed the triangle-free process for a constant proportion of its duration, proving $e(G_{n,\triangle}) = \Omega(n^{3/2}\sqrt{\log n})$ [s:013]. The bottleneck was controlling the number of open edges $Q(m)$ — edges whose endpoints share no common neighbor — which determines when the process ends [s:022]. To track $Q(m)$, one must track $\overline{Y}(m)$ (average $Y$-neighbours per open edge), which in turn depends on $\overline{X}(m)$ (average $X$-neighbours) [s:036][s:037]. Bohman could only maintain absolute error bounds on these variables, not the much smaller relative error needed to push the process to its end [s:024]. The core difficulty was controlling $Y_e(m)$ for each open edge $e$: its expected change depends on other $Y_f(m)$ variables, creating a coupled system where errors could compound [s:040][s:042]. Without a mechanism to suppress error accumulation, the tracking broke down before the process finished [s:024].

## 3. What Solution Worked
The authors introduced a three-step self-correction mechanism [s:024]. First, they showed that the three-dimensional system $(Q(m), \overline{X}(m), \overline{Y}(m))$ has a "whirlpool-like" structure: although $Q(m)$ alone is not self-correcting, the coupled system is, as proven via a Lyapunov function [s:025]. Second, they defined higher-order variables $V_e^{(k)}(m)$ — weighted averages of $Y_f(m)$ over edges at walk-distance $k$ from $e$ in the $Y$-graph — whose error bounds decrease exponentially in $k$, enabling proof of self-correction [s:026]. Third, they tracked the number of copies of every small graph structure $F$ in $G_m$ (up to the point where each is likely to disappear), using "building sequences" to handle martingale bounds [s:027]. The key analytical tool was Freedman's martingale concentration inequality, applied to show that each tracked parameter stays within its predicted trajectory with high probability [s:020][s:021]. The error term for $Q(m)$ decreases super-exponentially in $t = m \cdot n^{-3/2}$, which is what allows the process to be followed to its asymptotic end [s:024][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the triangle-free process: start with empty $G_0$, add edges uniformly at random from non-edges that don't create triangles, ending when no such edge exists [s:011].
2. Track $Q(m)$, the number of open edges (edges with no common neighbor), which decays as $e^{-4t^2}\binom{n}{2}$ where $t = m \cdot n^{-3/2}$ [s:031][s:032].
3. Define $Y_e(m)$ = number of open edges $f$ that would be closed if $e$ is added, and $X_e(m)$ = number of open edges $f$ forming a triangle with $e$ via a third open edge [s:023][s:035][s:037].
4. Show these variables form a "closed" system: the expected change of each depends only on the others at the same step [s:024].
5. Prove the coupled system $(Q, \overline{X}, \overline{Y})$ is self-correcting via a Lyapunov function, despite $Q$ alone not being self-correcting [s:025].
6. Introduce $V_e^{(k)}(m)$: weighted averages of $Y_f(m)$ over walk-distance $k$ in the $Y$-graph, with error bounds decreasing exponentially in $k$ [s:026].
7. Show random walks on the $Y$-graph mix in constant time, which is vital for the self-correction proof [s:026].
8. Track all small subgraph counts using "building sequences" to control martingale increments [s:027].
9. Apply Freedman's martingale inequality to show all tracked parameters stay within predicted bounds with probability $1 - n^{-\log n}$ [s:020][s:012].
10. Follow the process to $m^* = (1/2\sqrt{2} - \varepsilon)n^{3/2}\sqrt{\log n}$ steps, proving $e(G_{n,\triangle}) \geq (1/4\sqrt{2} - o(1))n^{3/2}\sqrt{\log n}$ [s:031][s:003].
11. Bound the independence number of $G_{n,\triangle}$ using pseudorandom properties, yielding $R(3,k) = \Omega(k^2/\log k)$ with a constant within factor $4+o(1)$ of Shearer's upper bound [s:003][s:017].

## 5. Concrete Walkthrough / Core Equation
The core predicted trajectory is $Q(m) \approx e^{-4t^2}\binom{n}{2}$ where $t = m/n^{3/2}$ [s:031][s:032]. This comes from the heuristic that $G_m$ resembles $G(n,p)$ with density $p \approx 2m/n^2$, so the proportion of open edges is $(1-p^2)^n \approx e^{-p^2 n} = e^{-4t^2}$ [s:032]. Below is a deterministic verification of this heuristic identity using sympy: [d:toy_check]

```python
# [d:toy_check]
import sympy as sp

n, m, p, t = sp.symbols('n m p t', positive=True)

# Heuristic: density p = 2m/n^2, proportion of open edges = (1 - p^2)^n
# Claim: (1 - p^2)^n ~ exp(-p^2 * n) for small p
p_expr = 2*m / n**2
proportion_exact = (1 - p_expr**2)**n

# Take log and expand for large n (small p regime)
log_prop = sp.log(proportion_exact)
# log((1 - p^2)^n) = n * log(1 - p^2) ~ n * (-p^2) for small p^2
# So proportion ~ exp(-n * p^2) = exp(-n * 4m^2/n^4) = exp(-4m^2/n^3)
# With t = m/n^{3/2}: -4m^2/n^3 = -4t^2
exponent = -4 * m**2 / n**3
t_sub = sp.Symbol('t', positive=True)
exponent_in_t = exponent.subs(m, t * n**sp.Rational(3,2))
exponent_simplified = sp.simplify(exponent_in_t)

# Verify: exponent_in_t should equal -4*t^2
assert sp.simplify(exponent_simplified - (-4 * t_sub**2)) == 0, "Identity failed"
print("Verified: -4m^2/n^3 = -4t^2 when t = m/n^{3/2}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The proof relies on Freedman's martingale concentration inequality, and all bad events have probability at most $n^{-\log n}$ [s:012][s:020]. The tracking of $Q(m)$ holds for $m \leq (1/2\sqrt{2} - \varepsilon)n^{3/2}\sqrt{\log n}$, which is $o(n^{3/2}\sqrt{\log n})$ steps from the end [s:015][s:031]. The method breaks down near the very end of the process where $Q(m)$ approaches zero and the relative error in tracking becomes unmanageable [s:015]. The independence number of $G_{n,\triangle}$ is roughly twice its maximum degree, which the authors conjecture is sharp [s:018]. The factor of $4+o(1)$ gap to Shearer's upper bound has two sources, each contributing a factor of two [s:017]. The authors conjecture their bound on the independence number is in fact sharp, meaning $G_{n,\triangle}$ is asymptotically extremal [s:018]. The method was later extended by Bohman and Keevash to the general $H$-free process [s:014][s:007].
