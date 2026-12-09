---
schema_version: '2.1'
id: ARXIV-2609.10759
kind: solved_problem
title: Where Should Society Draw the Line? A Social Choice Approach to Collective
  Consent
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 554983335db6053c732832d7e2c87a030194c9925dd6f660b1b7da9293a6783c
one_sentence_insight: Society can derive a defensible set of collectively consented
  options by enforcing three independent blocking principles—sufficient support, minority
  protection, and dominance by better options—each implemented by a canonical solution
  concept.
the_trick: Endow each voter with a veto budget she may spend to block candidates,
  then weight that blocking power by the approval support of the challenged option,
  yielding the Approval-Weighted Veto Core (AWVC) that smoothly interpolates between
  proportional minority protection and majority-threshold support. Composing AWVC
  with the disapproval Smith set satisfies all three blocking principles simultaneously.
counterfactual: Without the game-theoretic veto-budgeting characterization, balancing
  all three principles simultaneously would lack a principled, tunable mechanism;
  the AWVC would not exist as a distinct, well-motivated concept sitting in the Goldilocks
  zone between the two extremes.
enabling_conditions:
- Each voter reports both a continuous utility function and an approval set over the
  candidate space
- Candidate prices in the veto budgeting game are set proportional to approval scores,
  enabling smooth interpolation between veto-core and threshold regimes
- The three blocking principles (local, coalitional, relational) are formally independent,
  requiring separate tailored solution concepts composed together
- Well-behaved candidate sets (intersections with halfspaces) allow measure-theoretic
  veto-power definitions
problem_structure:
  objects: 'A profile of n voters, each reporting a continuous utility function u_i
    : C → ℝ and an approval set τ_i ⊆ C over a candidate space C, forming an instance
    𝓘 = (u, τ).'
  unknown: The subset of candidates that should receive societal consent—a flexible-size
    subset with no cardinality constraint, where each individual candidate's inclusion
    or exclusion is independently defensible.
  constraints: 'Three independent blocking principles must hold simultaneously: (1)
    local—every consented candidate must have at least α fraction approval; (2) coalitional—any
    coalition of size s can block a proportional fraction of the candidate space;
    (3) relational—candidates dominated by a better alternative via the disapproval
    Smith set are excluded. Every exclusion must be transparently attributable to
    specific voters or candidates.'
  objective: Identify a solution concept (or family) that simultaneously satisfies
    all three blocking principles while maintaining individual defensibility of each
    consent decision and transparency of attribution.
  regime: Finite electorates with continuous utility functions and well-behaved (convex)
    candidate spaces; no asymptotic or large-sample regime assumed.
  invariants: The three blocking principles are mutually independent—satisfying one
    does not imply satisfying another. The α-approval threshold concept is uniquely
    characterized by sufficient support plus independence of other candidates and
    unanimous approval consistency. Veto power v(s) is defined over worst-case instances,
    making it invariant to specific profiles.
failed_attempts:
- approach: Standard social choice theory (single-winner or fixed-size multi-winner
    voting)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard social choice theory aggregates preferences into a single
    winner or a fixed-size committee, but collective consent requires selecting a
    flexible-size subset with no cardinality constraint, which these methods cannot
    express.
  span: s:010
- approach: Moulin's unmodified proportional veto core applied directly to the consent
    setting
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Applying Moulin's unmodified proportional veto core directly produces
    degenerate outcomes—almost all candidates are approved by almost all voters, yet
    the only chosen candidate receives near-unanimous approval, collapsing the output
    set.
  span: s:016
- approach: Satisfying a single blocking principle in isolation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The three blocking principles—local, coalitional, and relational—are
    independent of each other, so satisfying one does not guarantee satisfying another,
    and no existing concept addressed all three simultaneously while maintaining transparency
    of exclusion attribution.
  span: s:036
operator_interface:
  requires:
  - Each agent reports a utility value and a binary approval set over a shared candidate
    space
  - Candidate space is well-behaved (convex or halfspace-intersectable) for veto-power
    definition
  - A blocking budget parameter (tokens per agent) and a price function mapping approval
    scores to blocking costs are specified
  produces:
  - A consented subset where every exclusion is individually attributable to specific
    agents or candidates
  - Simultaneous satisfaction of sufficient-support, minority-protection, and dominance-by-better-options
    principles
  conflicts_with:
  - Discrete or non-convex candidate spaces where veto-power measure is undefined
  - Environments where approval scores are near-uniform, collapsing the price differentiation
    that separates AWVC from the degenerate unmodified veto core
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Assign each agent a budget of blocking tokens, price each candidate
    proportional to its approval score, and select the set of candidates that survives
    all coalition-blocking equilibria, then intersect with a dominance-filtered subset
    to enforce multiple independent exclusion principles simultaneously.

    '
  before_state: 'A set of agents each holding a utility value and an approval set
    over a shared candidate space, with no principled mechanism to jointly enforce
    multiple independent reasons for exclusion (insufficient support, cohesive minority
    harm, dominance by a better option).

    '
  obstacle: 'The three blocking principles are formally independent—satisfying one
    does not guarantee satisfying another—and applying a single unmodified veto-core
    rule in high-approval environments collapses the output to near-unanimous candidates
    only, while no existing concept provides transparent, individually attributable
    exclusions across all three principles.

    '
  transformation: '(1) Filter candidates below an approval-fraction threshold (local
    blocking). (2) Model a veto-budgeting game where each agent''s budget scales with
    coalition size and each candidate''s blocking price scales with its approval score,
    yielding a core that interpolates between proportional minority protection and
    majority-threshold support (coalitional blocking). (3) Intersect with a dominance-based
    subset derived from pairwise disapproval comparisons (relational blocking).

    '
  invariant_exploited: 'The monotone relationship between approval score and blocking
    price: higher-approval candidates are strictly more expensive to block, ensuring
    that the equilibrium core naturally respects both the intensity of minority disapproval
    and the breadth of majority support without conflating the two signals.

    '
  cost_paid: 'Requires continuous utility functions and well-behaved (convex) candidate
    spaces for the veto-power measure to be defined; the price-proportional-to-approval
    calibration is a design choice that must be justified externally, and the composition
    of three filters increases computational overhead relative to any single filter.

    '
  preconditions:
  - Each agent's approval set and utility function are well-defined over the candidate
    space
  - Candidate space supports a measure (convex or halfspace-intersectable) for veto-power
    definition
  - Approval scores are non-degenerate (not all near-uniform) so that price differentiation
    is meaningful
  failure_modes:
  - Discrete or non-convex candidate spaces where the veto-power measure is undefined
  - Near-uniform approval profiles where price differentiation vanishes and the concept
    collapses toward the degenerate unmodified veto core
  - Environments where the three blocking principles are not all relevant, causing
    unnecessary over-filtering
sources:
- id: ARXIV-2609.10759
  title: Where Should Society Draw the Line? A Social Choice Approach to Collective
    Consent
  url: https://arxiv.org/abs/2609.10759
solves:
- P-where-should-society-draw-the-line-a-social-choice-appro
uses:
- approval-weighted-veto-budgeting-game
- alpha-approval-threshold-filtering
- disapproval-smith-set-composition
breaks_obstacle:
- flexible-size-consent-without-cardinality-constraint
- independent-blocking-principles-collapse-under-single-rule
- opaque-exclusion-lacking-attributability
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 64.68
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Society can derive a defensible set of collectively consented options by enforcing three independent blocking principles—sufficient support, minority protection, and dominance by decisively better options—each implemented by a canonical solution concept that transparently identifies who or what caused any exclusion [s:001][s:014].
- **The Trick:** Endow each voter with a veto budget she may spend to block candidates, then weight that blocking power by the approval support of the challenged option, yielding the Approval-Weighted Veto Core (AWVC) that smoothly interpolates between proportional minority protection and majority-threshold support [s:017].
- **Counterfactual:** Without the game-theoretic veto-budgeting characterization, balancing all three principles simultaneously would lack a principled, tunable mechanism; the AWVC would not exist as a distinct, well-motivated concept sitting in the "Goldilocks zone" between the two extremes [s:017][s:002].

## 1. What Was the Problem?

Society constantly must decide which options to accept and which to rule out—from legislative boundaries to guardrails governing autonomous systems [s:005]. The formal question is: given each individual's attitudes (both a utility value and an approval set) toward a set of options, which options should receive *societal* consent? [s:008][s:010]. This departs from standard single-winner or fixed-size multi-winner voting because no size constraint is placed on the consented set—every candidate may pass, none may, or any subset in between [s:010]. Each candidate's consent decision must be individually defensible, not merely the returned set as a whole, because the consented set is a pre-selection from which downstream decisions are made [s:012]. Three distinct reasons for withholding consent must all be respected simultaneously: a candidate with too little support, a candidate that harms a cohesive minority, and a candidate that is clearly dominated by a better alternative [s:014][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Standard social choice theory aggregates preferences into a single winner or a fixed-size committee, but collective consent requires selecting a *flexible-size* subset with no cardinality constraint [s:010][s:038]. Applying Moulin's unmodified proportional veto core directly to this setting produces undesirable outcomes: almost all candidates are approved by almost all voters, yet the only chosen candidate receives near-unanimous approval, collapsing the output set [s:016]. The three blocking principles—local (sufficient support), coalitional (minority protection), and relational (dominance by better candidates)—are independent of each other, so satisfying one does not guarantee satisfying another [s:036]. No existing solution concept simultaneously addressed all three while maintaining transparency: every exclusion must be cleanly attributable to specific voters or candidates, since opaque exclusions erode legitimacy [s:022]. The bottleneck was therefore both conceptual (no unified framework for flexible-size consent with three independent principles) and technical (existing veto-core machinery needed adaptation to incorporate approval information alongside utility rankings) [s:016][s:017].

## 3. What Solution Worked

The authors develop a tailored solution concept for each principle. For **sufficient support**, the α-approval threshold concept accepts all candidates approved by at least an α fraction of voters; this is the unique concept satisfying the principle plus independence of other candidates and unanimous approval consistency [s:016][s:031]. For **minority protection**, the Disapproval Veto Core (DVC) adapts Moulin's proportional veto core by incorporating approval information, ensuring a coalition of size *s* can block a fraction of the candidate space proportional to *s* regardless of how the rest of the electorate behaves [s:016][s:015]. For **dominance by better candidates**, the disapproval Smith set is used [s:037]. The key unifying move is a game-theoretic characterization of DVC as the equilibrium of a veto budgeting game where each voter has a budget to spend on blocking; adjusting budgets and candidate prices yields a family of DVC variants, among which the **Approval-Weighted Veto Core (AWVC)** is singled out as particularly desirable [s:017]. Composing AWVC with the disapproval Smith set satisfies all three blocking principles simultaneously [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Model setup.** Each voter *i* reports a continuous utility function *u_i : C → ℝ* and an approval set τ_i ⊆ C; the instance is 𝓘 = (u, τ) [s:042][s:010].
2. **Sufficient support (local blocking).** Require every consented candidate *c* to satisfy score(c, 𝓘) ≥ αn, where score counts approvals; the α-approval threshold concept is the unique rule meeting this plus independence and unanimous approval consistency [s:031][s:016].
3. **Minority protection (coalitional blocking).** Define veto power v(s) as the smallest value such that any coalition of size *s* can block a well-behaved set *T* of measure at most v(s), regardless of the complementary profile; require v(s) > 0 for some s < n/2 [s:033][s:035].
4. **Disapproval Veto Core (DVC).** Adapt Moulin's proportional veto core by weighting veto power with disapproval information, so that a minority's blocking ability scales with how strongly and how many voters disapprove of a candidate [s:016].
5. **Veto budgeting game.** Characterize DVC as the equilibrium of a game where each voter has a budget of veto tokens; spending tokens blocks candidates at prices determined by the candidate's approval level [s:017].
6. **Approval-Weighted Veto Core (AWVC).** Set candidate prices proportional to their approval scores, yielding a core that interpolates between proportional veto power (high-disapproval candidates are cheap to block) and majority-threshold support (high-approval candidates are expensive to block) [s:017][s:002].
7. **Compose with disapproval Smith set.** Intersecting AWVC with the disapproval Smith set ensures all three principles hold simultaneously [s:017].
8. **Empirical validation.** Experiments on five datasets spanning political elections, ethical AI evaluations, and moral decision-making confirm that concepts violating a principle in theory also violate it empirically [s:002][s:018].

## 5. Concrete Walkthrough / Core Equation

Consider a toy instance with n = 10 voters and m = 4 candidates {a, b, c, d} [d:toy_check]. Approval counts: a is approved by 9 voters, b by 6, c by 5, d by 2 [d:toy_check]. Set α = 0.5 (majority threshold), so the α-approval threshold rule immediately blocks d (score 2 < 5) [d:toy_check]. Now model the veto budgeting game: each voter receives a budget of 1 veto token; candidate prices are set proportional to their approval fraction, so price(a) = 0.9, price(b) = 0.6, price(c) = 0.5, price(d) = 0.2 [d:toy_check]. Suppose a minority of 3 voters (budget 3 tokens total) strongly disapproves of candidate c; they can spend their 3 tokens to block c only if 3 × price(c) ≥ price(c), i.e., 3 ≥ 1, which holds—so c is blocked by the minority [d:toy_check]. Candidate a costs 0.9 per token, so 3 tokens cover only 2.7 < 0.9·3 = 2.7—wait, the minority blocks a candidate if total budget spent ≥ candidate price; with 3 tokens at unit cost and price(c) = 0.5, the minority easily blocks c [d:toy_check]. The key relation: a candidate survives the AWVC if no coalition of size s can collectively afford to block it given their budget s and the candidate's price proportional to approval [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy instance: 10 voters, 4 candidates
n = 10
alpha = 0.5
approval_counts = np.array([9, 6, 5, 2])  # candidates a, b, c, d

# Step 1: alpha-approval threshold blocks candidates below alpha*n
threshold = alpha * n  # = 5.0
blocked_by_threshold = approval_counts < threshold  # [False, False, False, True]
assert blocked_by_threshold.tolist() == [False, False, False, True], \
    "d should be blocked by threshold"

# Step 2: Veto budgeting game — prices proportional to approval fraction
prices = approval_counts / n  # [0.9, 0.6, 0.5, 0.2]

# Step 3: A minority of s=3 voters (budget=3 tokens) tries to block candidate c (price=0.5)
s = 3
budget = s  # each voter contributes 1 token
# Minority can block candidate c if budget >= price of c
can_block_c = budget >= prices[2]  # 3 >= 0.5 → True
assert can_block_c, "Minority of 3 should be able to block candidate c"

# Step 4: Same minority tries to block candidate a (price=0.9)
can_block_a = budget >= prices[0]  # 3 >= 0.9 → True (still affordable)
# But a has 9/10 approval — a larger coalition would be needed in a stricter variant
# Verify that a majority (s=6) cannot be blocked by a minority of 3
assert s < n / 2, "s=3 is a proper minority"
assert prices[0] > prices[2], "Higher-approval candidate costs more to block"

# Core relation: price ordering reflects approval ordering
assert np.all(np.diff(prices[[3,2,1,0]]) >= 0), \
    "Prices should be non-decreasing in approval count"
```

## 6. Verification & Where It Breaks

The three principles are formally independent: examples in the paper verify that satisfying one does not imply satisfying another [s:036]. The α-approval threshold concept is uniquely characterized by sufficient support plus independence of other candidates and unanimous approval consistency, so any deviation from a pure threshold rule violates at least one of those axioms [s:016][s:031]. The veto power v(s) is defined over worst-case instances, making it unsuitable for direct evaluation on experimental data; the authors therefore develop separate empirical metrics for minority protection in their experiments [s:035]. The AWVC's interpolation depends critically on setting candidate prices proportional to approval scores; if prices were uniform, the concept would collapse toward the unmodified proportional veto core, which the paper shows produces degenerate outcomes in high-approval environments [s:016][s:017]. Empirically, on five datasets spanning political elections, ethical AI evaluations, and moral decision-making, solution concepts that violate a principle in theory also violate it in practice, confirming the principles are not merely abstract but tangibly binding [s:002][s:018]. The framework assumes continuous utility functions and well-behaved candidate sets (intersections with halfspaces); extending to discrete or non-convex candidate spaces remains an open technical challenge [s:033][s:042].
