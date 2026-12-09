---
schema_version: '2.1'
id: ARXIV-2105.12168
kind: solved_problem
title: The jump of the clique chromatic number of random graphs
year: 2021
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 152b3de880bdefa1e0c6cbbf8f74e1f03eb2d80f77caa1baa618e86537b8061c
one_sentence_insight: The clique chromatic number of random graphs jumps by a polynomial
  factor of n^Ω(1) around p ≈ n^{-1/2}, driven by an exponential factor e^{-np²} capturing
  triangle-free edge probability.
the_trick: Introduce a degree-truncation auxiliary variable X'_S that counts pairs
  not "safely covered" by marking only the lexicographically first x = 6sp edges from
  each external vertex, which upper-bounds the true uncovered count X_S but has tractable
  tail behavior via bounded differences. This allows a union bound over all binomial(n,s)
  vertex sets where standard concentration inequalities produce tails too weak to
  survive the combinatorial explosion.
counterfactual: Without the degree-truncation trick, concentration inequalities yield
  tail bounds of e^{-O(s)} which are insufficient for a union bound over p^{-s} vertex
  sets, leaving the polynomial jump from n^{1/2+o(1)} to n^{1/4+o(1)} unresolved.
  Without the e^{-np²} exponential factor, the sharp transition in clique chromatic
  number around p ≈ n^{-1/2} would appear smooth rather than exhibiting a polynomial
  jump.
enabling_conditions:
- Edge probability p lies in the window n^{-0.6} ≤ p ≤ n^{-0.4} where the exponential
  factor e^{-np²} drives the transition
- Degree truncation parameter x = 6sp remains small enough that bounded differences
  inequality yields usable concentration for X'_S
- The factor (1-p^k)^{n/(k-1)} ≈ e^{-np^k/(k-1)} provides exponential suppression
  of uncovered cliques, creating the polynomial jump mechanism
problem_structure:
  objects: Random graph G_{n,p} on n vertices with edge probability p; inclusion-maximal
    cliques; k-vertex subsets S of size s; uncovered k-sets X_S and uncovered k-cliques
    Y_S; degree-truncated auxiliary count X'_S.
  unknown: The asymptotic clique chromatic number χ_c(G_{n,p}) as a function of n
    and p, specifically its precise polynomial order in the critical regime around
    p ≈ n^{-1/2}.
  constraints: No inclusion-maximal clique may be monochromatic; χ_c is not monotone
    under subgraphs; deciding χ_c ≤ 2 is NP-complete; concentration must hold uniformly
    over all binomial(n,s) vertex sets simultaneously.
  objective: Establish tight asymptotic bounds χ_c(G_{n,p}) = Θ̃(max{e^{-np²}np/log(np),
    p^{3/2}n/√(log n)}) for n^{-0.6} ≤ p ≤ n^{-0.4}, proving a whp lower bound by
    showing every s-vertex set contains an uncovered clique.
  regime: Sparse to moderately sparse random graphs where average degree np = n^{x+o(1)}
    with x ∈ (0,1), focusing on the critical window n^{-0.6} ≤ p ≤ n^{-0.4} around
    p ≈ n^{-1/2} where a polynomial jump occurs.
  invariants: The exponential factor e^{-np²} governs the probability an edge is not
    contained in a triangle; the degree-truncation parameter x = 6sp controls the
    bounded-differences sensitivity; the ratio X'_S/X_S remains close to 1 whp under
    the truncation scheme.
failed_attempts:
- approach: Standard concentration inequalities (Janson's inequality for monotone
    events and McDiarmid's bounded differences inequality) applied directly to X_S
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These inequalities only yield tail bounds of the form Pr(X_S ≤ δ
    E[X_S]) ≤ e^{-O(s)}, which are insufficient for a union bound over all binomial(n,s)
    ≤ p^{-s} vertex sets S because the combinatorial explosion of sets overwhelms
    the exponential tail decay.
  span: s:033
- approach: Direct concentration arguments without degree truncation, relying on the
    mild dependencies between "not covered" events
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: There are many mild dependencies between the various "not covered"
    events across different vertex sets, making direct concentration arguments fail
    to produce bounds strong enough for a union bound over all candidate color classes.
  span: s:033
- approach: Prior work by McDiarmid, Mitsche and Prałat (2016) without the crucial
    exponential factor e^{-np²}
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The prior bounds lacked the crucial exponential factor e^{-np²} capturing
    the probability an edge is not contained in a triangle, which is the mechanism
    driving the polynomial jump, leaving a gap of n^{1/4+o(1)} ≤ χ_c ≤ n^{1/2+o(1)}
    around p ≈ n^{-1/2}.
  span: s:011
operator_interface:
  requires:
  - A random combinatorial structure where a target count variable is dominated by
    a truncated auxiliary variable with bounded differences
  - A union bound over a super-polynomially large family of subsets, where per-set
    tail bounds must be strong enough to survive the cardinality
  - An exponential suppression factor (e.g., e^{-np^k}) governing the transition regime
  produces:
  - Tight polynomial-order bounds on a chromatic-type parameter exhibiting a sharp
    phase transition at a critical density
  - A concentration inequality for a dependent counting variable via degree-truncation,
    valid uniformly over all subsets of a given size
  conflicts_with:
  - Regimes where the truncation parameter x = 6sp grows too large for bounded-differences
    concentration to yield non-trivial tails (p >> n^{-1/3})
  - Problems where the target variable cannot be upper-bounded by a monotone surrogate
    amenable to bounded differences
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'A dependent counting variable over a random structure is sandwiched
    between a truncated auxiliary variable (amenable to bounded-differences concentration)
    and the original variable, enabling a union bound over exponentially many subsets
    to establish uniform lower-tail concentration and hence a sharp phase transition
    in a global parameter.

    '
  before_state: 'A random combinatorial structure with a target counting variable
    X_S defined on each subset S of a ground set, where X_S counts "uncovered" elements.
    Standard concentration inequalities yield tail bounds too weak (e^{-O(s)}) to
    survive a union bound over binomially many subsets.

    '
  obstacle: 'Mild dependencies among the indicator events defining X_S prevent direct
    application of Janson-type or McDiarmid-type concentration at the strength needed
    for a union bound over p^{-s} subsets; the tail bound must be strengthened by
    a factor exponential in a density parameter.

    '
  transformation: '(1) Define a degree-truncated auxiliary variable X''_S >= X_S by
    marking only the lexicographically first x edges from each external vertex, capping
    the influence of any single edge on X''_S. (2) Prove X''_S concentrates via bounded
    differences (changing one edge shifts X''_S by at most a bounded amount). (3)
    Show X''_S approximates X_S up to a lower-order error via a first-moment degree-counting
    argument. (4) Combine to get X_S >= delta * E[X_S] uniformly over all S, then
    apply Janson''s inequality to certify existence of uncovered substructures.

    '
  invariant_exploited: 'The exponential factor (1 - p^k)^{n/(k-1)} ≈ e^{-np^k/(k-1)}
    captures the probability that a given element remains uncovered by any external
    witness, creating a multiplicative gap between the two competing terms in the
    max that drives the polynomial phase transition.

    '
  cost_paid: 'The truncation at x = 6sp introduces an approximation gap between X''_S
    and X_S that must be controlled by a separate first-moment argument; the bounded-differences
    bound degrades as x grows, limiting the method to density regimes where x remains
    sublinear.

    '
  preconditions:
  - The target variable X_S must be upper-bounded by a truncated surrogate X'_S whose
    sensitivity to any single random variable is bounded by a parameter that grows
    sublinearly in the subset size.
  - The density parameter must lie in a regime where the exponential suppression factor
    is neither trivially 1 nor trivially 0 (intermediate transition window).
  - A union bound over all subsets of size s must be feasible, requiring per-subset
    tail probability to exceed the logarithm of the subset count.
  failure_modes:
  - When the truncation parameter x = 6sp becomes too large (p >> n^{-1/3}), the bounded-differences
    tail bound weakens to the point where the union bound over all subsets fails.
  - When the exponential factor e^{-np^k} is either near 1 (very sparse) or near 0
    (very dense), the transition is not polynomial and the two-term max structure
    degenerates, requiring different techniques.
  - If the dependency structure among uncovered-element events is too strong (e.g.,
    high clustering), the Janson inequality step at the end may not yield the desired
    existence guarantee.
sources:
- id: ARXIV-2105.12168
  title: The jump of the clique chromatic number of random graphs
  url: https://arxiv.org/abs/2105.12168
solves:
- P-the-jump-of-the-clique-chromatic-number-of-random-graphs
uses:
- bounded_differences_concentration
- degree_truncation_auxiliary_approximation
- union_bound_over_exponentially_many_sets
- janson_inequality_for_dependent_events
breaks_obstacle:
- concentration_fails_under_mild_dependencies_across_exponentially_many_sets
- missing_exponential_factor_in_transition_threshold
depends_on: []
combines_with:
- ARXIV-2104.04850
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.82
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The clique chromatic number of $G_{n,p}$ undergoes a polynomial "jump" by a factor of $n^{\Omega(1)}$ around $p \approx n^{-1/2}$, driven by an exponential factor $e^{-np^2}$ that captures the probability an edge is not contained in a triangle [s:011][s:014].
- **The Trick:** Introduce a "degree-truncation" auxiliary variable $X'_S$ that approximates the count of uncovered $k$-sets $X_S$ but has tractable tail behavior via bounded differences, enabling a union bound over all $s$-vertex sets where standard concentration inequalities fail [s:033][s:035][s:036].
- **Counterfactual:** Without the $e^{-np^2}$ factor, the clique chromatic number would appear to transition smoothly, missing the sharp polynomial jump from $n^{1/2+o(1)}$ down to $n^{1/4+o(1)}$ that McDiarmid, Mitsche and Prałat left as an open problem [s:009][s:010][s:011].

## 1. What Was the Problem?
The clique chromatic number $\chi_c(G)$ is the smallest number of colors needed so that no inclusion-maximal clique is monochromatic [s:005]. Unlike the usual chromatic number, $\chi_c(G)$ is not monotone under subgraphs and deciding $\chi_c(G) \le 2$ is NP-complete [s:007][s:008]. McDiarmid, Mitsche and Prałat (2016) showed that for $G_{n,p}$ with average degree $np = n^{x+o(1)}$, $x \in (0,1)\setminus\{1/2\}$, the clique chromatic number is $n^{f(x)+o(1)}$ for a discontinuous function $f(x)$ [s:009]. Around $p \approx n^{-1/2}$, their bounds left a gap of $n^{1/4+o(1)} \le \chi_c(G_{n,p}) \le n^{1/2+o(1)}$, leaving the nature of this polynomial jump completely open [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The key bottleneck was that standard concentration inequalities—Janson's inequality for monotone events and McDiarmid's bounded differences inequality—only yield tail bounds of the form $\Pr(X_S \le \delta \mathbb{E} X_S) \le e^{-O(s)}$, which are insufficient for a union bound over all $\binom{n}{s} \le p^{-s}$ vertex sets $S$ [s:033]. The problem arises because there are many mild dependencies between the various "not covered" events, making direct concentration arguments fail [s:033]. Previous work by McDiarmid, Mitsche and Prałat lacked the crucial exponential factor $e^{-np^2}$ that captures the probability an edge is not contained in a triangle, which is the mechanism driving the polynomial jump [s:011][s:020][s:022].

## 3. What Solution Worked
The solution introduces a two-step approximation strategy: first, define a "degree-truncation" parameter $x := 6sp$ and mark only the lexicographically first $x$ edges from each external vertex $w \in [n]\setminus S$ into $S$ [s:034][s:035]. Second, define $X'_S$ as the number of pairs in $S$ that are not "safely covered" (i.e., no external vertex has both marked edges to the pair) [s:035]. Since $X'_S \ge X_S$, proving concentration of $X'_S$ via bounded differences and showing $X'_S$ approximates $X_S$ well together yield concentration of $X_S$ [s:036][s:39]. The main theorem establishes $\chi_c(G_{n,p}) = \tilde{\Theta}\left(\max\left\{\frac{e^{-np^2}np}{\log(np)}, \frac{p^{3/2}n}{\sqrt{\log n}}\right\}\right)$ for $n^{-0.6} \le p \le n^{-0.4}$ [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the "size" parameter $s := C \cdot \max\left\{np, p^{-k/2}(k!k\log(1/p))^{1/(k-1)}\right\} \cdot (1-p^k)^{-n/(k-1)}$, which controls the maximum color class size [s:024].
2. For each $s$-vertex set $S$, count $X_S$ (uncovered $k$-sets) and $Y_S$ (uncovered $k$-cliques), aiming to show $Y_S \ge 1$ whp for all $S$ [s:027][s:028].
3. Introduce degree truncation at $x := 6sp$ and define $X'_S$ counting pairs not "safely covered" by marked edges, ensuring $X'_S \ge X_S$ [s:034][s:035].
4. Prove $X'_S$ concentrates via bounded differences inequality: changing one edge alters $X'_S$ by at most $\binom{x}{k-1}$, yielding $\Pr(X'_S \le (1-\gamma)\mathbb{E}X'_S) \le \exp\left(-\min\left\{\frac{\gamma^2(\mathbb{E}X'_S)^2}{4sn p\binom{x}{k-1}^2}, \frac{\gamma\mathbb{E}X'_S}{4\binom{x}{k-1}}\right\}\right)$ [s:040][s:042].
5. Show $X'_S$ approximates $X_S$ via degree-counting: whp $X_S \ge X'_S - \gamma\mathbb{E}X_S$ for all $S$ [s:037][s:036].
6. Combine to get $X_S \ge \delta\mathbb{E}X_S$ whp for all $S$, then apply Janson's inequality to show $Y_S \ge 1$ [s:039][s:031][s:030].
7. The factor $(1-p^k)^{n/(k-1)} \approx e^{-np^k/(k-1)}$ in the lower bound captures the exponential suppression of uncovered cliques, crucial for the $e^{-np^2}$ transition [s:020][s:011].

## 5. Concrete Walkthrough / Core Equation
Consider a toy case with $n=1000$, $p=0.03$ (so $np=30$, $np^2=0.9$), and $k=2$. The core lower bound formula is $\chi_c \ge \frac{1}{C^2} \cdot \min\left\{\frac{1}{p}, \frac{p^{k/2}n}{(k!k\log(1/p))^{1/(k-1)}}\right\} \cdot (1-p^k)^{n/(k-1)}$ [s:021]. For $k=2$, this simplifies to $\min\left\{\frac{1}{p}, \frac{p\cdot n}{2\log(1/p)}\right\} \cdot (1-p^2)^n$. The factor $(1-p^2)^n \approx e^{-np^2} = e^{-0.9} \approx 0.407$ shows the exponential suppression [d:toy_check].

```python
# [d:toy_check]
import numpy as np
from math import factorial, log

# Toy parameters
n = 1000
p = 0.03
k = 2
C = 3  # constant >= e

# Core lower bound formula from Theorem (eq in s:021)
# min{1/p, p^{k/2} * n / (k! * k * log(1/p))^{1/(k-1)}} * (1-p^k)^{n/(k-1)}
term1 = 1 / p
term2 = (p ** (k / 2) * n) / (factorial(k) * k * log(1 / p)) ** (1 / (k - 1))
exponential_factor = (1 - p ** k) ** (n / (k - 1))

lower_bound = (1 / C ** 2) * min(term1, term2) * exponential_factor

# Verify exponential factor matches e^{-np^2} approximation
np_squared = n * p ** 2
exp_approx = np.exp(-np_squared)
actual_exp = (1 - p ** 2) ** n

# Check they are close (within 5% for small p)
assert abs(actual_exp - exp_approx) / exp_approx < 0.05, \
    f"Exp approx failed: {actual_exp} vs {exp_approx}"

# Verify lower bound is positive and reasonable
assert lower_bound > 0, "Lower bound should be positive"
assert lower_bound < n, "Lower bound should not exceed n"

# Check the transition: for p < n^{-1/2}, exponential factor dominates
p_small = 0.01  # p << n^{-1/2} = 0.0316
exp_small = (1 - p_small ** 2) ** n
assert exp_small > 0.9, "For small p, exponential factor should be close to 1"

# Verify the min picks term2 (the clique-driven term) for these parameters
assert term2 < term1, f"Expected term2={term2:.4f} < term1={term1:.4f}"

print(f"Toy lower bound: {lower_bound:.2f}")
print(f"Exponential factor: {actual_exp:.4f} vs e^(-np^2) = {exp_approx:.4f}")
print(f"term1={term1:.4f}, term2={term2:.4f}, min picks term2")
print("Verification passed!")
```

## 6. Verification & Where It Breaks
The proof requires two key assumptions on $k$ and $p$: first, $n^{-1+\tau} \le p \le (6C)^{-1} \cdot (k^2\log(1/p)np)^{-1/2(k-1)} \cdot (1-p^k)^{n/(k-1)}$; second, $\max\{np^2, p^{-(k-2)/2}\} \cdot (1-p^k)^{n(k-2)/(k-1)} \ge \mathbf{1}_{k\ge 3} k^5\log(1/p)$ [s:021]. The method breaks when $p$ is too large (e.g., $p \gg n^{-1/3}$) because the degree truncation parameter $x = 6sp$ becomes too large for concentration to hold [s:034]. The upper bound theorem requires $(\log n)n^{-2/3} \le p \le n^{-1/3}/\log n$ for part (i) and $\sqrt{(2^{-1}\log n + \log\log n)/n} \le p \le \sqrt{3(\log n)/n}$ for part (ii) [s:023]. Outside these ranges, different techniques or previous work must be combined [s:017][s:015].
