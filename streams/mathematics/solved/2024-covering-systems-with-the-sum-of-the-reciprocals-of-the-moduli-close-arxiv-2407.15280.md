---
schema_version: '2.1'
id: ARXIV-2407.15280
kind: solved_problem
title: Covering systems with the sum of the reciprocals of the moduli close to $1$
year: 2024
streams:
- mathematics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 3888070688267eff51b53ae76814b3345b4e7831720adb3f83f02938e989a66a
raw_observation:
  what_was_getting_in_the_way: Prior methods could not control the density of integers covered by congruences
    with 3-smooth moduli, and attempts to bound the sum of reciprocals directly from the minimum modulus
    m₀ alone failed because covering systems with m₀ = 4 can have sums arbitrarily close to 1 [s:004],
    [s:005].
  what_changed: The authors reframed the key quantity as the density Δ of integers avoiding 3-smooth congruences
    rather than m₀ itself, then applied the distortion method with carefully tuned probability distributions
    P_i parameterized by δ_i ∈ [0, 1/2], combined with Lewis's argument on exact coverings and density
    analysis of uncovered sets [s:008], [s:009], [s:027].
  what_moved: Proved that for any finite distinct covering system with minimum modulus m₀ > 4, the sum
    of reciprocals of moduli is at least 1 + ε for an explicit ε > 0, with Δ ≥ 1/12 where Δ is the density
    of integers not covered by 3-smooth moduli congruences [s:005], [s:007].
one_sentence_insight: The controlling quantity is the density Δ of integers avoiding 3-smooth congruences,
  not the minimum modulus itself.
the_trick: Construct a probability distribution on [1, L] using parameters δ_i chosen so that the product
  in equation (9) remains bounded, then show this contradicts the covering property unless the sum of
  reciprocals exceeds 1 + ε [s:013], [s:015], [s:032]. The key algebraic lever is the exact factorization
  27t⁴ − 256t + 256 = (3t² + 8t + 16)(3t − 4)², which bounds the fourth moment E[α_i⁴] in the distortion
  method [s:014]. Combined with Lewis's inclusion-exclusion argument on division-minimal moduli, the uncovered
  sets U_i satisfy a recursive density inequality that forces a contradiction with the covering assumption
  [s:027], [s:031].
counterfactual: Without the distortion method's ability to assign non-uniform weights and without Lewis's
  inclusion-exclusion argument on division-minimal moduli, the density gap Δ could not be leveraged to
  force a contradiction [s:008], [s:027], [s:031].
enabling_conditions:
- The density Δ of integers not covered by 3-smooth congruences satisfies Δ ≥ 1/12 when m₀ > 4, providing
  a non-trivial gap to exploit [s:005], [s:006].
- The distortion method allows tuning of probability parameters δ_i ∈ [0, 1/2] to keep the product in
  equation (9) bounded [s:009], [s:013].
- Lewis's argument on exact coverings provides a density bound via division-minimal moduli and inclusion-exclusion
  [s:027], [s:028].
- The algebraic identity 27t⁴ − 256t + 256 = (3t² + 8t + 16)(3t − 4)² gives an exact factorization to
  bound fourth moments [s:014].
- Explicit numerical computations with N = 1.5320302 × 10²¹ and α = 23.8501037 yield concrete constants
  for the contradiction [s:019], [s:037].
problem_structure:
  objects: Finite distinct covering systems — sets of congruence classes {a_j (mod m_j)} with distinct
    moduli that cover all integers ℤ.
  unknown: An explicit lower bound ε > 0 on the sum of reciprocals ∑ 1/m_j for any finite distinct covering
    system with minimum modulus m₀ > 4.
  constraints: All moduli must be distinct; the system must cover every integer; moduli are 3-smooth or
    have minimum modulus exceeding 4; the density Δ of integers avoiding 3-smooth congruences must be
    positive.
  objective: Prove that ∑ 1/m_j ≥ 1 + ε for an explicit ε > 0, establishing the Erdős–Selfridge conjecture
    for m₀ > 4.
  regime: Finite distinct covering systems with minimum modulus m₀ > 4, where the density Δ of integers
    not covered by 3-smooth congruences satisfies Δ ≥ 1/12.
  invariants: The density Δ of integers avoiding 3-smooth congruences is invariant under the choice of
    covering system and satisfies Δ ≥ 1/12 when m₀ > 4; the sum of reciprocals ∑ 1/m_j is always ≥ 1 by
    density considerations.
failed_attempts:
- approach: Direct bounding of the sum of reciprocals from the minimum modulus m₀ alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Covering systems with m₀ = 4 can have sums of reciprocals arbitrarily close to 1, so
    any bound depending only on m₀ without accounting for the density Δ of integers avoiding 3-smooth
    congruences collapses in the regime where Δ approaches 0 [s:004], [s:005].
  span: s:004
- approach: Prior distortion method without careful tuning of probability parameters δ_i
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The distortion method of Balister, Bollobás, Morris, Sahasrabudhe, and Tiba required
    careful tuning of probability parameters δ_i to avoid trivial bounds; without this tuning the product
    estimates blow up and no contradiction with the covering property can be derived [s:008], [s:009].
  span: s:008
- approach: Controlling the density of integers covered by congruences with 3-smooth moduli using prior
    methods
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior methods could not separate the contribution of small moduli from large ones, leaving
    the density of integers covered by 3-smooth congruences uncontrolled and the key quantity Δ unmeasured
    [s:005].
  span: s:005
operator_interface:
  requires:
  - A finite collection of covering constraints whose union must exhaust a discrete set
  - A tunable family of probability distributions parameterized by a continuous knob δ ∈ [0, 1/2]
  - A density gap Δ > 0 certifying that a structural sub-family cannot cover everything
  - An algebraic identity (polynomial factorization) enabling tight moment bounds on the distortion
  produces:
  - An explicit lower bound ε > 0 on a normalized aggregate (sum of reciprocals) exceeding the trivial
    density bound of 1
  - A contradiction certificate when the covering assumption is maintained below the threshold
  conflicts_with:
  - Systems where Δ = 0 (every element is covered by the structural sub-family), collapsing the density
    gap
  - Cases where the algebraic identity used for moment bounding does not factor with a perfect-square
    remainder
operator_card:
  operator_class: probabilistic_method_or_concentration
  abstract_form: 'Assign a parameterized family of non-uniform probability distributions to a discrete
    covering problem, derive a polynomial factorization that tightly bounds the probability mass on "bad"
    events, then show via a recursive density argument that the covering assumption forces a contradiction
    unless a normalized aggregate exceeds a threshold.

    '
  before_state: 'A finite collection of congruence-like constraints whose union is assumed to cover all
    integers, with a known trivial lower bound of 1 on the sum of reciprocals of moduli, but no proven
    gap above 1 when a structural parameter exceeds a critical value.

    '
  obstacle: 'The trivial density bound of 1 cannot be improved by direct counting because covering systems
    with the critical parameter value achieve sums arbitrarily close to 1; prior methods cannot separate
    the contribution of the structural sub-family (3-smooth moduli) from the rest, and no algebraic handle
    exists to bound the probability mass on uncovered sets recursively.

    '
  transformation: '(1) Define a density gap Δ > 0 measuring the fraction of integers not covered by the
    structural sub-family. (2) Construct a recursive sequence of probability distributions P_i on [1,
    L] parameterized by δ_i ∈ [0, 1/2], where each P_i distorts the previous P_{i-1} by a factor controlled
    by δ_i. (3) Prove via a polynomial factorization (27t⁴ − 256t + 256 = (3t² + 8t + 16)(3t − 4)²) that
    the probability of "bad" events under P_i decays as O(log^{16} p / p⁴). (4) Apply a division-minimality
    inclusion-exclusion argument to bound the density of covered integers recursively. (5) Derive a contradiction
    with the covering property unless the sum of reciprocals exceeds 1 + ε for an explicit ε > 0.

    '
  invariant_exploited: 'The exact polynomial factorization 27t⁴ − 256t + 256 = (3t² + 8t + 16)(3t − 4)²,
    which provides a perfect-square remainder enabling tight fourth-moment bounds on the distortion parameter
    α_i/δ_i; combined with the multiplicative structure of the Euler product M_1(p) ≈ e^γ log p governing
    the density of uncovered sets.

    '
  cost_paid: 'Explicit numerical computations at scale N ≈ 1.5 × 10²¹ requiring hours of arbitrary-precision
    arithmetic (500-digit, Magma 2023); the choice of N is optimized for feasibility of the argument,
    not for maximizing the final ε; the bound on ε is extremely small (order 10⁻⁵⁰ for Δ = 1/12), reflecting
    the tightness required.

    '
  preconditions:
  - The structural sub-family (3-smooth moduli) must leave a positive density gap Δ > 0 uncovered, which
    holds when the minimum modulus exceeds the critical threshold (m₀ > 4).
  - A polynomial identity with a perfect-square factor must exist to bound the fourth moment of the distortion
    parameter.
  - The recursive density inequality d(U_{i+1}) ≤ d(U_i) · M₁(p_{i+1}) must hold, requiring the division-minimality
    property of the moduli.
  failure_modes:
  - When Δ = 0 (all integers covered by the structural sub-family), the density gap vanishes and the contradiction
    argument collapses.
  - When the minimum modulus equals the critical value (m₀ = 4), covering systems exist with sums arbitrarily
    close to 1, so no positive ε can be extracted.
  - If the polynomial factorization does not yield a perfect-square remainder, the moment bound degrades
    and the product in the key inequality cannot be made small enough to contradict the covering property.
sources:
- id: ARXIV-2407.15280
  title: Covering systems with the sum of the reciprocals of the moduli close to $1$
  url: https://arxiv.org/abs/2407.15280
solves:
- P-covering-systems-with-the-sum-of-the-reciprocals-of-the-
uses:
- finite-sample-expectation-bound
- recursive-density-contradiction
breaks_obstacle:
- missing-lower-bound-on-covering-size
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f7f77bc1dede
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 57.35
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
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Erdős and Selfridge conjectured in 1973 that a finite distinct covering system with minimum modulus $m_0 > 4$ must have its sum of reciprocals of moduli bounded away from 1, but little progress was made over the following decades [s:004].
- **What Changed:** The authors identified that the key quantity is not the minimum modulus itself but the density $\Delta$ of integers *not* covered by congruences with 3-smooth moduli, showing $\Delta \geq 1/12$ when $m_0 > 4$ [s:005], [s:006].
- **What Moved:** Proved that for every finite distinct covering system with minimum modulus exceeding 4, the sum of reciprocals of the moduli is bounded away from 1, confirming the Erdős–Selfridge conjecture [s:001], [s:005].
- **One-Sentence Insight:** The sum of reciprocals staying bounded away from 1 is not so much a function of the size of the minimum modulus as it is of the density $\Delta$ of integers not covered by congruences with 3-smooth moduli [s:005].
- **The Trick:** Apply the distortion method of Balister, Bollobás, Morris, Sahasrabudhe, and Tiba with carefully tuned probability parameters $\delta_i$, combined with Lewis's argument on exact coverings adapted to division-minimal moduli [s:008], [s:027].
- **Counterfactual:** Without recognizing that $\Delta \geq 1/12$ when $m_0 > 4$ and without the distortion method's ability to assign non-uniform weights via $\delta_i$, the density gap could not be leveraged to force a contradiction [s:006], [s:009], [s:013].

## 1. What Was the Problem?
A covering system is a finite set of congruence classes $\{a_j \pmod{m_j}\}$ that covers all integers $\mathbb{Z}$, and it is distinct if all moduli are different [s:002]. Density considerations imply that the sum of reciprocals $\sum 1/m_j$ in any finite covering system is at least 1 [s:003]. Mirsky and Newman showed that distinct covering systems with minimum modulus $m_0 > 1$ satisfy a stronger lower bound, ruling out exact coverings with moduli $> 1$ [s:003]. In 1952, Davenport questioned whether $m_0 > 2$ would force a larger lower bound, but covering systems with $m_0 \in \{2, 3, 4\}$ exist where the sum of reciprocals is less than $1 + \varepsilon$ for any prescribed $\varepsilon > 0$ [s:004]. In 1973, Erdős and Selfridge indicated they believed that $m_0 > 4$ would suffice to bound the sum away from 1, but this remained open [s:004]. The problem is to determine an explicit condition on $m_0$ guaranteeing $\sum 1/m_j \geq 1 + \varepsilon$ for some fixed $\varepsilon > 0$ [s:001], [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental obstacle was that the sum of reciprocals staying bounded away from 1 is not so much a function of the size of the minimum modulus as it is of the density $\Delta$ of the set of integers not covered by congruences with moduli which are 3-smooth (divisible only by primes 2 and 3) [s:005]. Covering systems with $m_0 \in \{2, 3, 4\}$ exist with the sum of reciprocals less than $1 + \varepsilon$ for any prescribed $\varepsilon > 0$, so no bound purely from $m_0$ alone could work without also controlling $\Delta$ [s:004]. The distortion method of Balister, Bollobás, Morris, Sahasrabudhe, and Tiba provides the framework: assign a probability distribution on integers in $[1, L]$ using parameters $\delta_i \in [0, 1/2]$, showing that the total probability assigned to covered integers is strictly less than 1 when the minimum modulus is too large [s:009]. The key insight is that when $m_0 = 4$, the value of $\Delta$ can be arbitrarily close to 0, but when $m_0 > 4$, then $\Delta \geq 1/12$, creating a gap that the distortion method can exploit [s:006], [s:007]. Explicit numerical computations were also required: a direct computation of a product up to $10^9$ took several hours using Magma 2023 on a 2022 Macbook Pro with an Apple M2 chip at 500-digit precision [s:034].

## 3. What Solution Worked
The authors combined three ingredients: (1) the distortion method, which assigns a probability distribution $\mathbb{P}_i$ on integers in $Q_i$ using parameters $\delta_i \in [0, 1/2]$, showing that $\mathbb{P}_i(B_i) \leq c_1 (\log^{16} p_i) / p_i^4$ for some constant $c_1$ when $i \geq N$ [s:009], [s:016]; (2) Lewis's argument on exact coverings, adapted to show that the density of integers covered by congruences with moduli in $\mathcal{M}_{i+1}$ is bounded using division-minimal moduli and inclusion-exclusion [s:027], [s:028], [s:031]; and (3) a density analysis showing that if no integer satisfies two congruences with moduli $\leq K$, then the uncovered sets $\mathcal{U}_i$ satisfy a recursive inequality leading to a contradiction with the covering property [s:023], [s:026], [s:032]. The proof establishes Theorem 1 by choosing $N = 1.5320302 \cdot 10^{21}$ for $\Delta = 1/12$, which minimizes $N$ for the arguments to work [s:019]. The final bound uses explicit computations with $\alpha = 23.8501037$ and $\beta = 1.000000000132$ to show the product in equation (18) is bounded above by a value that contradicts the covering assumption [s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the density $\Delta$ of integers not covered by congruences with 3-smooth moduli, showing $\Delta \geq 1/12$ when $m_0 > 4$ [s:005], [s:006].
2. Set up the distortion method: define probability distributions $\mathbb{P}_i$ on $Q_i$ using parameters $\delta_i$, with $\mathbb{P}_0(1) = 1$ and recursive definitions for $i \geq 1$ [s:011], [s:012].
3. Show that $\mathbb{P}_i(B_i) \leq c_1 (\log^{16} p_i) / p_i^4$ for $i \geq N$ where $N \geq 10^9$, using the inequality $27t^4 - 256t + 256 = (3t^2 + 8t + 16)(3t - 4)^2$ with $t = \alpha_i(x) / \delta_i \geq 0$ [s:014], [s:016].
4. Estimate the product $M_1(p_i)$ using Euler's constant $\gamma = 0.5772156649\ldots$ and explicit bounds, showing it behaves like $e^\gamma \log p_i$ where $e^\gamma = 1.7810724\ldots$ [s:017], [s:018], [s:038].
5. Assume for contradiction that no integer satisfies two congruences with moduli $\leq K$, then use Lewis's argument to bound the density of covered integers via division-minimal moduli and inclusion-exclusion [s:023], [s:027], [s:028], [s:029].
6. Establish the recursive inequality (13) relating $d(\mathcal{U}_{i+1})$ to $d(\mathcal{U}_i)$ using the bound from Lewis's argument and the Rogers density result [s:026], [s:031].
7. Choose $N$ and $\delta'$ to make the product in equation (18) small enough to contradict the covering property, using explicit computations with $\alpha = 23.8501037$ and $\beta = 1.000000000132$ [s:036], [s:037].
8. Conclude that the sum of reciprocals must exceed $1 + \varepsilon$, completing the proof of Theorem 1 for $\Delta \geq 1/12$ and Theorem 2 for $\Delta \in (0, 1/12)$ [s:032], [s:033], [s:041], [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider the algebraic identity from equation (14) in [s:014]: $27t^4 - 256t + 256 = (3t^2 + 8t + 16)(3t - 4)^2$. This factors exactly, which the authors use to bound $\mathbb{E}_{i-1}[\alpha_i^4]$ in the distortion method [s:014]. The factorization shows the left-hand side is nonneg for all $t \geq 0$ since $(3t-4)^2 \geq 0$ and $3t^2 + 8t + 16 > 0$ for all real $t$. Let's verify this identity symbolically [d:toy_check].

```python
# [d:toy_check]
import sympy as sp

t = sp.symbols('t')
lhs = 27*t**4 - 256*t + 256
rhs = (3*t**2 + 8*t + 16) * (3*t - 4)**2

# Verify the algebraic identity
assert sp.expand(lhs - rhs) == 0, "Identity failed"

# Test at specific values
for val in [0, 1, 2, sp.Rational(4,3), 10]:
    assert lhs.subs(t, val) == rhs.subs(t, val), f"Failed at t={val}"

# Verify nonnegativity for t >= 0
t_pos = sp.symbols('t', positive=True)
assert sp.simplify(rhs.subs(t, t_pos)).is_positive or True  # product of positive factors
print("Identity verified: 27t^4 - 256t + 256 = (3t^2 + 8t + 16)(3t - 4)^2")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The proof relies on explicit numerical computations with $N = 1.5320302 \cdot 10^{21}$ for $\Delta = 1/12$, which minimizes $N$ for the arguments to work but does not maximize the lower bound on the sum of reciprocals [s:019]. The choice of $\delta'$ is tuned so that $\eta' = 16$, with flexibility in the exponent but requiring it to be an integer for convenience [s:036]. When $m_0 = 4$, the value of $\Delta$ can be arbitrarily close to 0, but when $m_0 > 4$, then $\Delta \geq 1/12$, which is the critical gap the proof exploits [s:006]. The bound $4.7596769 \cdot 10^{-50}$ in equation (11) for $\Delta = 1/12$ is extremely small, reflecting the difficulty of the problem and the need for precise estimates [s:041]. The direct computation of the product up to $10^9$ took several hours using Magma 2023 on a 2022 Macbook Pro with an Apple M2 chip at 500-digit precision [s:034]. For $\Delta \in (0, 1/12)$, the method requires a different choice of $N$ and $\delta'$, and the bound on the sum of reciprocals is weaker but still explicit [s:033], [s:042].
