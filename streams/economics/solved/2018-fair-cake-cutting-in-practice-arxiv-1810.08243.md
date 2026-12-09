---
schema_version: '2.1'
id: ARXIV-1810.08243
kind: solved_problem
title: Fair Cake-Cutting in Practice
year: 2018
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f167211cd9973f374fd40bf0a5007e5a031a65cd01b246b012774104ce8f3335
one_sentence_insight: Envy-free cake-cutting procedures like Selfridge-Conway produce
  significantly less envy in real human behavior than proportional-only procedures,
  despite all being theoretically manipulable.
the_trick: Run controlled laboratory experiments comparing theoretical fairness guarantees
  against actual strategic behavior of real humans, revealing that envy-free procedures
  are less frequently manipulated and generate substantially less envy than proportional
  counterparts. The key mechanism is measuring the gap between theoretical manipulability
  and observed manipulation frequency, showing that non-strategic behavior dominates
  in envy-free procedures while proportional-only procedures consistently produce
  envy in practice.
counterfactual: Without empirical testing, one might reject envy-free procedures entirely
  because strategic misrepresentation can theoretically eliminate envy-freeness guarantees
  at Nash equilibrium, or conversely accept them uncritically based solely on their
  mathematical properties without knowing whether real humans actually exploit their
  vulnerabilities.
enabling_conditions:
- Controlled laboratory experiments with incentive-compatible payoffs across multiple
  rounds enabling learning
- Comparison of both envy-free and proportional-only procedures under identical experimental
  conditions
- Measurement of both manipulation frequency and resulting envy outcomes to bridge
  theory and behavior
- Sufficient sample sizes (133 and 114 subjects) to detect statistically significant
  differences across procedures
problem_structure:
  objects: A divisible good (cake) represented as interval [0,1], partitioned among
    n agents, each possessing a private valuation function v_i mapping subintervals
    to real values normalized so v_i(0,1)=1.
  unknown: The actual frequency of envy and manipulation when real humans use envy-free
    versus proportional-only cake-cutting procedures in repeated interactive settings.
  constraints: All considered procedures are not strategy-proof; strategic misrepresentation
    can produce envy even in envy-free procedures at Nash equilibrium; envy-freeness
    is strictly stronger than proportionality for n>2 agents; procedures range from
    simple (cut-and-choose) to complex (Selfridge-Conway).
  objective: Determine whether envy-free procedures generate measurably less envy
    in practice than proportional-only procedures despite their shared vulnerability
    to strategic manipulation.
  regime: Finite-agent (2–4 agents), finite-round (7 rounds) laboratory setting with
    real human subjects possessing heterogeneous or uniform valuations.
  invariants: Proportionality guarantee (each agent receives at least 1/n by her own
    valuation) holds across all tested procedures; envy-freeness guarantee holds only
    for 2ACC, 2SCC, and 3SC under non-strategic play; valuation normalization v_i(0,1)=1
    is preserved.
failed_attempts:
- approach: Pure theoretical analysis of envy-free procedures without empirical validation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Theoretical literature showed envy-free procedures like Selfridge-Conway
    guarantee envy-free allocations only under non-strategic play, but strategic misrepresentation
    can produce envy even as a Nash equilibrium outcome, leaving no way to predict
    whether real humans would actually exploit these vulnerabilities without empirical
    data.
  span: s:009
- approach: Assuming all procedures are equally manipulable and therefore equally
    fair in practice
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without empirical testing, the theoretical manipulability of all
    procedures appeared identical, but real human behavior revealed that Selfridge-Conway
    uniquely exhibited non-strategic behavior more frequently than manipulation, making
    it impossible to distinguish which procedures actually performed more fairly without
    controlled experiments.
  span: s:007
- approach: Relying on Nash equilibrium predictions to determine whether agents would
    manipulate procedures
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Nash equilibrium analysis predicted that strategic behavior could
    eliminate envy-freeness guarantees, but real humans in repeated rounds did not
    converge to equilibrium strategies; instead they used incorrect heuristics, with
    70-76% of agents in two-agent procedures making manipulations clearly harmful
    to themselves, a regime where equilibrium predictions break down entirely.
  span: s:019
operator_interface:
  requires:
  - A set of procedures with known theoretical fairness guarantees (proportional vs.
    envy-free) on a divisible resource
  - Human subjects with heterogeneous private valuations over the resource
  - Incentive-compatible payoff structure enabling repeated-round learning
  produces:
  - Empirical ranking of procedures by realized envy frequency under strategic behavior
  - Quantified gap between theoretical fairness guarantee and observed fairness outcome
  conflicts_with:
  - Procedures whose complexity exceeds human learning capacity, preventing convergence
    to any stable behavioral pattern
  - Settings where agents cannot observe or learn opponents' valuations across rounds
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Empirically evaluate whether procedurally guaranteed fairness properties
    of a multi-agent allocation mechanism survive strategic manipulation by bounded-rational
    participants in repeated interactive rounds.

    '
  before_state: 'A set of allocation procedures with known theoretical fairness guarantees
    (e.g., proportionality, envy-freeness) but no empirical evidence on whether real
    agents'' strategic behavior preserves or destroys those guarantees.

    '
  obstacle: 'Theoretical fairness guarantees hold only under non-strategic (honest)
    reporting; strategic misrepresentation can break guarantees even at Nash equilibrium,
    and without empirical data one cannot determine whether the gap between theoretical
    and realized fairness is large enough to invalidate the procedure''s practical
    value.

    '
  transformation: 'Run controlled multi-round experiments with incentive-compatible
    payoffs, measuring (a) frequency of strategic deviation from prescribed behavior,
    (b) realized envy or fairness violations in resulting allocations, and (c) cross-procedure
    comparison of these metrics across mechanisms with different theoretical guarantees.

    '
  invariant_exploited: 'The strict ordering of fairness notions (envy-freeness implies
    proportionality for n≥2 agents) provides a measurable hierarchy: if procedures
    with a stronger theoretical guarantee consistently produce fewer realized violations,
    the guarantee has empirical content despite manipulability.

    '
  cost_paid: 'Requires human-subject experiments with sufficient sample size and repeated
    rounds; results are bounded by the specific population, payoff structure, and
    number of rounds tested; learning heuristics may be suboptimal, conflating mechanism
    quality with subject rationality.

    '
  preconditions:
  - At least two distinct procedures with provably different fairness guarantees are
    available for comparison
  - Agents have heterogeneous private valuations over a divisible resource
  - Repeated interaction allows agents to observe outcomes and adapt behavior
  - Payoff structure rewards agents proportionally to their perceived value of allocated
    shares
  failure_modes:
  - When procedure complexity exceeds human cognitive capacity, manipulation patterns
    become unpredictable and learning does not converge
  - When agents use systematically incorrect heuristics, observed envy may reflect
    heuristic failure rather than mechanism failure
  - When the number of rounds is too small, learning effects dominate and results
    do not reflect steady-state behavior
  - When all compared procedures share the same theoretical guarantee level, the empirical
    comparison lacks a discriminating axis
sources:
- id: ARXIV-1810.08243
  title: Fair Cake-Cutting in Practice
  url: https://arxiv.org/abs/1810.08243
solves:
- P-fair-cake-cutting-in-practice
uses:
- controlled_lab_experiment_with_incentive_compatible_payoffs
- cross_procedure_comparative_fairness_measurement
breaks_obstacle:
- theoretical_vs_actual_fairness_gap
- strategic_manipulation_undermining_guarantees
depends_on: []
combines_with:
- ARXIV-2112.05632
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 57.68
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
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
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Envy-free cake-cutting procedures like Selfridge-Conway produce significantly less envy in real human behavior than proportional-only procedures, even though all considered procedures are manipulable in theory [s:003][s:016].
- **The Trick:** Run controlled lab experiments comparing theoretical fairness guarantees against actual strategic behavior, revealing that envy-free procedures are less frequently manipulated (non-strategic behavior is consistently more frequent only in Selfridge-Conway) and generate substantially less envy than proportional counterparts [s:016][s:017].
- **Counterfactual:** Without empirical testing, one might reject envy-free procedures entirely because strategic misrepresentation can theoretically eliminate envy-freeness guarantees at Nash equilibrium [s:009], or conversely, accept them uncritically based on their mathematical properties alone [s:007].

## 1. What Was the Problem?

The problem was determining whether envy-free and proportional cake-cutting procedures actually perform fairly when real humans use them, rather than just in theoretical models [s:007]. Two key fairness notions exist: proportionality (every agent gets at least 1/n of the cake by her own valuation) and envy-freeness (no agent prefers another's share over hers) [s:008]. Envy-freeness is strictly stronger than proportionality when more than two agents are involved [s:008]. The critical gap was that while envy-free procedures guarantee envy-free allocations when agents report preferences non-strategically, strategic misrepresentation can produce envy even as a Nash equilibrium outcome [s:009]. The paper needed to answer: do envy-free procedures actually generate less envy in practice despite their vulnerability to manipulation? [s:011]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The theoretical literature had developed envy-free procedures like Selfridge-Conway for three agents, but these procedures are particularly involved and complex [s:009]. The bottleneck was that all considered procedures—2ACC, 2SCC, nDS, nLD, nEP, and 3SC—are not strategy-proof, meaning agents can gain by misrepresenting preferences [s:040]. Prior work showed that envy can rationally emerge in envy-free procedures even when only one agent behaves strategically [s:009]. Without empirical data on whether real humans actually manipulate these procedures and whether such manipulation leads to envy, there was no way to know if envy-free procedures were worth their complexity in real-world applications [s:007]. The question of whether agents could learn opponents' preferences through repeated interaction to manipulate procedures more effectively also remained untested [s:010].

## 3. What Solution Worked

The solution was conducting two controlled laboratory experiments (EXP1 with 133 subjects, EXP2 with 114 subjects) testing multiple cake-cutting procedures across seven rounds [s:014][s:015]. EXP1 had subjects divide cakes against non-strategic automata, while EXP2 had them face real strategic participants [s:014]. The experiments tested procedures for 2 agents (asymmetric cut-and-choose, symmetric cut-and-choose, Dubins-Spanier), 3 agents (Knaster-Banach last diminisher, Dubins-Spanier, Selfridge-Conway), and 4 agents (last diminisher, Dubins-Spanier, Even-Paz) [s:012]. The key finding was that envy-free procedures (2ACC, 2SCC, 3SC) generated significantly less envy than proportional-only procedures (nDS, nLD, nEP), with envy occurring in 4-7% of cases for asymmetric cut-and-choose, 18-24% for symmetric cut-and-choose, and 16-28% for Selfridge-Conway [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the cake-cutting problem formally:** A cake [0,1] divided among n agents, each with valuation function v_i mapping subintervals to values, normalized so v_i(0,1)=1 [s:021][s:024].
2. **Specify procedures with exact rules:** For example, in asymmetric cut-and-choose (2ACC), agent 1 cuts into two equally-valued pieces at x_1 where v_1(0,x_1)=v_1(x_1,1)=1/2, then agent 2 chooses her preferred piece [s:025].
3. **Establish theoretical fairness properties:** All procedures are proportional; 2ACC, 2SCC, and 3SC are envy-free; nDS, nLD, nEP are not envy-free [s:036].
4. **Run repeated rounds with incentive-compatible payoffs:** Subjects play 7 rounds against fixed opponents, getting paid based on how much they value their allocated share, incentivizing learning [s:015].
5. **Measure manipulation frequency and envy outcomes:** Track when subjects deviate from non-strategic behavior and whether resulting allocations contain envy [s:016].
6. **Compare across procedures:** Find that Selfridge-Conway shows consistently more non-strategic behavior than manipulation, and all envy-free procedures generate less envy than proportional-only ones [s:016][s:017].

## 5. Concrete Walkthrough / Core Equation

Consider a 2-agent asymmetric cut-and-choose (2ACC) with a linear valuation cake [d:toy_check]. Agent 1 values the cake uniformly, so she cuts at x_1=0.5 to get two equal halves. Agent 2 also has uniform valuation, so she is indifferent and picks either piece. Both get value 0.5, which is proportional (1/2 each) and envy-free (neither prefers the other's piece). Now consider strategic manipulation: if Agent 1 cuts at x_1=0.4 instead, she gets [0.4,1] with value 0.6, and Agent 2 picks [0,0.4] with value 0.4. Agent 1 gains (0.6 > 0.5) but Agent 2 now envies Agent 1 (0.4 < 0.6), creating envy. This demonstrates how manipulation in an envy-free procedure can break envy-freeness.

```python
# [d:toy_check]
import numpy as np

# Uniform valuation: v(x,y) = y - x
def uniform_valuation(x, y):
    return y - x

# Non-strategic 2ACC: Agent 1 cuts at 0.5
x1_nonstrategic = 0.5
agent1_piece_nonstrategic = (x1_nonstrategic, 1.0)
agent2_piece_nonstrategic = (0.0, x1_nonstrategic)

v1_agent1_nonstrategic = uniform_valuation(*agent1_piece_nonstrategic)
v1_agent2_nonstrategic = uniform_valuation(*agent2_piece_nonstrategic)
v2_agent1_nonstrategic = uniform_valuation(*agent1_piece_nonstrategic)
v2_agent2_nonstrategic = uniform_valuation(*agent2_piece_nonstrategic)

# Verify proportional and envy-free
assert v1_agent1_nonstrategic >= 0.5 and v1_agent2_nonstrategic >= 0.5
assert v1_agent1_nonstrategic >= v1_agent2_nonstrategic
assert v2_agent1_nonstrategic >= v2_agent2_nonstrategic

# Strategic manipulation: Agent 1 cuts at 0.4
x1_strategic = 0.4
agent1_piece_strategic = (x1_strategic, 1.0)
agent2_piece_strategic = (0.0, x1_strategic)

v1_agent1_strategic = uniform_valuation(*agent1_piece_strategic)
v1_agent2_strategic = uniform_valuation(*agent2_piece_strategic)

# Agent 1 gains from manipulation
assert v1_agent1_strategic > v1_agent1_nonstrategic

# But envy emerges: Agent 2 values Agent 1's piece more than her own
assert v1_agent2_strategic < v1_agent1_strategic
```

## 6. Verification & Where It Breaks

The experimental verification shows that all procedures are frequently manipulated (up to 85% for some mechanisms, at least 40% for all) [s:016]. The Selfridge-Conway procedure is the only mechanism where non-strategic behavior is consistently more frequent than manipulation [s:016]. Learning occurs through repeated interaction—agents discover opponents' preferences and use this knowledge to manipulate procedures, which decreases non-strategic behavior and envy but does not always increase payoffs because agents use incorrect heuristics [s:018]. Between 70-76% of agents in two-agent procedures make manipulations clearly harmful to themselves, such as cutting at location x, seeing their partner choose the right piece, then cutting to the left of x in the next round, which guarantees a smaller piece [s:019]. The approach breaks down when procedures become too complex for humans to learn optimal manipulation strategies, or when the learning process itself becomes the dominant behavior rather than fair division [s:018].
