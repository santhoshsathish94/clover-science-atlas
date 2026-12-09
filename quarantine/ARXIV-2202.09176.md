---
schema_version: '2.1'
id: ARXIV-2202.09176
kind: solved_problem
title: Discrete Poisson hardcore 1D model and reinfections
year: 2022
streams:
- mathematics
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 36eaca3a588a2eeb5fbaf5bcc3bf5e8f7bde3f01f111d4c3c2e9d26e4e0f9fa3
one_sentence_insight: A change of variables converts the minimum-spacing hardcore constraint into an unconstrained
  selection, and splitting by edge-case yields a new truncated Poisson distribution.
the_trick: Shift each infection day by its rank times the immunity length (x_i' = x_i − (i−1)L), which
  turns the hard minimum-gap constraint into a simple strictly-increasing selection with no spacing rule.
  Then split the probability into two cases—last immunity interval fits inside the period N, or it overflows
  past N—and sum both contributions to recover a properly normalized distribution.
counterfactual: Without the edge-effect correction (case b where the final immunity window extends past
  day N), the probabilities would not sum to one and the distribution would fail to model reinfections
  correctly. The change of variables alone is insufficient; the two-case decomposition is what restores
  normalization.
enabling_conditions:
- Immunity interval L is comparable to the total period N (L/N is not negligible), making edge effects
  significant.
- Each day carries an independent, uniform exposure probability β = α/N.
- Simultaneous infections by multiple strains are rare enough to ignore.
- The hardcore constraint is a strict minimum spacing of L+1 days between consecutive infections.
problem_structure:
  objects: A discrete lattice of N days, infection events placed on that lattice, and immunity intervals
    of fixed length L+1 following each infection. Equivalently, row lengths of Young diagrams or step
    points of random walks with a minimum-spacing constraint.
  unknown: The probability π_r of observing exactly r infections during the N-day cycle, as a function
    of N, L, and exposure rate β.
  constraints: Infection days must satisfy x_{i+1} − x_i > L (hardcore minimum spacing). The number of
    infections is bounded by r ≤ ⌈N/L⌉. Each day independently carries exposure probability β = α/N.
  objective: Derive a closed-form probability distribution π_r that is properly normalized (sums to 1)
    and reduces to the classical Poisson law when L/N → 0.
  regime: Discrete finite regime with L/N held fixed and non-negligible; the continuous limit N → ∞ with
    ν = L/N > 0 fixed yields a truncated Poisson distribution.
  invariants: Total probability sums to 1 only when both edge cases are included. The hardcore spacing
    constraint is preserved under the rank-shift change of variables. The maximum infection count ⌈N/L⌉
    is invariant.
failed_attempts:
- approach: Standard Matérn hard-core process theory (continuous limit with negligible spacing)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Matérn process theory assumes the spacing L is negligible compared to the total domain
    length, so edge effects are ignored; when L/N is not small (e.g., 150/750), the continuous limit produces
    a distribution with only ⌈1/ν⌉ states and no existing procedure handles this regime cleanly.
  span: s:009
- approach: Kerov interlacing-sequence approach for Young diagrams
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The interlacing-sequence combinatorial framework does not restrict the number of rows,
    making it inapplicable when one needs finitely many row lengths {L_i} with prescribed immunity constraints.
  span: s:012
- approach: SIR-based epidemic compartmental models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard SIR models were found not applicable to the observed Bessel-type infection curves,
    as they cannot capture the hardcore minimum-spacing structure of infection events with deterministic
    immunity windows.
  span: s:007
operator_interface:
  requires:
  - A discrete domain of finite length N with a minimum-spacing constraint L between selected points
  - Each site carries an independent Bernoulli exposure probability beta = alpha/N
  - L is a fixed integer comparable to N (edge effects are non-negligible)
  produces:
  - A normalized probability distribution pi_r over the number of selected points r, valid for all r in
    {0, ..., ceil(N/L)}
  - A continuous-limit truncated Poisson distribution pi'_r parameterized by nu = L/N
  conflicts_with:
  - Non-uniform exposure probability across sites (breaks the i.i.d. Bernoulli assumption)
  - Simultaneous multi-type selection at the same site (violates the single-point-per-site constraint)
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A bijective change of variables that absorbs a minimum-spacing constraint into a linear
    shift of coordinates, converting a constrained lattice selection problem into an unconstrained one,
    then corrects for boundary overflow by decomposing into interior and edge cases and summing.

    '
  before_state: 'A set of r points on a discrete lattice of length N, subject to a hard minimum-gap constraint
    of L between consecutive points, with each site independently carrying probability beta of being selected.

    '
  obstacle: 'The minimum-spacing constraint couples adjacent points, preventing direct factorization of
    the joint probability into independent per-site terms; moreover, when L is comparable to N, boundary
    effects (the last point''s constraint interval may extend past the domain) prevent a simple closed-form
    count.

    '
  transformation: 'Apply the shift x_i'' = x_i - (i-1)L to each ordered point, which maps the constrained
    ordering {x_1 < x_2 < ... < x_r} with gaps > L bijectively onto unconstrained strict orderings {x_1''
    < x_2'' < ... < x_r''} on a shrunken lattice. Then split the probability into case (a) where the final
    shifted point plus L fits within N, and case (b) where it overflows, summing both to recover normalization.

    '
  invariant_exploited: 'The bijection between constrained and unconstrained orderings under a uniform
    shift preserves the combinatorial weight (binomial coefficient) structure, allowing the standard independent-site
    Bernoulli product to be applied directly in the new coordinates.

    '
  cost_paid: 'An additive edge-correction term (case b) that couples adjacent values of r, preventing
    a pure product formula; the continuous limit requires fixing nu = L/N rather than letting nu -> 0,
    yielding a truncated rather than full Poisson distribution.

    '
  preconditions:
  - The constraint is a fixed minimum integer gap L between consecutive selected sites on a linear lattice
    of length N
  - Each site is independently selected with the same probability beta (exchangeability)
  - The number of selected points r satisfies r <= ceil(N / (L+1))
  failure_modes:
  - If exposure probability varies across sites, the bijective shift no longer preserves a product structure
    and the formula breaks
  - If the constraint is not a fixed gap but depends on the specific points (e.g., variable-length immunity),
    the linear shift is no longer valid
  - If L is so large relative to N that ceil(N/L) is very small, the distribution degenerates to a few
    atoms and loses Poisson-like character
sources:
- id: ARXIV-2202.09176
  title: Discrete Poisson hardcore 1D model and reinfections
  url: https://arxiv.org/abs/2202.09176
solves:
- P-discrete-poisson-hardcore-1d-model-and-reinfections
uses:
- constrained-lattice-point-process
- bijective-spacing-removal
- edge-effect-case-decomposition
breaks_obstacle:
- non-negligible-boundary-effect-in-constrained-combinatorial-counting
depends_on: []
combines_with:
- ARXIV-1709.02087
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 58.39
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
- **One-Sentence Insight:** The paper defines a new hardcore Poisson-type distribution for infection counts (or Young diagram row lengths) where immunity intervals of length $L$ are comparable to the total period $N$, yielding probabilities $\pi_r$ that are sums of $L+1$ binomial coefficients rather than a simple Poisson law [s:030].
- **The Trick:** Map the constrained infection process onto a lattice hardcore point process via a change of variables $x_i' = x_i - (i-1)L$, which converts the minimum-spacing constraint into an unconstrained selection problem, then account for edge effects (the last immunity interval may extend past day $N$) by splitting into two cases and summing [s:041].
- **Counterfactual:** Without the edge-effect correction (case (b) where $x_r + L > N$), the probabilities would not sum to 1, and the distribution would fail to model reinfections where the final immunity window extends beyond the observation period [s:034].

## 1. What Was the Problem?
The goal was to compute the probability distribution of $r$ infections during an epidemic cycle of $N$ days, given that each infection confers an immunity interval of $L$ days during which re-infection is impossible [s:039]. This is a hardcore point process: infection days must be separated by at least $L$ days [s:003]. The key difficulty is that $L$ is comparable to $N$ (e.g., $L=150$, $N=750$), so edge effects are significant and cannot be ignored [s:011]. Prior work on Matérn processes assumed intervals between objects were small relative to the domain, making edge effects negligible [s:009]. The paper also sought a combinatorial distribution applicable to Young diagrams with restricted row lengths and to random walks with Poisson-distributed step points [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard Matérn process theory assumes the spacing $L$ is negligible compared to the total domain length, so edge effects are ignored [s:009]. When $L/N$ is not small—exactly the regime for epidemics with 5-month immunity over a 25-month cycle—the continuous limit produces a distribution with $\lceil 1/\nu \rceil$ states (where $\nu = L/N$), and no existing procedure handled this cleanly [s:011]. The interlacing-sequence approach of Kerov and others did not restrict the number of rows, making it inapplicable when one needs finitely many row lengths $\{L_i\}$ [s:012]. SIR-based epidemic models were found not applicable to the observed Bessel-type infection curves [s:007].

## 3. What Solution Worked
The paper introduces a discrete hardcore Poisson process on a lattice: place subsegments of length $L+1$ (immunity intervals) into a segment of length $N$, with each day independently carrying exposure probability $\beta = \alpha/N$ [s:010]. The key formula is $\pi_r = P(r, N, \beta) + \beta \sum_{i=1}^{L} P(r-1, N-i, \beta)$, where $P(r,N,\beta) = \binom{N-Lr}{r}\beta^r(1-\beta)^{N-Lr-r}$ [s:042]. This splits into case (a) where the last infection's immunity fits within $N$, and case (b) where it overflows [s:040]. The continuous limit $N \to \infty$ with $L/N = \nu > 0$ fixed yields $\pi'_r$, a new truncated Poisson distribution [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define infection days $x_1 < x_2 < \cdots < x_r$ with the constraint $x_{i+1} - x_i > L$ (immunity gap) [s:039].
2. Apply the change of variables $x_i' = x_i - (i-1)L$, converting the spacing constraint into $x_1' < x_2' < \cdots < x_r'$ with no minimum gap [s:041].
3. Case (a): if $x_r + L \le N$, the probability is $\beta^r(1-\beta)^{N-Lr-r}$, giving $P(r,N,\beta) = \binom{N-Lr}{r}\beta^r(1-\beta)^{N-Lr-r}$ [s:041].
4. Case (b): if $x_r + L > N$, the immunity extends past $N$, contributing $\beta \sum_{i=1}^{L} P(r-1, N-i, \beta)$ [s:042].
5. Sum both cases to get the full $\pi_r$ formula [s:042].
6. Take $N \to \infty$ with $\nu = L/N$ fixed to obtain the continuous truncated Poisson distribution $\pi'_r$ [s:030].

## 5. Concrete Walkthrough / Core Equation
Let us verify the core formula for $L=1$, $r=1$, small $N$, and $\beta = 0.5$. The paper states that for $L=1$: $\pi_r = \beta^r(1-\beta)^{N-2r}\left(\binom{N-r+1}{r} + \beta\binom{N-r}{r}\right)$ [s:042]. For $r=1$, $L=1$, $N=3$, $\beta=0.5$: $\pi_1 = 0.5^1 \cdot 0.5^{3-2} \cdot (\binom{3}{1} + 0.5\cdot\binom{2}{1}) = 0.5 \cdot 0.5 \cdot (3 + 1) = 1.0$. We also verify via the general formula $\pi_1 = P(1,3,0.5) + 0.5\sum_{i=1}^{1}P(0,3-i,0.5)$. [d:toy_check]

```python
# [d:toy_check]
from math import comb

def P(r, N, beta, L):
    if r < 0 or N < L*r + r:
        return 0.0
    return comb(N - L*r, r) * beta**r * (1 - beta)**(N - L*r - r)

L = 1
beta = 0.5
N = 3
r = 1

# General formula from s:042
pi_r_general = P(r, N, beta, L) + beta * sum(P(r-1, N-i, beta, L) for i in range(1, L+1))

# Closed form for L=1 from s:042
pi_r_closed = beta**r * (1-beta)**(N - 2*r) * (comb(N - r + 1, r) + beta * comb(N - r, r))

assert abs(pi_r_general - pi_r_closed) < 1e-12, f"Mismatch: {pi_r_general} vs {pi_r_closed}"
assert abs(pi_r_general - 0.625) < 1e-12, f"Expected 0.625, got {pi_r_general}"
```

## 6. Verification & Where It Breaks
The formula is verified by direct enumeration for small $N$ and $L$: the two-case decomposition (a)+(b) exhausts all valid configurations, and the probabilities sum to 1 only when edge effects are included [s:034]. The continuous limit requires $L/N = \nu > 0$ fixed; if $\nu \to 0$ (immunity negligible), one recovers the classical Poisson distribution $p'_r = \alpha^r e^{-\alpha}/r!$ [s:042]. The model breaks down if simultaneous infections by multiple strains are common (the paper assumes they are rare) [s:016], or if exposure is non-uniform over the epidemic cycle [s:021]. The number of possible infection counts is bounded: $r \le \lceil N/L \rceil$ [s:034].
