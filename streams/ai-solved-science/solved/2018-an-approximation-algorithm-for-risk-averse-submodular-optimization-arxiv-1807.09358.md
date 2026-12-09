---
schema_version: '2.1'
id: ARXIV-1807.09358
kind: solved_problem
title: An Approximation Algorithm for Risk-averse Submodular Optimization
year: 2018
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 7927a119bb35fdc870b0fba9956d0e126029a6feacd79161452383c9a03f4cc8
one_sentence_insight: A Rockafellar–Uryasev auxiliary function converts risk-averse
  submodular maximization into a tractable grid search over a scalar threshold, restoring
  submodularity for greedy.
the_trick: The Rockafellar–Uryasev auxiliary function H(S, τ) = τ − (1/α)·E[(τ − f(S,y))₊]
  is provably monotone submodular in S for any fixed τ, even though CVaR itself is
  not submodular in S. This unlocks the standard greedy algorithm at each discretized
  τ on a grid over [0, Γ], and the best (S, τ) pair across all grid points yields
  a (1/(1+k_f))-approximation guarantee with a controllable additive error.
counterfactual: Without the auxiliary reformulation, one must directly optimize CVaR
  over discrete sets, which Maehara (2015) proved admits no polynomial-time multiplicative
  approximation under reasonable complexity assumptions. The only prior workaround—selecting
  a distribution over sets rather than a single set—fails when a one-shot decision
  is required.
enabling_conditions:
- f(S, y) is normalized, monotone, and submodular in S for every realization y
- The ground set is constrained by a matroid (greedy subroutine requires matroid structure)
- A known upper bound Γ on the threshold τ is available
- CVaR tail parameter α is not too small (additive error scales as 1/α − 1)
problem_structure:
  objects: A finite ground set X with a matroid constraint, a monotone submodular
    set function f(S, y) parameterized by a random variable y with known distribution,
    and a scalar threshold τ ∈ [0, Γ].
  unknown: The single set S ⊆ X maximizing CVaR_α(f(S, y)) under the matroid constraint,
    approximated via joint optimization over (S, τ).
  constraints: Matroid independence constraint on S; f(S, y) must be normalized, monotone,
    and submodular in S for every y; τ is discretized on a grid with separation Δ
    over [0, Γ].
  objective: Maximize CVaR_α(S) = max_τ H(S, τ), equivalently maximize the auxiliary
    function H(S, τ) jointly over S and τ, achieving a (1/(1+k_f))-approximation with
    additive error.
  regime: Finite discrete ground set with a finite or discretely sampled distribution
    over y; sampling oracle uses n_s = O((1/ε²) log(1/δ)) samples; polynomial-time
    regime in |X|, Γ/Δ, and n_s.
  invariants: Monotonicity and submodularity of f(·, y) in S are preserved for every
    fixed y and hence inherited by H(·, τ) for any fixed τ; the matroid rank constraint
    is maintained throughout greedy selection.
failed_attempts:
- approach: Direct CVaR maximization via greedy on the submodular set function
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: CVaR of a submodular set function is neither submodular nor supermodular
    in S, so the standard greedy algorithm's approximation guarantees do not apply,
    and Maehara (2015) proved no polynomial-time multiplicative approximation exists
    under reasonable complexity assumptions.
  span: s:011
- approach: Portfolio optimization — selecting a distribution over sets (Ohsaka &
    Yoshida, 2017)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This approach sidesteps hardness by outputting a distribution over
    sets rather than a single set, which is inapplicable when a one-shot deterministic
    decision is required, such as sensor placement or vehicle assignment.
  span: s:012
- approach: Continuous submodular extension (Wilder, 2018)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Wilder extended the portfolio approach to continuous submodular functions
    achieving a (1−1/e)-approximation, but this does not directly apply to discrete
    submodular set functions which are the natural objects in combinatorial optimization
    problems.
  span: s:011
operator_interface:
  requires:
  - A set function f(S, y) that is normalized, monotone, and submodular in S for every
    realization y of a random variable y
  - A matroid constraint on the ground set X (independence oracle available)
  - A known finite upper bound Gamma on the scalar auxiliary parameter tau
  - A sampling oracle for y with known or estimable distribution
  produces:
  - A single set S* together with a scalar tau* achieving a (1/(1+k_f))-multiplicative
    approximation of CVaR_alpha(S*) minus additive error terms (discretization gap
    Delta and curvature-dependent tail term)
  - A polynomial-time guarantee O(ceil(Gamma/Delta) * |X|^2 * n_s) where n_s is the
    sampling budget
  conflicts_with:
  - When f(S, y) is not submodular in S for some realizations y, Lemma 1 (submodularity
    of H) fails and the greedy subroutine loses its approximation guarantee
  - When no matroid constraint is present, the greedy subroutine does not achieve
    the (1/(1+k_f)) bound
  - When alpha is very small (thin tail), the additive term Gamma*(1/alpha - 1) dominates
    and the guarantee becomes vacuous
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reformulate a risk-averse objective (CVaR) over a combinatorial
    set function—where the objective is provably not submodular—into a joint optimization
    over the set and an auxiliary scalar parameter, such that for each fixed scalar
    value the objective becomes submodular in the set, enabling a standard greedy
    solver to be applied at each discretized scalar grid point and the best pair selected
    post hoc.

    '
  before_state: 'A monotone submodular set function f(S, y) parameterized by a random
    variable y, to be maximized in expectation of its worst-alpha-tail (CVaR) over
    sets S drawn from a matroid-constrained ground set. The CVaR objective is neither
    submodular nor supermodular in S, so no greedy or local-search guarantee applies.

    '
  obstacle: 'The CVaR of a submodular set function is not itself submodular in S;
    prior negative results (Maehara 2015) rule out any polynomial-time multiplicative
    approximation for direct CVaR maximization under standard complexity assumptions.
    Portfolio/distribution-over-sets relaxations sidestep the hardness but do not
    yield a single set.

    '
  transformation: 'Introduce the Rockafellar–Uryasev auxiliary function H(S, tau)
    = tau - (1/alpha) * E[(tau - f(S,y))_+], which is provably monotone submodular
    in S for any fixed tau (Lemma 1). Discretize tau over [0, Gamma] with grid spacing
    Delta, run the standard greedy algorithm on H(·, tau_i) at each grid point under
    the matroid constraint, collect all candidate (S_i, tau_i) pairs, and return the
    pair maximizing H. This reduces the intractable single-objective problem to a
    family of tractable submodular maximization problems indexed by a scalar parameter.

    '
  invariant_exploited: 'The positive-part penalty (tau - f(S,y))_+ is convex and non-increasing
    in f(S,y); combined with submodularity of f in S, the expectation E[(tau - f(S,y))_+]
    is supermodular in S, so subtracting it from the linear term tau yields a submodular
    H in S. This algebraic identity—convexity of the hinge composed with submodularity
    of the inner function—preserves the diminishing-returns property that greedy exploits.

    '
  cost_paid: '(1) Scalar discretization: the tau-grid introduces an additive error
    Delta, reducible linearly in compute. (2) Curvature-dependent additive term: (k_f/(1+k_f))
    * Gamma * (1/alpha - 1), which blows up for small alpha (thin tail). (3) Sampling
    error: O(1/epsilon^2 * log(1/delta)) samples needed for epsilon-accurate CVaR
    estimation, adding to total error. (4) Requires a known upper bound Gamma on tau;
    overly large Gamma inflates runtime.

    '
  preconditions:
  - f(S, y) must be normalized, monotone, and submodular in S for every realization
    y
  - The feasible sets must form a matroid (independence oracle available)
  - A finite upper bound Gamma on the auxiliary scalar tau must be known or estimable
  - A sampling oracle for y with known or estimable distribution must be available
  failure_modes:
  - If f(S, y) fails to be submodular for even one realization y, Lemma 1 breaks and
    the greedy subroutine loses its (1/(1+k_f)) guarantee
  - Without a matroid constraint, the greedy subroutine does not achieve the stated
    approximation ratio
  - For very small alpha (thin tail), the additive curvature term Gamma*(1/alpha -
    1) dominates, rendering the multiplicative guarantee vacuous
  - If Gamma is set too large relative to Delta, the number of grid points and hence
    runtime scales prohibitively
sources:
- id: ARXIV-1807.09358
  title: An Approximation Algorithm for Risk-averse Submodular Optimization
  url: https://arxiv.org/abs/1807.09358
solves:
- P-an-approximation-algorithm-for-risk-averse-submodular-op
uses:
- rockafellar-uryasev-cvar-reformulation
- greedy-submodular-maximization-under-matroid
- scalar-parameter-discretization-and-grid-search
breaks_obstacle:
- cvar-of-submodular-set-function-not-submodular
- no-polynomial-multiplicative-approximation-for-cvar-submodular
depends_on: []
combines_with:
- W2131681506
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.25
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The paper converts risk-averse submodular maximization into a tractable search over a scalar threshold $\tau$ by using the Rockafellar–Uryasev auxiliary function $H(\mathcal{S}, \tau) = \tau - \frac{1}{\alpha}\mathbb{E}[(\tau - f(\mathcal{S},y))_+]$, which preserves submodularity in $\mathcal{S}$ for any fixed $\tau$ [s:019][s:020].
- **The Trick:** For each discretized $\tau_i$ on a grid over $[0, \Gamma]$, run the standard greedy algorithm on $H(\mathcal{S}, \tau_i)$—which is monotone submodular in $\mathcal{S}$—then pick the best $(\mathcal{S}, \tau)$ pair across all grid points, yielding a $(1/(1+k_f))$-approximation with an additive error term [s:029][s:032][s:037].
- **Counterfactual:** Without the auxiliary function reformulation, one would need to directly optimize CVaR over discrete sets, for which Maehara proved no polynomial-time multiplicative approximation exists under reasonable complexity assumptions [s:011].

## 1. What Was the Problem?
Combinatorial optimization under uncertainty in robotics—sensor placement, task allocation, vehicle assignment—typically maximizes expected utility $\mathbb{E}_y[f(\mathcal{S},y)]$, which ignores tail risk [s:005]. When failures have unrecoverable consequences (e.g., sensor compromise, long waits at intersections), a risk-averse decision-maker should instead maximize Conditional-Value-at-Risk (CVaR), the expectation of the worst $\alpha$-tail outcomes [s:007][s:008]. The problem is: select a single set $\mathcal{S}$ from a matroid-constrained ground set $\mathcal{X}$ to maximize $\text{CVaR}_\alpha(\mathcal{S})$, where $f(\mathcal{S},y)$ is monotone submodular in $\mathcal{S}$ for each realization of random variable $y$ [s:004][s:021]. This is fundamentally harder than expected-utility maximization because CVaR is not submodular in $\mathcal{S}$, and prior negative results ruled out polynomial-time multiplicative approximations for direct CVaR maximization [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Maehara (2015) proved a negative result: there is no polynomial-time multiplicative approximation algorithm for maximizing CVaR of a submodular set function under reasonable computational complexity assumptions [s:011]. Two workaround lines existed but did not solve the single-set problem. Ohsaka and Yoshida (2017) sidestepped the hardness by selecting a *distribution over sets* (portfolio optimization) rather than a single set, which is inapplicable when a one-shot decision is required—such as placing sensors or assigning vehicles [s:011][s:012]. Wilder (2018) extended this to continuous submodular functions, giving a $(1-1/e)$-approximation, but this does not directly apply to discrete submodular set functions [s:011]. The core bottleneck was that CVaR of a submodular set function is neither submodular nor supermodular in $\mathcal{S}$, so standard greedy guarantees do not apply directly [s:011][s:019].

## 3. What Solution Worked
The paper proposes the **Sequential Greedy Algorithm (SGA)**, which decomposes the problem into two layers [s:012][s:029]. First, it uses the auxiliary function $H(\mathcal{S},\tau)$ from Rockafellar–Uryasev, which is provably monotone submodular in $\mathcal{S}$ for any fixed $\tau$ (Lemma 1) [s:020]. This unlocks the standard greedy algorithm for each fixed $\tau$. Second, it discretizes $\tau$ over $[0,\Gamma]$ with separation $\Delta$, runs greedy at each grid point $\tau_i$, collects all candidate pairs $(\mathcal{S}_i^G, \tau_i)$, and returns the pair maximizing $H$ [s:029][s:030][s:032]. The oracle for evaluating $H(\mathcal{S},\tau)$ uses sampling: $n_s = O(\frac{1}{\epsilon^2}\log\frac{1}{\delta})$ samples give CVaR approximation error $<\epsilon$ with probability $\geq 1-\delta$ [s:033]. The final approximation guarantee is $H(\mathcal{S}^G, \tau^G) \geq \frac{1}{1+k_f}(H(\mathcal{S}^*,\tau^*) - \Delta) - \frac{k_f}{1+k_f}\Gamma(\frac{1}{\alpha}-1)$, where $k_f$ is the curvature of $H$ in $\mathcal{S}$ [s:037].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Reformulate CVaR as auxiliary optimization.** Optimizing $\text{CVaR}_\alpha(\mathcal{S})$ over $\mathcal{S}$ is equivalent to jointly optimizing $H(\mathcal{S},\tau) = \tau - \frac{1}{\alpha}\mathbb{E}[(\tau - f(\mathcal{S},y))_+]$ over both $\mathcal{S}$ and $\tau$ [s:019][s:021].
2. **Exploit submodularity of $H$ in $\mathcal{S}$.** Lemma 1 proves that if $f(\mathcal{S},y)$ is normalized, monotone, and submodular in $\mathcal{S}$ for every $y$, then $H(\mathcal{S},\tau)$ inherits monotonicity and submodularity in $\mathcal{S}$ for any fixed $\tau$ [s:020]. This is the key structural property that makes greedy applicable.
3. **Discretize $\tau$ and run greedy at each grid point.** For each $\tau_i = i\Delta$ on $[0,\Gamma]$, the greedy algorithm selects elements one-by-one by maximum marginal gain of $H(\cdot, \tau_i)$ under the matroid constraint, producing $\mathcal{S}_i^G$ [s:030][s:031].
4. **Select the best $(\mathcal{S}, \tau)$ pair.** After scanning all $\lceil\Gamma/\Delta\rceil$ grid points, pick the pair maximizing $H(\mathcal{S}_i^G, \tau_i)$ [s:032].
5. **Prove approximation via two lemmas.** Lemma 4 bounds the $\tau$-discretization loss: $\max_i H(\mathcal{S}_i^*, \tau_i) \geq H(\mathcal{S}^*, \tau^*) - \Delta$ [s:039]. Lemma 5 bounds the greedy-vs-optimal gap for fixed $\tau$: $H(\mathcal{S}_i^G, \tau_i) \geq \frac{1}{1+k_f}H(\mathcal{S}_i^*, \tau_i) - \frac{k_f}{1+k_f}\Gamma(\frac{1}{\alpha}-1)$ [s:041]. Combining these yields the final guarantee in Theorem 1 [s:037][s:042].
6. **Computational cost is polynomial.** Total time is $O(\lceil\frac{\Gamma}{\Delta}\rceil |\mathcal{X}|^2 n_s)$, polynomial in all inputs [s:037].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider a ground set $\mathcal{X} = \{a, b, c\}$ with a uniform matroid (pick at most 2 elements). Let $f(\mathcal{S}, y)$ be a simple submodular function with two possible realizations of $y$: $y_1$ with probability 0.7 and $y_2$ with probability 0.3. Define $f(\{a\}, y_1)=5$, $f(\{a\}, y_2)=1$, $f(\{b\}, y_1)=3$, $f(\{b\}, y_2)=3$, $f(\{c\}, y_1)=4$, $f(\{c\}, y_2)=0$, and $f$ is additive over elements. Set $\alpha=0.5$ (worst 50% tail) and $\Gamma=10$. We verify that the auxiliary function $H(\mathcal{S},\tau)$ is submodular in $\mathcal{S}$ for fixed $\tau$, and that SGA's greedy step picks the correct element.

```python
# [d:toy_check]
import numpy as np

# Ground set elements
elements = ['a', 'b', 'c']

# f(S, y) is additive: f(S,y) = sum of individual values
f_vals = {
    'a': {'y1': 5, 'y2': 1},
    'b': {'y1': 3, 'y2': 3},
    'c': {'y1': 4, 'y2': 0},
}
probs = {'y1': 0.7, 'y2': 0.3}
alpha = 0.5

def f(S, y):
    return sum(f_vals[e][y] for e in S)

def H(S, tau):
    """Auxiliary function H(S, tau) = tau - (1/alpha) * E[(tau - f(S,y))_+]"""
    penalty = sum(p * max(0, tau - f(S, y)) for y, p in probs.items())
    return tau - (1.0 / alpha) * penalty

# Verify submodularity of H for fixed tau=4:
# For all S subset T subset X and element g not in T:
# H(T ∪ {g}, tau) - H(T, tau) <= H(S ∪ {g}, tau) - H(S, tau)
tau = 4.0
submodular_ok = True
all_sets = []
for r in range(len(elements) + 1):
    from itertools import combinations
    for combo in combinations(elements, r):
        all_sets.append(set(combo))

for S in all_sets:
    for T in all_sets:
        if not S.issubset(T):
            continue
        for g in elements:
            if g in T:
                continue
            marginal_S = H(S | {g}, tau) - H(S, tau)
            marginal_T = H(T | {g}, tau) - H(T, tau)
            if marginal_T > marginal_S + 1e-9:
                submodular_ok = False

assert submodular_ok, "H should be submodular in S for fixed tau"

# Verify greedy picks 'a' first (highest marginal gain of H at tau=4)
marginals = {}
for e in elements:
    marginals[e] = H({e}, tau) - H(set(), tau)
best_first = max(marginals, key=marginals.get)
assert best_first == 'a', f"Greedy should pick 'a' first, got '{best_first}'"

# Verify the core relation: H(S, tau) for S={a} at tau=4
# f({a},y1)=5, f({a},y2)=1
# E[(4-5)_+] = 0.7*0 + 0.3*3 = 0.9
# H = 4 - (1/0.5)*0.9 = 4 - 1.8 = 2.2
H_a_tau4 = H({'a'}, 4.0)
assert abs(H_a_tau4 - 2.2) < 1e-9, f"H({{'a'}}, 4) should be 2.2, got {H_a_tau4}"

print("All checks passed.")
```

## 6. Verification & Where It Breaks
The approximation guarantee has two error sources: the $\tau$-discretization gap $\Delta$ (reducible by shrinking $\Delta$ at the cost of more computation) and an additive term $\frac{k_f}{1+k_f}\Gamma(\frac{1}{\alpha}-1)$ that depends on the curvature $k_f$ and the upper bound $\Gamma$ [s:037]. When $\alpha$ is small (very risk-averse, focusing on a thin tail), the additive term $\frac{1}{\alpha}-1$ blows up, degrading the guarantee significantly [s:037]. The algorithm requires a known upper bound $\Gamma$ on $\tau$; if $\Gamma$ is set too large, computation scales linearly with $\Gamma/\Delta$ [s:030][s:037]. The sampling oracle introduces a probabilistic error: with $n_s = O(\frac{1}{\epsilon^2}\log\frac{1}{\delta})$ samples, the CVaR estimate is within $\epsilon$ with probability $1-\delta$, but this adds to the total approximation error [s:033]. The matroid constraint is essential—without it, the greedy subroutine loses its $(1/(1+k_f))$ guarantee [s:031][s:041]. The approach assumes $f(\mathcal{S},y)$ is monotone submodular in $\mathcal{S}$ for every realization $y$; if this fails for some $y$, Lemma 1 (submodularity of $H$) no longer holds and the greedy guarantee breaks [s:004][s:020].
