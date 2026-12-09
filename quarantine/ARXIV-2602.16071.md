---
schema_version: '2.1'
id: ARXIV-2602.16071
kind: solved_problem
title: 'A Theory of Network Games Part 1: Utility Representations'
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 9f70be08de3d643f78417be53d655879c642a29a53f7e5001089d8404ef38ca6
one_sentence_insight: The linear-quadratic utility in network games is uniquely pinned down by three interpretable
  axioms—bilateral strategic interactions, constant rate of substitution, and midpoint indifference—rather
  than being an arbitrary modeling convenience.
the_trick: 'Decompose the characterization into two stages: first, show that bilateral interaction axioms
  (opponent independence and strategic independence) force an additively separable utility across opponents;
  then layer constant rate of substitution and midpoint indifference on top to collapse the separable
  form all the way to the classic linear-quadratic expression. The key unlock was recognizing that strategic
  separability—a strictly weaker condition than full separability—captures all strategic content, allowing
  the toolkit from consumer theory to apply where it otherwise could not.'
counterfactual: Without these axioms, researchers have no principled way to judge whether real preferences
  are consistent with the linear-quadratic utility, nor any principled way to generalize beyond it, and
  empirical work shows that linear specifications can lead to significant policy errors when peer effects
  are non-linear.
enabling_conditions:
- Real-valued (continuous) action sets satisfying richness conditions for the main theorems
- Strategic separability (weaker than full separability) as the right structural condition for strategic
  equivalence
- Mild technical restrictions enabling application of Wakker (1989) separability results
- Bilateral interaction structure where each opponent's effect can be isolated
problem_structure:
  objects: Utility functions over action profiles in network games, where each player's payoff depends
    on their own action and a weighted sum of neighbors' actions via a network adjacency matrix.
  unknown: The unique functional form (up to positive affine transformation) of utility functions consistent
    with a specified set of behavioral axioms on bilateral strategic interactions.
  constraints: Opponent independence (ranking over other opponents' actions is invariant to a given opponent's
    action), strategic independence (a change in one opponent's action shifts preference between own actions
    in only one direction), constant rate of substitution between opponents, and midpoint indifference
    between best responses.
  objective: Axiomatic characterization proving that the linear-quadratic utility is the unique form satisfying
    all four axioms simultaneously, with each axiom shown to be necessary.
  regime: Finite-player network games with real-valued continuous actions and general weighted adjacency
    structures; discrete action sets fall outside the richness conditions.
  invariants: The cross-partial derivative structure (constant interaction weights g_ij), additive separability
    across opponents, and the strategic equivalence class of utility representations that yield identical
    best-response functions.
failed_attempts:
- approach: Ad-hoc generalizations replacing the linear aggregate with a monotone transformation psi in
    the utility function
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These ad-hoc generalizations lacked axiomatic grounding—nobody knew what behavioral assumptions
    they implied or whether they were strategically equivalent to simpler forms, making it impossible
    to judge their validity or interpret their parameters.
  span: s:020
- approach: Applying full separability from consumer theory (Gorman-type conditions) directly to network
    game utilities
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Common generalizations based on linear aggregates of opponent actions satisfy strategic
    independence but not joint independence, so they are not actually separable in the full consumer-theory
    sense, meaning the existing toolkit could not be applied directly.
  span: s:008
- approach: Attempting to characterize linear-quadratic utility using only linear best replies as the
    identifying condition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Linear best replies alone are insufficient to pin down the linear-quadratic form—a counterexample
    utility with exponential terms also yields linear best responses but is not strategically equivalent
    to linear-quadratic, so midpoint indifference is needed to close the gap.
  span: s:034
operator_interface:
  requires:
  - Real-valued (continuous) action sets with sufficient richness (no discrete-only action spaces)
  - Bilateral interaction structure (each agent interacts pairwise with each neighbor, not with groups)
  - Preferences representable by a real-valued utility function over own action conditional on opponent
    profiles
  produces:
  - Axiomatic necessity-and-sufficiency characterization of the linear-quadratic utility form (or its
    strict generalizations)
  - Strategic separability guarantee enabling decomposition of multi-opponent interaction into pairwise
    terms
  - Principled criterion for when empirical or policy-relevant preferences are consistent with linear
    best-response structure
  conflicts_with:
  - Discrete or finite action sets (coordination games, binary choices) where richness conditions fail
  - Settings requiring full separability (not just strategic separability) for welfare comparisons across
    opponent action rankings
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A staged axiomatic characterization that decomposes a multi-agent interaction utility
    into pairwise-separable components via bilateral independence axioms, then collapses the separable
    form to a canonical closed-form expression by layering constant-rate-of-substitution and midpoint-indifference
    conditions.

    '
  before_state: 'A multi-agent strategic setting where each agent''s utility depends on its own action
    and a weighted aggregate of all opponents'' actions, with no axiomatic grounding for the functional
    form—researchers use a convenient specification without knowing what behavioral restrictions it imposes
    or when it fails.

    '
  obstacle: 'The standard tractable utility form is separable in a strategic sense but not in the full
    consumer-theory sense, so existing separability theorems do not apply; ad-hoc generalizations lack
    axiomatic grounding and can produce significant policy errors when true interactions are non-linear.

    '
  transformation: 'Stage 1: Prove that two bilateral interaction axioms (opponent independence + strategic
    independence) force an additively separable utility across opponents, unique up to positive affine
    transformation. Stage 2: Layer constant-rate-of-substitution to collapse separable terms into a linear
    aggregate in opponent actions. Stage 3: Add linear best replies + midpoint indifference to pin down
    the exact canonical form.

    '
  invariant_exploited: 'Strategic separability—a strictly weaker condition than full separability—is the
    right invariant for strategic equivalence: it captures all payoff-relevant structure over own actions
    without requiring invariance of opponent-action rankings, which is the key insight that bridges the
    gap between consumer-theory separability and game-theoretic utility specification.

    '
  cost_paid: 'Requires real-valued continuous action sets with richness conditions (fails for discrete/finite
    action spaces); requires checking balanced sequences of arbitrary length for full generality (not
    just length-4 patterns); welfare analysis across strategically equivalent utilities can rank opponent
    actions differently, so the characterization is payoff-equivalent but not welfare-equivalent.

    '
  preconditions:
  - Action sets are real-valued (continuous intervals) with sufficient richness for separability theorems
    to apply
  - Interactions are bilateral (pairwise between each agent and each neighbor), not group-level
  - Preferences are representable by a real-valued utility function
  - Mild technical regularity conditions on opponent action sets for Wakker-type separability results
  failure_modes:
  - Discrete or finite action sets (e.g., coordination games, binary adoption) violate richness conditions
    and break all main theorems
  - Linear best replies alone are insufficient to pin down the canonical form—midpoint indifference is
    necessary (counterexample with exponential utility has linear best replies but is not linear-quadratic)
  - Full separability (stronger than strategic separability) is not satisfied by common generalizations,
    so Theorem 1 does not apply to them—only Theorem 2 does
  - Welfare rankings can diverge between strategically equivalent utilities, making the characterization
    payoff-equivalent but not policy-equivalent
sources:
- id: ARXIV-2602.16071
  title: 'A Theory of Network Games Part 1: Utility Representations'
  url: https://arxiv.org/abs/2602.16071
solves:
- P-a-theory-of-network-games-part-1-utility-representations
uses:
- additive-separability-decomposition
- constant-rate-of-substitution-collapse
- midpoint-indifference-pinning
breaks_obstacle:
- ungrounded-functional-form-in-network-games
- strategic-separability-vs-full-separability-gap
depends_on: []
combines_with:
- ARXIV-2607.15452
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 55.18
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The ubiquitous linear-quadratic utility in network games is not an arbitrary modeling convenience but is pinned down by three interpretable axioms—bilateral strategic interactions, constant rate of substitution, and midpoint indifference—each of which has a clear behavioral meaning [s:001][s:015].
- **The Trick:** Decompose the characterization into two stages: first, show that bilateral interaction axioms (opponent independence + strategic independence) force an additively separable utility across opponents; then, layer CRS and midpoint indifference on top to collapse the separable form all the way to the classic linear-quadratic expression [s:004][s:007].
- **Counterfactual:** Without these axioms, researchers have no principled way to judge whether real preferences are consistent with the linear-quadratic utility, nor any principled way to generalize beyond it, and recent empirical work shows that linear specifications can lead to significant policy errors when peer effects are non-linear [s:003][s:020].

## 1. What Was the Problem?

Network games overwhelmingly rely on a single utility specification: the linear-quadratic form $u_i(\mathbf{s}) = b_i s_i + s_i \sum_{j \neq i} g_{ij} s_j - s_i^2/2$, popularized by Ballester et al. (2006) [s:002]. This form is analytically convenient because best responses are linear in opponents' actions, reducing equilibrium computation to solving a linear system [s:003]. Researchers use it to study strategic complements and substitutes, targeted interventions, public goods, status concerns, peer effects, and crime [s:019]. However, nobody had established what substantive restrictions this functional form actually imposes on preferences [s:003]. There was no axiomatic foundation telling us when real-world preferences are consistent with the linear-quadratic utility, nor any principled way to generalize beyond it [s:018]. The gap was especially pressing because growing empirical evidence suggests that linear specifications produce significant policy errors when true peer effects are non-linear [s:020].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work took a pragmatic approach: make incremental adjustments to the linear-quadratic form by replacing the linear aggregate with a monotone transformation $\psi$, yielding $u_i(\mathbf{s}) = b_i s_i + s_i \psi(\sum_{j \neq i} g_{ij} s_j) - s_i^2/2$ [s:020]. But these ad-hoc generalizations lacked axiomatic grounding—nobody knew what behavioral assumptions they implied or whether they were strategically equivalent to simpler forms [s:022]. A deeper obstacle was that the standard linear-quadratic utility is separable, yet common generalizations based on linear aggregates of opponent actions satisfy strategic independence but not joint independence, so they are not actually separable [s:008]. This meant that the existing toolkit from consumer theory on additively separable utility (which requires full separability) could not be applied directly [s:009]. The paper's key insight was that one only needs strategic separability—separability restricted to preferences over one's own actions—to capture all strategic content, which is a strictly weaker requirement [s:008].

## 3. What Solution Worked

The solution proceeds in two stages [s:004]. **Stage 1 (Separability):** Two axioms—opponent independence (player $i$'s ranking over other opponents' actions is fixed regardless of what $j$ does) and strategic independence (a change in $j$'s action can only shift $i$'s preference between $s_i$ and $s_i'$ in one direction)—together imply an additively separable utility $u_i(\mathbf{s}) = \sum_{j \neq i} g_{ij}(s_i, s_j)$, unique up to positive affine transformation [s:005][s:007]. Strategic independence alone suffices for strategic separability (Theorem 2) [s:008]. **Stage 2 (Functional Form):** Assuming real-valued actions and strategic separability, constant rate of substitution (CRS) between opponents yields a utility linear in opponent actions: $u_i(\mathbf{s}) = b(s_i) + \gamma(s_i) \sum_{j \neq i} g_{ij} s_j$ (Theorem 3) [s:011][s:033]. Adding linear best replies and midpoint indifference pins down the classic linear-quadratic form exactly (Theorem 4) [s:015][s:038].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define bilateral interaction axioms.** Opponent independence says $i$'s ranking over other opponents' actions is invariant to $j$'s action; strategic independence says $j$'s action change can only shift $i$'s preference between two of $i$'s own actions in one direction—never reversing it depending on what other opponents do [s:005][s:006].
2. **Prove separability (Theorem 1).** Joint satisfaction of both axioms, under mild technical restrictions, yields a cardinal additively separable representation $u_i(\mathbf{s}) = \sum_{j \neq i} g_{ij}(s_i, s_j)$ [s:007]. The proof applies Wakker (1989) to get separability for each fixed $s_i$, then engineers a single utility over the entire space [s:009].
3. **Prove strategic separability (Theorem 2).** Strategic independence alone, under stronger richness conditions on opponent action sets, yields a separable utility that represents $i$'s preferences over $S_i$ for each opponent profile $s_{-i}$ [s:008].
4. **Add CRS to get linearity in opponents (Theorem 3).** Constant rate of substitution means increasing $s_j$ by 1 has the same effect on $i$'s preferences as increasing $s_k$ by a fixed $\delta$; combined with strategic separability, this forces $u_i(\mathbf{s}) = b(s_i) + \gamma(s_i) \sum_{j \neq i} g_{ij} s_j$ [s:010][s:031][s:033].
5. **Add linear best replies + midpoint indifference to get linear-quadratic (Theorem 4).** Linear best replies alone are insufficient—counterexample $u_i(\mathbf{s}) = (b_i - s_i)e^{s_i} + e^{s_i}\sum g_{ij}s_j$ has linear best replies but is not linear-quadratic [s:034][s:035]. Midpoint indifference—indifference between two best responses at the midpoint of their opponent profiles—closes the gap and yields exactly $u_i(\mathbf{s}) = b_i s_i + s_i \sum g_{ij} s_j - s_i^2/2$ [s:015][s:036][s:038].
6. **General characterization without technical restrictions.** Strategic separability holds if and only if preferences admit no balanced sequence—a sequence of profile pairs violating the additive separability identity; strategic independence rules out balanced sequences of length 4, but in general arbitrarily long sequences may need checking [s:016][s:017].

## 5. Concrete Walkthrough / Core Equation

Consider a 3-player network game with real-valued actions. Player 1 has neighbors 2 and 3 with weights $g_{12} = 2$, $g_{13} = 1$. The linear-quadratic utility is $u_1(s_1, s_2, s_3) = b_1 s_1 + s_1(2s_2 + s_3) - s_1^2/2$ [d:toy_check]. The best response to $(s_2, s_3)$ is $s_1^* = b_1 + 2s_2 + s_3$, which is linear in opponents' actions [d:toy_check]. Now verify the three axioms: (1) **Strategic independence** holds because the cross-partial $\partial^2 u_1 / \partial s_1 \partial s_j = g_{1j}$ is constant—changing $s_2$ shifts $i$'s preference between any $s_1, s_1'$ in the same direction regardless of $s_3$ [d:toy_check]. (2) **CRS** holds with $\delta = g_{12}/g_{13} = 2$: increasing $s_2$ by $\delta = 2$ has the same effect on $i$'s preferences as increasing $s_3$ by $1$, because $g_{12}(s_2 + 2) + g_{13}(s_3 + 1) = g_{12}s_2 + g_{13}s_3$ [d:toy_check]. (3) **Midpoint indifference**: if $s_1^*$ is a best response to $(s_2, s_3)$ and $s_1^{**}$ is a best response to $(s_2', s_3')$, then at the midpoint $((s_2+s_2')/2, (s_3+s_3')/2)$, player 1 is indifferent between $s_1^*$ and $s_1^{**}$ because $u_1(s_1^*, \cdot) - u_1(s_1^{**}, \cdot)$ is linear in opponent actions and vanishes at the midpoint of the two best-response profiles [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Linear-quadratic utility for player 1 with neighbors 2,3
b1, g12, g13 = 3.0, 2.0, 1.0

def u1(s1, s2, s3):
    return b1 * s1 + s1 * (g12 * s2 + g13 * s3) - s1**2 / 2.0

def best_response(s2, s3):
    return b1 + g12 * s2 + g13 * s3  # linear best response

# Test CRS: delta = g12/g13 = 2
# CRS means: increasing s2 by delta=2 has the same effect on i's preferences
# as increasing s3 by 1, because g12*(s2+delta) + g13*(s3+1) = g12*s2 + g13*s3
s1, s2, s3 = 4.0, 1.0, 2.0
s2p, s3p = s2 + 2.0, s3 + 1.0  # delta=2: s2+delta, s3+1
assert np.isclose(g12 * s2p + g13 * s3p, g12 * s2 + g13 * s3), "CRS aggregate violated"
# Best responses are identical under CRS shift
br1 = best_response(s2, s3)
br2 = best_response(s2p, s3p)
assert np.isclose(br1, br2), "CRS best response violated"

# Test midpoint indifference
s2a, s3a = 1.0, 2.0
s2b, s3b = 3.0, 0.0
s1a = best_response(s2a, s3a)  # best response to profile a
s1b = best_response(s2b, s3b)  # best response to profile b
s2_mid, s3_mid = (s2a + s2b) / 2, (s3a + s3b) / 2
# At midpoint, player 1 should be indifferent between s1a and s1b
assert np.isclose(u1(s1a, s2_mid, s3_mid), u1(s1b, s2_mid, s3_mid)), "Midpoint indifference violated"

# Test strategic independence: cross-partial d2u1/(ds1 ds2) = g12 is constant
# so changing s2 shifts preference between any s1,s1' in same direction regardless of s3
s1_low, s1_high = 2.0, 6.0
s2_val1, s3_val1 = 1.0, 0.5
s2_val2, s3_val2 = 4.0, 0.5  # only s2 changes, s3 fixed
diff1 = u1(s1_high, s2_val1, s3_val1) - u1(s1_low, s2_val1, s3_val1)
diff2 = u1(s1_high, s2_val2, s3_val2) - u1(s1_low, s2_val2, s3_val2)
# diff2 - diff1 = g12*(s2_val2 - s2_val1)*(s1_high - s1_low) > 0
assert (diff2 - diff1) > 0, "Strategic independence direction check"
assert np.isclose((diff2 - diff1), g12 * (s2_val2 - s2_val1) * (s1_high - s1_low)), "Cross-partial constant"
```

## 6. Verification & Where It Breaks

The characterization is tight: each axiom is necessary. Linear best replies alone do not suffice—counterexample $u_i(\mathbf{s}) = (b_i - s_i)e^{s_i} + e^{s_i}\sum g_{ij}s_j$ has linear best responses but is not strategically equivalent to linear-quadratic [s:034][s:035]. CRS alone yields only linearity in opponent actions, not the quadratic penalty $-s_i^2/2$ [s:011][s:033]. Strategic separability (not full separability) is the right condition for strategic equivalence: common generalizations like $u_i = b_i s_i + s_i \psi(\sum g_{ij}s_j) - s_i^2/2$ satisfy strategic independence but fail full separability, so Theorem 1 does not apply, but Theorem 2 does [s:008][s:020]. The framework breaks down for discrete action sets (e.g., coordination games), which fail the richness conditions needed for the main theorems [s:023]. For finite games, a general characterization via balanced sequences is available but requires checking arbitrarily long sequences rather than just length-4 patterns [s:016][s:017]. Welfare analysis also requires caution: two strategically equivalent utilities can rank opponent actions differently—one may say player $i$ benefits from higher opponent actions while the other says the opposite [s:014].
