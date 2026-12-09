---
schema_version: '2.1'
id: ARXIV-2412.06222
kind: solved_problem
title: 'Blotto on the Ballot: A Ballot Stuffing Blotto Game'
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: d33dd0269dbd4e3b3f17b1154c15a16042abba26962375514543bfc14daab371
one_sentence_insight: In a zero-sum ballot stuffing game, the attacker's optimal deployment
  is a pure strategy from a convex program partitioning stations into three sets,
  while the defender randomizes inspection probabilities inversely proportional to
  marginal stuffing.
the_trick: The attacker's continuous action space admits a pure-strategy equilibrium
  because any mixed strategy has a deterministic best response, collapsing the attacker's
  problem to a convex program with an auxiliary variable capturing surviving stuffed
  votes. The defender's discrete combinatorial action space forces mixed randomization,
  but a carefully constructed marginal-cost-aware inspection probability formula p_a
  = 1 - g'_a(z*_a)/θ_{z*} makes the attacker indifferent across all max-stuffed booths,
  locking in Nash equilibrium.
counterfactual: Without the structure slope θ_z tying marginal costs across the max-stuffed
  set, no consistent mixed strategy for the defender would exist, and the attacker
  could exploit any pure defender strategy by shifting stuffing to the least-inspected
  booth. The defender's mixed strategy construction also relies on Farkas' lemma to
  guarantee a distribution over K-subsets matching the marginals; without this, the
  equilibrium pair cannot be certified.
enabling_conditions:
- Strictly convex, differentiable, increasing cost functions g_j for each station
- K < J (defender cannot inspect all stations)
- Attacker has continuous budget G with convex cost structure
- Zero-sum payoff structure (plebiscite or parliamentary)
- Simultaneous-move game with complete information
problem_structure:
  objects: 'Two asymmetric players over J polling stations: attacker P1 with continuous
    stuffing vector z ∈ R₊^J under budget G, and defender P_A choosing K stations
    to inspect from J. Each station has a convex cost function g_j. Payoff is election
    win probability.'
  unknown: 'The Nash equilibrium pair (z*, q*): the attacker''s optimal continuous
    stuffing allocation z* and the defender''s mixed strategy q* over K-subsets of
    stations.'
  constraints: Budget constraint Σ g_j(z_j) ≤ G must hold. Defender inspects exactly
    K stations, nullifying all stuffing at those locations. Cost functions are strictly
    convex, differentiable, and increasing. K < J.
  objective: Characterize the Nash equilibrium of a zero-sum game where attacker maximizes
    win probability and defender minimizes it, with asymmetric continuous-vs-combinatorial
    strategy spaces.
  regime: Finite J stations, finite K inspectors, finite continuous budget G. No asymptotic
    regime; the problem is exact for any finite parameters satisfying K < J and convex
    cost assumptions.
  invariants: Budget is fully spent at optimum (Sum Condition). Marginal costs in
    the max-stuffed set A_z are strictly below the structure slope θ_z, which is strictly
    below marginal costs in the unstuffed set C_z. Defender's inspection probabilities
    sum to K and each lies in [0,1].
failed_attempts:
- approach: Classical Colonel Blotto symmetric mixed-strategy equilibria
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Classical Blotto games assume symmetric players with symmetric battlefields
    where equilibrium relies on uniform or symmetric mixed strategies, but the Ballot
    Stuffing Game breaks every such assumption through asymmetric resource types (continuous
    vs. binary), asymmetric payoff structures (nullification vs. marginal gain), and
    heterogeneous battlefield cost functions.
  span: s:002
- approach: Prior algorithmic Blotto equilibrium methods (Roberson, Amini, Behnezhad)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Prior algorithmic work addressed symmetric or near-symmetric settings
    and does not apply to the asymmetric Ballot Stuffing Game; the defender's combinatorial
    action space of C(J,K) pure strategies makes direct Nash computation intractable.
  span: s:006
- approach: Standard water-filling solution extended to K > 0
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Water-filling works for K=0 (no inspection) but fails when K > 0
    because the defender's inspection creates combinatorially many constraints in
    the attacker's optimization, one for each K-subset, destroying the tractable structure.
  span: s:021
operator_interface:
  requires:
  - A zero-sum two-player resource-allocation game with one player holding a continuous
    convex-cost action space and the other holding a discrete combinatorial action
    space
  - Strictly convex, differentiable, increasing cost functions for the continuous
    player
  - Defender budget K strictly less than number of battlefields J
  - A well-defined Stackelberg leader problem solvable as a convex program
  produces:
  - A pure-strategy Nash equilibrium for the continuous player characterized by a
    three-set partition (max-stuffed, partially stuffed, unstuffed) with slope-order
    and structure-slope conditions
  - A mixed-strategy Nash equilibrium for the discrete player with marginals inversely
    proportional to marginal costs at the continuous player's optimum
  - A constructive algorithm for computing the equilibrium via the three optimality
    conditions
  conflicts_with:
  - Games where both players have continuous action spaces (pure-strategy equilibrium
    may not exist or may require different characterization)
  - Games where cost functions are non-convex or non-differentiable (slope conditions
    break down)
  - Settings where defender has partial or continuous inspection capabilities (binary
    nullification assumption violated)
  - Cases where optimal solution has fewer than K+1 booths at maximum stuffing level
    (defender collapses attacker payoff to zero)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A zero-sum resource-allocation game between a continuous-budget
    player with convex costs and a discrete-budget player with combinatorial actions
    is solved by decomposing the Stackelberg leader problem into a convex program,
    partitioning resources into three sets by marginal-cost ordering, and constructing
    a mixed strategy for the discrete player whose inspection probabilities are inversely
    proportional to marginal costs, thereby equalizing effective costs and locking
    in a Nash equilibrium.

    '
  before_state: 'Two asymmetric players compete over J battlefields: one distributes
    a continuous resource budget under convex cost functions, the other selects K
    battlefields for binary nullification. The payoff depends on surviving resource
    allocation after nullification. The combinatorial defender action space and heterogeneous
    convex costs prevent direct equilibrium characterization.

    '
  obstacle: 'The defender''s combinatorial action space (choose K from J) creates
    exponentially many pure strategies, making direct Nash computation intractable.
    The attacker''s continuous convex-cost structure means standard water-filling
    fails when K > 0 because the defender''s inspection introduces combinatorially
    many constraints into the attacker''s optimization problem.

    '
  transformation: '(1) Reformulate the Stackelberg leader problem as a convex program
    with auxiliary variable U and constraints indexed by all K-subsets. (2) At optimum,
    partition battlefields into three sets by marginal cost: A_z (below threshold
    θ_z), B_z (equal to θ_z), C_z (above θ_z). (3) Define structure slope θ_z = sum
    of marginal costs in A_z divided by (|A_z| - K). (4) Construct defender''s mixed
    strategy with marginals p_a = 1 - g''_a(z*_a)/θ_z* for a ∈ A_z*, ensuring sum
    p_a = K. (5) Prove Nash equilibrium by showing the proportionality (1 - p_a) ∝
    g''_a(z*_a) equalizes effective marginal costs across A_z*, making the attacker
    indifferent.

    '
  invariant_exploited: 'The marginal-cost-proportional inspection probability formula
    creates an indifference condition: the defender''s mixed strategy makes the attacker''s
    effective marginal cost identical across all max-stuffed battlefields, so any
    reallocation within A_z* is payoff-neutral. This indifference is the fixed point
    that locks in equilibrium. The three-set partition structure (slope order + structure
    slope + sum conditions) is invariant under the convex optimization''s KKT conditions.

    '
  cost_paid: 'Requires strictly convex, differentiable, increasing cost functions.
    Requires K < J. The defender''s mixed strategy construction relies on Farkas''
    lemma to guarantee existence of a consistent distribution over K-subsets matching
    the marginals. The algorithm exploits the three-set partition but requires regularity
    assumptions on cost functions. Extension to parliamentary (weighted-station) models
    increases complexity because station-level wins, not total votes, determine outcome.

    '
  preconditions:
  - Zero-sum two-player structure with asymmetric action spaces (continuous vs. discrete)
  - Strictly convex, differentiable, increasing cost functions for the continuous
    player
  - Defender budget K strictly less than number of battlefields J
  - Simultaneous-move or Stackelberg commitment structure (not repeated or dynamic)
  failure_modes:
  - If optimal solution has |A_z| ≤ K, defender nullifies all stuffing and attacker
    payoff collapses to zero
  - If cost functions are non-convex or non-differentiable, slope-order and structure-slope
    conditions fail
  - If defender has continuous or partial inspection capabilities, binary nullification
    assumption breaks
  - If both players have continuous action spaces, the pure-vs-mixed equilibrium structure
    does not apply
  - In parliamentary models with weighted stations, equilibrium structure becomes
    more complex and the simple three-set partition may not suffice
sources:
- id: ARXIV-2412.06222
  title: 'Blotto on the Ballot: A Ballot Stuffing Blotto Game'
  url: https://arxiv.org/abs/2412.06222
solves:
- P-blotto-on-the-ballot-a-ballot-stuffing-blotto-game
uses:
- convex-program-reformulation-with-auxiliary-variable
- three-set-partition-of-optimal-solution
- marginal-cost-proportional-mixed-strategy
breaks_obstacle:
- asymmetric-continuous-vs-combinatorial-action-space
- combinatorial-constraint-explosion-in-leader-optimization
- defender-mixed-strategy-indifference-construction
depends_on: []
combines_with:
- ARXIV-2502.18984
- ARXIV-2008.12032
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.68
  clarity_editor:
    role: eng-08
    exec_on: eng-08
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
- **One-Sentence Insight:** In a zero-sum ballot stuffing game, the attacker's optimal deployment is a pure strategy determined by a convex optimization whose structure depends on partitioning battlefields into three sets (max-stuffed, partially stuffed, unstuffed), while the defender's optimal response is a non-uniform mixed strategy over $K$-sized subsets of the max-stuffed set, with inspection probabilities inversely proportional to marginal stuffing costs [s:030][s:033].
- **The Trick:** The attacker's continuous action space admits a pure-strategy equilibrium because any mixed strategy has a deterministic best response; the defender's discrete action space forces mixed randomization, but the marginal-cost-aware probability formula $p_a = 1 - g'_a(z^*_a)/\theta_{z^*}$ makes the attacker indifferent across all max-stuffed booths, locking in equilibrium [s:030][s:033].
- **Counterfactual:** Without the structure slope $\theta_z$ tying marginal costs across the $A_z$ set, no consistent mixed strategy for the defender would exist, and the attacker could exploit any pure defender strategy by shifting stuffing to the least-inspected booth [s:026][s:030].

## 1. What Was the Problem?
Two asymmetric players compete over $J$ polling stations: party $P_1$ (the attacker) distributes a continuous budget $G$ of stuffed votes across stations at convex cost $g_j(z_j)$, while the Election Commission $P_A$ (the defender) places $K < J$ binary inspectors at stations to nullify all stuffing at those locations [s:003][s:004]. The attacker maximizes the probability of winning the election—either a plebiscite (total votes) or parliamentary (majority of stations)—while the defender minimizes it [s:008][s:016]. This is a zero-sum resource allocation game with fundamentally asymmetric strategy spaces: the attacker chooses a continuous vector $z \in \mathbb{R}_+^J$, and the defender chooses a discrete subset of size $K$ from $J$ stations [s:012][s:013]. The core challenge is characterizing the Nash equilibrium of this simultaneous-move game where one player's action space is continuous and the other's is combinatorial [s:015][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Classical Colonel Blotto games assume symmetric players with symmetric battlefields, where equilibrium characterization relies on uniform or symmetric mixed strategies [s:002][s:006]. The Ballot Stuffing Game breaks every such assumption: players are asymmetric in resource type (continuous vs. binary), payoff structure (nullification vs. marginal gain), and battlefield heterogeneity (different convex cost functions $g_j$) [s:004][s:002]. Prior algorithmic work on Blotto equilibria—through works by Roberson, Amini, and Behnezhad—addressed symmetric or near-symmetric settings but does not apply here [s:006]. The defender's combinatorial action space ($\binom{J}{K}$ pure strategies) makes direct Nash computation intractable, and the attacker's continuous convex-cost structure means standard water-filling (which works for $K=0$) fails when $K > 0$ because the defender's inspection creates combinatorially many constraints in the attacker's optimization [s:021].

## 3. What Solution Worked
The authors decompose the problem into two stages. First, they solve the Stackelberg variant where the attacker commits first and the defender best-responds by inspecting the top-$K$ stuffed booths [s:019][s:020]. The attacker's Stackelberg optimization is reformulated as a convex program (Leader-Opt-Std) with an auxiliary variable $U$ capturing successfully stuffed votes [s:021]. Theorem 1 characterizes the unique optimal solution $z^*$ via three conditions: a **Slope Order Condition** (marginal costs in the max-stuffed set $A_z$ are below $\theta_z$, which is below marginal costs in the unstuffed set $C_z$), a **Structure Slope Condition** (marginal costs in the partially stuffed set $B_z$ equal $\theta_z$), and a **Sum Condition** (budget is fully spent) [s:023][s:024][s:025]. Second, they show this same $z^*$ is part of a Nash equilibrium when paired with a carefully constructed mixed strategy $q^*$ for the defender, where each booth $a \in A_{z^*}$ is inspected with probability $p_a = 1 - g'_a(z^*_a)/\theta_{z^*}$ [s:030][s:032].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the game structure.** $P_1$ chooses continuous stuffing vector $z$ under budget $G$; $P_A$ chooses $K$ stations to inspect, nullifying stuffing there. Payoff is the probability $P_1$ wins the plebiscite [s:012][s:016].
2. **Solve the Stackelberg leader problem.** Given $z$, the defender inspects the $K$ highest-stuffed booths. The attacker maximizes $\sum_{j=K+1}^J z_{(j)}$ (sum of surviving stuffed votes) subject to $\sum g_j(z_j) \leq G$ [s:020].
3. **Reformulate as convex program.** Introduce auxiliary variable $U$ and constraints $U \leq z \cdot (\mathbf{1} - y)$ for all $y \in \mathcal{Y}$, yielding a convex optimization with combinatorially many constraints [s:021].
4. **Partition the solution.** At optimum, stations split into $A_z$ (max-stuffed, $|A_z| > K$), $B_z$ (partially stuffed), $C_z$ (unstuffed). Define structure slope $\theta_z = \sum_{j \in A_z} g'_j(z_j) / (|A_z| - K)$ [s:022][s:023].
5. **Verify optimality conditions.** The Slope Order Condition ensures $A_z$ booths are cheaper to stuff than $C_z$ booths; the Structure Slope Condition equalizes marginal costs in $B_z$ to $\theta_z$; the Sum Condition exhausts the budget [s:024][s:025].
6. **Construct defender's mixed strategy.** Set inspection probability $p_a = 1 - g'_a(z^*_a)/\theta_{z^*}$ for each $a \in A_{z^*}$, ensuring $\sum p_a = K$ and $p_a \in [0,1]$ [s:030].
7. **Prove Nash equilibrium.** Show $q^*$ (distribution over $K$-subsets consistent with marginals $p_a$) is a best response for the defender, and $z^*$ remains optimal for the attacker under $q^*$'s randomization, using the proportionality $(1-p_a) \propto g'_a(z^*_a)$ to equalize effective marginal costs [s:032][s:035][s:037].

## 5. Concrete Walkthrough / Core Equation
Consider $J=4$ stations, $K=1$ inspector, budget $G=6$, and identical quadratic costs $g_j(z_j) = z_j^2$ [d:toy_check]. The attacker distributes stuffing across 4 stations. With $K=1$, the defender inspects the single most-stuffed booth. By the structure conditions, the optimal solution should have $|A_z| \geq K+1 = 2$ booths at the same maximum stuffing level, with marginal costs equal across $A_z \cup B_z$ and below those in $C_z$. For identical convex costs, symmetry implies all active booths should be stuffed equally. If all 4 booths are in $A_z$: $\theta_z = 4 \cdot g'(z^*) / (4-1) = 4 \cdot 2z^* / 3$. The budget constraint gives $4(z^*)^2 = 6$, so $z^* = \sqrt{1.5}$. The defender inspects each booth with probability $p_a = 1 - g'(z^*)/\theta_z = 1 - 2\sqrt{1.5}/(8\sqrt{1.5}/3) = 1 - 3/4 = 1/4$, which sums to $K=1$ as required [d:toy_check].

```python
# [d:toy_check]
import numpy as np

J, K, G = 4, 1, 6.0
# Quadratic cost g_j(z) = z^2, so g'(z) = 2z
# All 4 booths in A_z (equal stuffing by symmetry)
z_star = np.sqrt(G / J)  # z* = sqrt(6/4) = sqrt(1.5)

# Verify budget constraint
assert np.isclose(J * z_star**2, G), "Budget not exhausted"

# Structure slope
theta_z = J * 2 * z_star / (J - K)  # sum of marginals / (|A|-K)

# Defender's inspection probability per booth
p_a = 1 - (2 * z_star) / theta_z

# Verify probabilities sum to K
assert np.isclose(J * p_a, K), f"Probabilities sum to {J*p_a}, not K={K}"

# Verify p_a in [0,1]
assert 0 <= p_a <= 1, f"p_a={p_a} out of range"

# Verify marginal cost ordering: A_z marginals <= theta_z <= C_z marginals
# All booths in A_z, so C_z is empty — only need A_z condition
# g'(z*) = 2*z* should be <= theta_z
assert 2 * z_star <= theta_z, "Slope order violated"

# Verify expected surviving stuffing equals Stackelberg value
# Defender inspects K=1 booth uniformly (since all p_a equal)
# Expected surviving = (|A|-K)/|A| * J * z* = (4-1)/4 * 4 * z* = 3*z*
expected_surviving = (J - K) / J * J * z_star
stackelberg_value = (J - K) * z_star  # sum of top (J-K) stuffed values
assert np.isclose(expected_surviving, stackelberg_value), "Surviving votes mismatch"

print(f"z* = {z_star:.4f}, theta_z = {theta_z:.4f}, p_a = {p_a:.4f}")
print("All checks passed.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The equilibrium characterization holds under the stated assumptions: strictly convex, differentiable, increasing cost functions $g_j$, and $K < J$ [s:009][s:012]. The solution structure requires $|A_z| > K$—if the optimal solution has fewer than $K+1$ booths at the maximum stuffing level, the defender can always nullify all stuffing, collapsing the attacker's payoff to zero [s:023]. The defender's mixed strategy construction relies on Farkas' lemma to guarantee existence of a consistent distribution $q^*$ over $K$-subsets matching the marginals $p_a$ [s:031]. The algorithm for computing $z^*$ exploits the three-set partition structure but requires the cost functions to satisfy certain regularity assumptions stated in Section 5 of the paper [s:042]. The framework extends to the Parliamentary model with weighted stations, but the equilibrium structure becomes more complex because station-level wins (not total votes) determine the outcome [s:008][s:014]. The paper does not address cases where the defender has continuous or partial inspection capabilities, or where the attacker and defender have asymmetric cost structures beyond the binary-vs-continuous distinction [s:004].
