---
schema_version: '2.1'
id: ARXIV-2305.02834
kind: solved_problem
title: Strategic flip-flopping in political competition
year: 2023
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 6b7a057c835d36e9c8c2b7bec8793ef6edcb436c71748c031f9fddf362379c0c
one_sentence_insight: Candidates deliberately pick distant initial platforms to create a buffer zone where
  they can win without paying the costly penalty of changing positions.
the_trick: 'The model splits the campaign into two stages: candidates first commit to fixed platforms,
  then after learning the median voter''s location they play a mixed-strategy subgame deciding whether
  to pay a cost to adjust. This two-stage structure reveals that candidates optimally diverge ex ante
  to maximize the probability of a "secured" victory where no costly repositioning is needed.'
counterfactual: Without the ability to adjust positions at a cost, candidates would simply converge to
  the median voter's position from the start, ignoring the strategic value of maintaining a cost-less
  victory buffer. The entire moderation effect and the incentive to appear consistent would vanish.
enabling_conditions:
- Single-dimensional policy space with a median voter theorem
- Two-stage game structure separating ex-ante platform commitment from ex-post adjustment
- Quadratic voter utility with a tunable flip-flop penalty parameter a
- Fixed organizational cost phi strictly below one-half for any platform change
- Uniform distribution of the median voter location over [0,1]
problem_structure:
  objects: Two candidates choosing platform positions on a one-dimensional policy space [0,1], a median
    voter m drawn uniformly, quadratic utility functions with a flip-flop penalty parameter a, and a fixed
    organizational cost phi for changing position.
  unknown: The unique subgame perfect equilibrium ex-ante platform pair (x1, x2) and the mixed-strategy
    probabilities governing ex-post repositioning decisions.
  constraints: Candidates pay a fixed cost phi in (0, 1/2) whenever they change platform; voter utility
    penalizes both policy distance and position change; median voter location is revealed only after ex-ante
    platform choices are locked in.
  objective: Maximize the probability of a secured victory (winning without incurring repositioning costs)
    by choosing optimal divergent ex-ante platforms.
  regime: Finite two-candidate spatial competition with a single-dimensional policy space, continuous
    median voter distribution, and interior cost parameters.
  invariants: The secured-region boundaries are determined by the closed-form expression m_bar = (a*x1
    + x2)/(a+1); repositioning always moves toward the center (moderation effect), never toward more extreme
    positions.
failed_attempts:
- approach: Free-commitment models assuming candidates can credibly bind to any platform announcement
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These models ignored the reality that platforms are binding but not immutable and that
    changes carry significant financial and electoral costs, making the commitment assumption unrealistic.
  span: s:015
- approach: Cheap-talk equilibrium frameworks where announcements carry no binding force
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Cheap-talk models assumed candidates would simply implement their true preferences after
    winning, failing to capture the binding nature of platforms and the strategic cost of repositioning.
  span: s:015
- approach: Case-study analyses of repositioning in specific historical circumstances
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior literature examined repositioning only in specific historical contexts where it
    was already thought optimal, lacking a general theoretical framework to clarify the trade-offs and
    conditions under which repositioning is a strategic choice.
  span: s:005
operator_interface:
  requires:
  - A single-dimensional policy space with a well-defined median (or Condorcet) voter
  - A known or estimable distribution over the median voter's location
  - A strictly positive cost parameter for each agent adjusting position after initial commitment
  - A quadratic (or single-peaked) utility structure over policy distance
  produces:
  - Equilibrium ex-ante platform positions that maximize the probability of a cost-free victory region
  - A closed-form boundary separating secured (no adjustment) from open (mixed-strategy) subgames
  - A predicted moderation effect where post-information adjustment is strictly toward the center
  conflicts_with:
  - Multidimensional policy spaces where no single median voter exists
  - Adjustment cost exceeding one-half the policy-space width (degenerates to no-adjustment equilibrium)
  - Settings where agents can fully commit (cost of reversal is zero), collapsing the two-stage game to
    a single-stage Hotelling game
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Decompose a two-agent competition into an ex-ante commitment stage and an ex-post mixed-strategy
    adjustment stage, where a costly repositioning penalty creates a buffer zone guaranteeing cost-free
    victory for a range of realized states.

    '
  before_state: 'Two competing agents must choose fixed positions in a one-dimensional space before the
    optimal target location is revealed; a penalty exists for changing position after the initial commitment.

    '
  obstacle: 'Without the adjustment-cost structure, both agents converge to the median-optimal position
    ex ante, ignoring the strategic value of maintaining a cost-free victory buffer; with free adjustment,
    all commitment is meaningless and the game collapses to a simultaneous-move subgame.

    '
  transformation: 'Split the game into (1) an ex-ante stage where agents choose committed positions to
    maximize the measure of the "secured" region (states where the favorite wins without moving), and
    (2) an ex-post mixed-strategy subgame for "open" states where neither agent can win cost-free. Solve
    backward: derive the optimal adjustment in the subgame, substitute into the ex-ante objective, and
    find the Nash equilibrium of committed positions.

    '
  invariant_exploited: 'The quadratic utility structure ensures that the optimal adjustment by the challenger
    is a convex combination of the median and the challenger''s original position, yielding a closed-form
    linear boundary for the secured region.

    '
  cost_paid: 'Requires solving a backward-induction problem with a mixed-strategy subgame; the closed-form
    boundary is available only under quadratic utility and single-dimensionality.

    '
  preconditions:
  - Single-dimensional policy space with a median voter theorem applicable
  - Known distribution over the median voter's location (uniform suffices for closed form)
  - Adjustment cost strictly less than half the policy-space width
  - Agents are risk-neutral and maximize win probability
  failure_modes:
  - Multidimensional policy space destroys the median voter and the linear boundary structure
  - Adjustment cost at or above half the space width makes repositioning never optimal, collapsing to
    a pure commitment game
  - If the utility is not single-peaked (e.g., bimodal voter preferences), the secured-region boundary
    may be non-convex and the mixed-strategy subgame may have multiple equilibria
sources:
- id: ARXIV-2305.02834
  title: Strategic flip-flopping in political competition
  url: https://arxiv.org/abs/2305.02834
solves:
- P-strategic-flip-flopping-in-political-competition
uses:
- two-stage-extensive-form-decomposition
- mixed-strategy-threshold-equilibrium
- quadratic-utility-with-adjustment-penalty
breaks_obstacle:
- costly-repositioning-under-incomplete-information
- strategic-commitment-with-late-information
depends_on: []
combines_with:
- ARXIV-2203.17232
- ARXIV-2211.07412
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 54.33
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-11
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Candidates strategically diverge ex ante to create a buffer zone where, if new information favors them, they can win without paying the costly penalty of changing positions. [s:010]
- **The Trick:** The model utilizes a two-stage game where candidates first choose fixed platforms and then, after a median voter location is revealed, engage in a mixed-strategy subgame to decide whether to incur a cost to adjust their position. [s:025]
- **Counterfactual:** Without the ability to adjust positions at a cost, candidates would converge to the median voter's position ex ante, ignoring the strategic value of maintaining a "cost-less victory" buffer. [s:010]

## 1. What Was the Problem?
The problem is determining how political candidates should position themselves when they can adjust their platforms after receiving new information about the median voter's location. [s:002] Voters prefer candidates whose policies align with their own but penalize "flip-floppers" who change their positions during the campaign. [s:004] Candidates face a trade-off between moving closer to the median voter to win and the "electoral cost" of appearing inconsistent or the "organizational cost" of communicating a change. [s:006] The challenge is to identify the equilibrium where candidates decide whether to adjust their positions and how this affects their initial platform choices. [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing models often assumed candidates could freely commit to a platform or that announcements were "cheap talk" where candidates would simply implement their true preferences after winning. [s:015] This failed to capture the reality that platforms are binding but not immutable, and that changes involve significant financial and electoral costs. [s:016] Previous literature focused on the consequences of re-positioning only in specific historical circumstances where it was already thought to be optimal. [s:005] There was a lack of a theoretical framework to clarify the specific trade-offs and circumstances under which re-positioning is a strategic choice. [s:005]

## 3. What Solution Worked
The solution is a two-stage game where candidates first choose ex-ante platforms $x_1, x_2$ and then, after the median voter $m$ is revealed, choose ex-post platforms $y_1, y_2$. [s:025] The model defines a "secured" election where the favorite candidate wins without moving, and an "open" election where candidates engage in a mixed-strategy game. [s:032] The unique subgame perfect equilibrium involves candidates choosing divergent ex-ante platforms to maximize the probability of a "secured" victory where no adjustment costs are incurred. [s:010] This results in a "moderation effect" where candidates only move toward the center if the information is unfavorable. [s:011]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Define Utility:** Voter utility is $u_t(x_i, y_i) = -(t-y_i)^2 - a(y_i-x_i)^2$, where $a$ is the electoral penalty for changing position. [s:023]
2.  **Set Costs:** Candidates pay a fixed organizational cost $\phi \in (0, 1/2)$ if they change their platform ($y_i \neq x_i$). [s:024]
3.  **Stage 1 (Ex-Ante):** Candidates choose $x_1, x_2$ knowing the distribution of $m \sim U[0,1]$. [s:025]
4.  **Information Shock:** The median voter $m$ is revealed. [s:025]
5.  **Stage 2 (Ex-Post):** Candidates observe $m$ and choose $y_1, y_2$. [s:025]
6.  **Secured Case:** If $u_m(x_i, x_i) > \max_y u_m(x_j, y)$, the favorite $i$ stays at $x_i$ and wins; the challenger $j$ stays at $x_j$ and loses. [s:033]
7.  **Open Case:** If the election is not secured, a $2 \times 2$ game occurs where the favorite moves with probability $1-\phi$ and the challenger moves with probability $\phi$. [s:040]
8.  **Equilibrium:** Candidates choose $x_1, x_2$ to maximize the size of the "secured" regions $(\underline{m}, \overline{m})$ and $(\underline{n}, \overline{n})$. [s:033]

## 5. Concrete Walkthrough / Core Equation
We verify the "Secured" condition for Candidate 1 (the favorite at $x_1 < x_2$). [d:toy_check]
The candidate wins without moving if the median voter $m$ prefers $(x_1, x_1)$ over any move $y$ by Candidate 2. [s:033]
The condition is: $-(m-x_1)^2 > -(m-y)^2 - a(y-x_2)^2$ for all $y \in [0,1]$. [d:toy_check]
The optimal $y$ for Candidate 2 minimizes $(m-y)^2 + a(y-x_2)^2$. [d:toy_check]
The first-order condition is $-2(m-y) + 2a(y-x_2) = 0 \implies y^* = \frac{m + ax_2}{1+a}$. [d:toy_check]
Substituting $y^*$ back into the inequality gives the boundary $\overline{m} = \frac{ax_1 + x_2}{a+1}$. [s:033]

```python
# [d:toy_check]
import sympy as sp

# Exact symbolic verification of the secured boundary from s:033
# Boundary: m_bar = (a*x1 + x2) / (a + 1)
# Secured condition: -(m - x1)^2 > -(m - y*)^2 - a*(y* - x2)^2
# where y* = (m + a*x2) / (1 + a)

a, x1, x2, m = sp.symbols('a x1 x2 m', positive=True)

# Optimal y for candidate 2
y_star = (m + a * x2) / (1 + a)

# Utility for candidate 1 staying at x1
u1_stay = -(m - x1)**2

# Utility for candidate 2 moving to y_star
u2_move = -(m - y_star)**2 - a * (y_star - x2)**2

# Difference: u1_stay - u2_move
diff = sp.expand(u1_stay - u2_move)

# Solve for the boundary where diff = 0
boundary = sp.solve(diff, m)

# The equation is quadratic in m, so we get two roots
assert len(boundary) == 2, f"Expected 2 roots for quadratic, got {len(boundary)}"

# Verify one boundary matches formula from s:033
m_bar_formula = (a * x1 + x2) / (a + 1)

# Check if either root equals m_bar_formula
found_match = False
for root in boundary:
    if sp.simplify(root - m_bar_formula) == 0:
        found_match = True
        break

assert found_match, "Boundary formula from s:033 not found among roots"

# Test specific values: a=2, x1=0.3, x2=0.7
a_val, x1_val, x2_val = 2, sp.Rational(3, 10), sp.Rational(7, 10)
m_bar_val = (a_val * x1_val + x2_val) / (a_val + 1)

# Test point below boundary (should be secured)
m_below = m_bar_val - sp.Rational(1, 100)
diff_below = diff.subs({a: a_val, x1: x1_val, x2: x2_val, m: m_below})
assert diff_below > 0, "Should be secured below boundary"

# Test point above boundary (should be open)
m_above = m_bar_val + sp.Rational(1, 100)
diff_above = diff.subs({a: a_val, x1: x1_val, x2: x2_val, m: m_above})
assert diff_above < 0, "Should be open above boundary"

print("All assertions passed. Boundary formula verified.")
```

## 6. Verification & Where It Breaks
The model predicts that candidates will diverge ex ante if the costs $a$ and $\phi$ are sufficiently high. [s:010] If costs are low, the unique equilibrium involves candidates taking centrist positions one $\epsilon$ away from each other. [s:027] The "moderation effect" is verified: re-positioning only happens toward the center, never toward more extreme positions. [s:011] The model breaks down if the organizational cost $\phi$ exceeds $1/2$, as the cost of changing policy would outweigh the expected gain from winning the election. [s:024] Additionally, the analysis assumes a single-dimensional policy space and a median voter theorem, which may not hold in multidimensional settings. [s:023]
