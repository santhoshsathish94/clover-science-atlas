---
schema_version: '2.1'
id: ARXIV-1912.06831
kind: solved_problem
title: Periodic attractor in the discrete time best-response dynamics of the Rock-Paper-Scissors
  game
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d5af1d567d1ec5935e453f974ae07b7a9fe433e499d39218532a3ec58f629307
one_sentence_insight: The discrete-time best-response dynamics of Rock-Paper-Scissors
  always converges to a finite periodic orbit whose period is a multiple of three,
  for any positive payoffs and any step size.
the_trick: 'Exploit the cyclic symmetry S(x1,x2,x3) = (x2,x3,x1) of the RPS game to
  collapse the three-region dynamics on the simplex into a single two-region skew-product
  map F on R1 × Z3, reducing the problem to one region. Then construct a Poincaré
  map P: B → B by tracking first-return times to a subregion B, proving the return
  time is uniformly bounded by an explicit constant C, which yields a piecewise-affine
  map with only finitely many contraction branches—forcing every orbit to a periodic
  point.'
counterfactual: Without the cyclic symmetry reduction, one must track orbits across
  all three regions simultaneously, making it impossible to define a single Poincaré
  map with finitely many branches. The bounded-return-time lemma—which is the linchpin
  of the finiteness argument—cannot be formulated without first projecting the dynamics
  onto one region via the symmetry.
enabling_conditions:
- Cyclic symmetry S commutes with the best-response map T (S∘T = T∘S), allowing conjugation
  to a single-region skew-product
- Uniform upper bound C on the first-return time to subregion B, guaranteeing finitely
  many branches in the Poincaré map
- Piecewise-affine structure of T on each region, making the Poincaré map an explicit
  finite collection of affine contractions
problem_structure:
  objects: Points on the 2-simplex Δ (strategy profiles in RPS), the piecewise-constant
    best-response correspondence BR, the discrete-time map T(x) = λx + (1−λ)BR(x),
    the cyclic shift S, and the induced skew-product map F on R1 × Z3.
  unknown: Whether the attractor of T is finite and periodic, and if so, the exact
    number N(ε), periods, and locations of all periodic strategies as a function of
    payoff parameters a, b > 0 and step size ε.
  constraints: Payoffs satisfy a, b > 0; step size ε ∈ (0,1) so λ = 1−ε ∈ (0,1); BR
    is multivalued on indifference sets Γ (measure-zero hyperplanes); the simplex
    is partitioned into three regions R1, R2, R3 where T acts affinely.
  objective: Prove that every orbit of T converges to a periodic orbit (finite attractor),
    and derive closed-form expressions for the number of periodic strategies in each
    payoff regime.
  regime: Discrete-time regime with fixed ε ∈ (0,1); asymptotic analysis of N(ε) as
    ε → 0 in three sub-regimes (zero-sum a=b, favourable a>b, unfavourable a<b).
  invariants: The cyclic symmetry S∘T = T∘S is preserved; the simplex Δ is forward-invariant
    under T; the return-time bound C depends only on α = a/b and λ, not on the initial
    condition.
failed_attempts:
- approach: Bednarik and Hofbauer (2017) direct analysis of the three-region dynamics
    without symmetry reduction
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Their approach tracked orbits across all three regions R1, R2, R3
    simultaneously without exploiting the cyclic symmetry, which prevented them from
    constructing a single-region Poincaré map with finitely many branches. They established
    only that the attractor lies in an annulus-shaped triangular region but could
    not prove finiteness or give exact counts of periodic strategies.
  span: s:012
- approach: Bednarik and Hofbauer conjecture that for a > b, more and more periodic
    orbits emerge as ε → 0
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The conjecture that the number of periodic strategies grows without
    bound in the favourable case a > b was incorrect; the actual count N(ε) stays
    bounded with limit ⌈3a/(a−b)⌉ − 1, a result only obtainable once the bounded-return-time
    lemma constrains the Poincaré map to finitely many branches.
  span: s:016
operator_interface:
  requires:
  - A discrete-time dynamical system on a simplex or polytope whose transition map
    is piecewise-constant (or piecewise-affine) with finitely many regions
  - A cyclic (or finite-group) symmetry of the transition map that commutes with the
    dynamics, enabling quotient to a single fundamental domain
  - A uniform bound on first-return time to a chosen cross-section subregion
  produces:
  - Proof that the attractor is finite and consists entirely of periodic orbits
  - Explicit piecewise-affine Poincaré map with finitely many branches, each an affine
    contraction
  - Exact count and period formula for periodic strategies as a function of system
    parameters
  conflicts_with:
  - Systems lacking a finite-group symmetry commuting with the dynamics (no conjugate
    reduction available)
  - Systems where return time to any cross-section is unbounded (Poincaré map acquires
    infinitely many branches)
  - Continuous-time dynamics where the best-response correspondence is not piecewise-constant
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A dynamical system on a multi-region phase space is conjugated via
    a finite-group symmetry to a skew-product map on a single fundamental domain crossed
    with the group, reducing the problem to constructing a finite-branch Poincaré
    map whose affine-contraction structure forces asymptotic periodicity.

    '
  before_state: 'A piecewise-defined discrete-time map on a simplex partitioned into
    multiple regions, where each region applies a different affine update, making
    global orbit analysis intractable due to inter-region transitions.

    '
  obstacle: 'The multi-region structure prevents construction of a single-domain return
    map; without exploiting symmetry, one must track orbits across all regions simultaneously,
    and the number of branches in any naive Poincaré map is unbounded.

    '
  transformation: 'Identify a finite cyclic group action that commutes with the dynamics,
    project all regions onto a single fundamental domain via the group action, lift
    the dynamics to a skew-product on (fundamental domain × group), then construct
    a first-return Poincaré map on a cross-section whose return time is uniformly
    bounded, yielding finitely many piecewise-affine contraction branches.

    '
  invariant_exploited: 'The cyclic symmetry S satisfying S∘T = T∘S, which makes the
    dynamics equivariant under the group action and allows exact conjugation (not
    merely quotient) to the skew-product representation.

    '
  cost_paid: 'Requires explicit computation of the uniform return-time bound C (via
    logarithmic estimate), which depends on the contraction parameter λ and the geometry
    of the cross-section; the fundamental domain and its sub-regions must be explicitly
    characterized by linear inequalities.

    '
  preconditions:
  - The transition map is piecewise-affine with finitely many regions defined by hyperplane
    boundaries
  - A finite group acts on the phase space and commutes with the transition map
  - The cross-section subregion is chosen so that first-return time is uniformly bounded
    above
  - Each branch of the induced Poincaré map is a contraction (contraction factor <
    1)
  failure_modes:
  - If the symmetry group is trivial or does not commute with the dynamics, the conjugation
    fails and multi-region tracking remains intractable
  - If the return time is unbounded (e.g., orbits can linger arbitrarily long outside
    the cross-section), the Poincaré map has infinitely many branches and finiteness
    of the attractor cannot be concluded
  - If the piecewise-affine branches are not contractions (e.g., λ ≥ 1), orbits may
    diverge or exhibit chaotic behavior rather than converging to periodic orbits
sources:
- id: ARXIV-1912.06831
  title: Periodic attractor in the discrete time best-response dynamics of the Rock-Paper-Scissors
    game
  url: https://arxiv.org/abs/1912.06831
solves:
- P-periodic-attractor-in-the-discrete-time-best-response-dy
uses:
- cyclic-symmetry-conjugate-reduction
- bounded-return-time-poincare-map
- piecewise-affine-contraction-convergence
breaks_obstacle:
- multi-region-orbit-tracking-intractability
- unbounded-periodic-orbit-count-conjecture
depends_on: []
combines_with:
- ARXIV-2201.10529
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.21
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
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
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
- **One-Sentence Insight:** The attractor of the discrete-time best-response dynamics of the Rock-Paper-Scissors game is always finite and periodic—every strategy converges to a periodic orbit whose period is a multiple of 3—regardless of the payoff parameters $a, b > 0$ or the discretization step $\varepsilon$ [s:014][s:015].
- **The Trick:** Exploit the cyclic symmetry $S(x_1,x_2,x_3)\mapsto(x_2,x_3,x_1)$ of the RPS game to reduce the three-region dynamics on the simplex to a single two-region skew-product map $F$ on $R_1\times\mathbb{Z}_3$, then construct a Poincaré map $P:B\to B$ with finitely many piecewise-affine branches to prove asymptotic periodicity [s:031][s:032][s:040].
- **Counterfactual:** Without the symmetry reduction, one would need to track orbits across all three regions $R_1, R_2, R_3$ simultaneously, making it impossible to establish the finite-branch Poincaré map that underpins the finiteness proof [s:026][s:030].

## 1. What Was the Problem?
The Rock-Paper-Scissors game is a classic non-cooperative game with cyclic dominance: Paper beats Rock, Scissors beats Paper, Rock beats Scissors [s:004]. Experimental evidence shows that human play is better modelled by discrete-time best-response dynamics rather than continuous-time dynamics [s:011]. In continuous time, when $a \ge b$ the Nash equilibrium is globally attracting, but when $a < b$ the attractor is a periodic orbit called the Shapley triangle [s:009]. The discrete-time version $x(t+\varepsilon) \in (1-\varepsilon)x(t) + \varepsilon\,\text{BR}(x(t))$ was studied by Bednarik and Hofbauer, who showed the attractor is contained in an annulus-shaped triangular region and found a family of periodic strategies inside it [s:012]. However, they did not determine whether the attractor is finite, nor did they give exact counts, periods, or locations of all periodic strategies for the general case $a, b > 0$ [s:012][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Bednarik and Hofbauer (2017) focused primarily on the symmetric zero-sum case $a = b = 1$ and only extended to general $a, b > 0$ at the end [s:012]. Their main result showed the attractor lies in an annulus-shaped triangular region but did not establish finiteness or give exact formulas for the number of periodic strategies [s:012]. They also conjectured that for $a > b$, "more and more periodic orbits emerge as $\varepsilon \to 0$," which the current authors show is incorrect—the number of periodic strategies actually stays bounded [s:016]. The core bottleneck was the lack of a systematic reduction exploiting the game's cyclic symmetry, which would allow one to collapse the three-region dynamics into a single-region problem amenable to Poincaré map analysis [s:026][s:030].

## 3. What Solution Worked
The authors exploit the cyclic symmetry $S$ of the RPS game, which satisfies $S \circ T = T \circ S$, to construct a skew-product map $F$ on $R_1 \times \mathbb{Z}_3$ that is conjugate to $T$ [s:024][s:032]. They then define a Poincaré map $P: B \to B$ by tracking first-return times to a subregion $B \subset R_1$, showing that the return time is uniformly bounded by $C = \lceil -1 + \log_\lambda(\alpha/(2\alpha+1))\rceil$ [s:038][s:039]. This yields a piecewise-affine Poincaré map with finitely many branches $B_k$, each given by an explicit affine formula [s:040][s:042]. The finiteness of branches plus the contraction structure of the affine maps forces every orbit to converge to a periodic point, proving the attractor is finite and periodic [s:014][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Define the map $T(x) = \lambda x + (1-\lambda)\text{BR}(x)$ on $\Delta\setminus\Gamma$, where $\lambda = 1-\varepsilon$ and BR is the piecewise-constant best-response [s:019][s:018].
2. Partition the simplex into three regions $R_1, R_2, R_3$ where $T$ acts as $T(x) = \lambda x + (1-\lambda)e_{i+1}$ on each $R_i$ [s:024].
3. Introduce the cyclic shift $S(x_1,x_2,x_3) = (x_2,x_3,x_1)$ and verify $S\circ T = T\circ S$, so the dynamics on all three regions are equivalent [s:024].
4. Use $\pi(x) = S^{i-1}(x)$ to project any $x\in R_i$ back to $R_1$, defining $f(x) = \pi\circ T(x)$ on $R_1\setminus\Gamma_1$, which splits into regions $A$ and $B$ [s:027][s:028].
5. Build the skew-product $F(x,j) = (f(x), \sigma(x)+j)$ on $R_1\times\mathbb{Z}_3$ and prove $F$ is conjugate to $T$ via $h(x) = (\pi(x), i-1)$ for $x\in R_i$ [s:031][s:032][s:033].
6. Show that if $f$ is asymptotically periodic then so is $T$, because each periodic point of $f$ lifts to at most 3 periodic points of $F$ [s:036][s:037].
7. Define the first-return time $n(x)$ to $\overline{B}$ and prove it is bounded by $C = \lceil -1 + \log_\lambda(\alpha/(2\alpha+1))\rceil$, giving finitely many branches $B_k$ [s:038][s:039].
8. Write the Poincaré map $P|_{B_k}(x) = \lambda^k S(x) + \lambda^{k-1}(1-\lambda)e_1 + (1-\lambda^{k-1})e_2$, a finite collection of affine contractions, forcing convergence to periodic orbits [s:042][s:040].

## 5. Concrete Walkthrough / Core Equation
Let us verify the core relation with a concrete toy example. Take $a = 1, b = 1$ (zero-sum), so $\alpha = 1$, and $\varepsilon = 0.1$, so $\lambda = 0.9$ [s:006][s:019]. With $\alpha = 1$, the vector $u_\alpha = (3, 0, 0)$ [s:025]. The boundary between regions $A$ and $B$ in $R_1$ is $u_\alpha \cdot x = \alpha(\lambda^{-1}-1)+1 = 1\cdot(1/0.9 - 1)+1 = 10/9 + 1 = 19/9$ [s:028]. We pick a point $x = (0.5, 0.3, 0.2)$ in $R_1$ (checking $u_\alpha\cdot x = 1.5 > 1$ and $S(u_\alpha)\cdot x = 0.3 < 1$) and verify that $T(x) = \lambda x + (1-\lambda)e_2 = 0.9\cdot(0.5,0.3,0.2) + 0.1\cdot(0,1,0) = (0.45, 0.37, 0.18)$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np
import math

# Parameters: a=1, b=1 => alpha=1, eps=0.1 => lambda=0.9
alpha = 1.0
lam = 0.9

# u_alpha = (alpha+2, 1-alpha, 0)
u_alpha = np.array([alpha + 2, 1 - alpha, 0])

# Pick a point in R_1: with alpha=1, conditions are x1 > 1/3 and x3 < 1/3
x = np.array([0.5, 0.3, 0.2])
assert u_alpha @ x > 1, "x should satisfy u_alpha dot x > 1"
S_u = np.array([0, 0, alpha + 2])
assert S_u @ x < 1, "x should satisfy S(u_alpha) dot x < 1"

# Best response in R_1 is e_2
e2 = np.array([0, 1, 0])

# T(x) = lambda * x + (1-lambda) * e_2
T_x = lam * x + (1 - lam) * e2
expected = np.array([0.45, 0.37, 0.18])
assert np.allclose(T_x, expected), f"T(x) = {T_x}, expected {expected}"

# Verify boundary value: alpha*(1/lam - 1) + 1
# With alpha=1, lam=0.9: 1*(1/0.9 - 1) + 1 = 1*(10/9 - 1) + 1 = 1/9 + 1 = 10/9
boundary = alpha * (1 / lam - 1) + 1
assert np.isclose(boundary, 10 / 9), f"Boundary = {boundary}, expected {10/9}"

# Verify return time bound C = ceil(-1 + log_lam(alpha/(2*alpha+1)))
C = math.ceil(-1 + math.log(alpha / (2 * alpha + 1)) / math.log(lam))
assert C >= 1, f"Return time bound C = {C} should be at least 1"

# Verify b_k formula: b_k = lam^(-k-1)*alpha - lam^(-1)*(2*alpha+1) + alpha + 2
k = 1
b_k = lam**(-k - 1) * alpha - lam**(-1) * (2 * alpha + 1) + alpha + 2
# With alpha=1, lam=0.9, k=1: 0.9^(-2)*1 - (1/0.9)*3 + 1 + 2 = 1/0.81 - 10/3 + 3
b_k_expected = 1 / 0.81 - 10 / 3 + 3
assert np.isclose(b_k, b_k_expected), f"b_1 = {b_k}, expected {b_k_expected}"

print(f"All checks passed. C = {C}, boundary = {boundary:.6f}, b_1 = {b_k:.6f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The main theorem guarantees finiteness and periodicity of the attractor for all $a, b > 0$ and $\varepsilon \in (0,1)$ [s:014]. In the zero-sum case ($a = b$), the number of periodic strategies $N(\varepsilon)$ grows without bound as $\varepsilon \to 0$, given by the explicit formula $N(\varepsilon) = \lceil \log\left(\frac{2+\varepsilon-\sqrt{3\varepsilon(4-\varepsilon)}}{2(1-\varepsilon)}\right) / \log(1-\varepsilon)\rceil - 1$ [s:015]. In the favourable case ($a > b$), $N(\varepsilon)$ stays bounded with $\lim_{\varepsilon\to 0} N(\varepsilon) = \lceil 3a/(a-b)\rceil - 1$, contradicting the earlier conjecture [s:016]. In the unfavourable case ($a < b$), $N(\varepsilon)$ has no limit as $\varepsilon \to 0$ but alternates between $\lceil b/(b-a)\rceil - 1$ and $\lceil b/(b-a)\rceil$ [s:016]. The analysis breaks down on the indifference sets $\Gamma$ where BR is multivalued, but these form a measure-zero set of co-dimension one hyperplanes, so almost every initial condition is regular [s:020]. The proof relies critically on the bounded return time lemma; if the return time were unbounded, the Poincaré map would have infinitely many branches and the finiteness argument would fail [s:038][s:039].
