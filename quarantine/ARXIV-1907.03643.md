---
schema_version: '2.1'
id: ARXIV-1907.03643
kind: solved_problem
title: A Mathematical Analysis of an Election System Proposed by Gottlob Frege
year: 2019
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 7556db641170e6d891643242488f995116de4b910483e11cc971ecb89eb99244
one_sentence_insight: Frege's repeated-election method achieves proportional representation by taxing
  winners' accumulated scores, and fixing that tax at one with normalized scores yields even stronger
  guarantees.
the_trick: Each time a candidate wins, their aggregate score is reduced by the floor of the average aggregate
  score across all candidates, which under a fixed electorate converges to the number of voters n after
  a finite number of rounds. Once this cost stabilizes, each candidate's long-run win frequency converges
  exactly to their vote share. The modified method normalizes plurality scores to [0,1] and fixes the
  winning cost at 1 from the start, eliminating the slow initialization phase and guaranteeing bounded
  deviation from proportionality at every finite time step.
counterfactual: Without the cost mechanism, first-past-the-post permanently strands minority voters' ballots—votes
  cast for losing candidates are effectively lost, violating Frege's core principle that no voter's vote
  should be wasted. Without the growing-cost structure, strong candidates who win early face no penalty,
  creating a massive disproportional advantage that can let a 5-vote candidate dominate indefinitely under
  alphabetical tie-breaking.
enabling_conditions:
- Fixed electorate where n_t = n and plurality scores remain constant across rounds
- Aggregate scores accumulate additively across rounds with a deterministic cost subtraction on winners
- Cost of winning is computed as floor(total aggregate score divided by number of candidates), which converges
  to n
- Ties are broken lexicographically, providing a deterministic winner selection rule
problem_structure:
  objects: A set of m candidates competing over a sequence of discrete election rounds t, each with plurality
    scores π_j cast by n voters, and aggregate scores agg_j that accumulate over time with cost deductions
    on winners.
  unknown: Whether the fraction of wins per candidate ρ_j(t)/t converges to their vote share π_j/n, and
    under what conditions or modifications this proportionality guarantee holds.
  constraints: Electorate size n must be fixed; plurality scores are constant each round; cost of winning
    is floor(a(t)/m) where a(t) is total aggregate score; ties broken lexicographically; the modified
    method requires scores normalized to [0,1] and cost fixed at 1.
  objective: Prove that win frequency converges to vote share (asymptotic proportionality) under the original
    method, and prove bounded deviation from proportionality at every finite time under the modified method.
  regime: Asymptotic regime over repeated elections with a fixed electorate; convergence time t_0 can
    be extremely large (e.g., 184 rounds for n=1000, m=25), making the modified method's finite-time guarantees
    practically essential.
  invariants: Total aggregate score a(t) = Σ_k agg_k^t is monotonically increasing; once cost stabilizes
    at n, the system enters a steady-state where each round's dynamics are governed by a fixed cost subtraction,
    enabling the proportionality limit.
failed_attempts:
- approach: Iterative voting and dynamic social choice frameworks
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These frameworks consider a single election with changing preferences and do not address
    proportional outcomes over time, making them orthogonal to Frege's goal of temporal accumulation of
    support.
  span: s:022
- approach: Repeated-election fairness mechanisms
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These mechanisms focus on utility distribution among voters rather than fair representation
    of candidates and opinions, addressing a different fairness criterion than Frege's proportional representation
    goal.
  span: s:023
- approach: Storable votes method
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The storable votes method allows minority candidates to win but only through strategic
    vote banking by supporters, whereas Frege intended to reduce strategic voting entirely.
  span: s:024
- approach: Original Frege method with growing cost of winning
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The cost of winning increases over time, creating a massive disproportional advantage
    for strong candidates who win early at low cost while minority candidates face escalating costs later;
    convergence can require 184 elections (920 years at one per five years), and the method fails variable
    integral quota even with a 6-candidate counterexample.
  span: s:015
operator_interface:
  requires:
  - A fixed finite set of agents casting repeated ballots over a finite candidate set
  - Aggregate scores that are monotonically non-decreasing in total mass (modulo winner penalty)
  - A tie-breaking rule that is deterministic and fixed across rounds
  produces:
  - Asymptotic proportionality of win frequency to vote share under fixed electorate
  - Bounded deviation from proportionality at every finite time (modified method)
  - A novel apportionment method satisfying house monotonicity and upper quota
  conflicts_with:
  - Growing electorate size (convergence to proportionality fails)
  - Variable integral quota scenarios in the original method (non-proportional win counts possible)
  - Very large electorate-to-candidate ratios where cost convergence time is impractically slow
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A repeated-round selection mechanism that accumulates agent-preference scores over time
    while imposing a monotonically increasing penalty on past winners, ensuring that long-run selection
    frequency converges to the underlying preference distribution.

    '
  before_state: 'A sequence of independent selection rounds over a finite set of alternatives, where each
    round''s outcome is determined by plurality of agent-preference scores, and no memory of past rounds
    is retained—causing minority-preference agents'' ballots to be permanently discarded each time their
    preferred alternative loses.

    '
  obstacle: 'Without temporal coupling, each round is an isolated plurality event that strands minority-preference
    ballots; naively coupling rounds by accumulating scores and penalizing winners creates a severe early-winner
    advantage because the penalty grows over time, giving strong alternatives a compounding head start
    while weak alternatives face escalating costs.

    '
  transformation: 'Maintain a running aggregate score per alternative; each round, add current plurality
    scores to all aggregates, then subtract a penalty equal to the floor of (total aggregate mass / number
    of alternatives) from the current winner''s score. The penalty is monotonically non-decreasing and
    converges to the total electorate size in finite time under a fixed electorate. A modified variant
    normalizes plurality scores to [0,1] and fixes the penalty at 1, eliminating the transient phase entirely.

    '
  invariant_exploited: 'Monotone convergence of total aggregate mass: the sum of all aggregate scores
    is strictly increasing (each round adds n total plurality votes minus at most one penalty of magnitude
    ≤ n), so the penalty term ⌊a(t)/m⌋ must eventually stabilize, after which the system reduces to a
    simple accumulator where win frequency equals vote share.

    '
  cost_paid: 'The original method requires O(n·m) rounds before the penalty stabilizes (e.g., 184 rounds
    for n=1000, m=25), during which proportionality is not guaranteed and early-winner bias distorts outcomes;
    the modified method eliminates this transient but sacrifices population monotonicity and lower-quota
    satisfaction for more than three alternatives.

    '
  preconditions:
  - Fixed electorate size and constant plurality scores across rounds (for convergence guarantee)
  - Finite number of alternatives m ≥ 2
  - Deterministic tie-breaking rule fixed across all rounds
  - Plurality scoring (each agent votes for exactly one alternative per round)
  failure_modes:
  - Growing electorate size breaks convergence to proportionality (counterexample exists)
  - Original method fails variable integral quota even with fixed electorate (a high-support alternative
    can dominate low-support ones indefinitely under certain tie-breaking rules)
  - Modified method fails population monotonicity as an apportionment rule
  - Modified method satisfies lower quota only when m ≤ 3
  - Extremely slow cost convergence for large n/m ratios makes the original method impractical in real-time
    settings
sources:
- id: ARXIV-1907.03643
  title: A Mathematical Analysis of an Election System Proposed by Gottlob Frege
  url: https://arxiv.org/abs/1907.03643
solves:
- P-a-mathematical-analysis-of-an-election-system-proposed-b
uses:
- monotone-accumulator-with-winner-penalty
- floor-normalized-cost-convergence
- plurality-score-aggregation
breaks_obstacle:
- wasted-ballot-stranding
- early-winner-cost-asymmetry
- slow-cost-convergence-under-large-electorate
depends_on: []
combines_with:
- ARXIV-1903.03557
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 52.49
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Frege's voting method guarantees proportional representation of political opinions in the long run by carrying votes for unelected candidates over to future elections while imposing a growing cost on winners, and a slight modification—fixing the cost at 1 with normalized scores—yields even stronger proportionality guarantees [s:001].
- **The Trick:** The incumbent representative's aggregate score is reduced by $\left\lfloor\frac{1}{m}\sum_{k}\text{agg}_k^t\right\rfloor$ each time they win, which converges to the number of voters $n$ under a fixed electorate, after which win frequency converges to vote share [s:028][s:036][s:041].
- **Counterfactual:** Without the cost mechanism, first-past-the-post permanently strands minority voters' ballots—votes cast for losing candidates are effectively lost, violating Frege's core principle that no voter's vote should be wasted [s:010].

## 1. What Was the Problem?

In single-member constituency systems using plurality voting, voters who support minority candidates see their votes permanently discarded when those candidates lose [s:010]. Frege's guiding principle was that **no voters' votes are lost in the election process** [s:010]. The problem is structural: elections repeat over time, yet standard plurality rules treat each election as an isolated event, ignoring accumulated support for unelected candidates [s:011]. Frege's rediscovered proposal (circa 1918, found in the Thüringer Universitäts- und Landesbibliothek in Jena) aimed to fix this by treating elections as a connected series of interdependent rounds [s:002][s:011]. The core challenge was whether this temporal accumulation mechanism could actually guarantee proportional representation of opinions, a question Frege stated informally but never proved [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing frameworks—iterative voting and dynamic social choice—consider a single election with changing preferences and do not address proportional outcomes over time [s:022]. Repeated-election fairness mechanisms focus on utility distribution among voters rather than fair representation of candidates and opinions, making them orthogonal to Frege's goal [s:023]. The storable votes method allows minority candidates to win but only through strategic vote banking by supporters, whereas Frege intended to reduce strategic voting [s:024]. The real bottleneck in Frege's own method was that the **cost of winning increases over time**, creating a massive disproportional advantage for strong candidates who win early at low cost, while minority candidates face escalating costs later [s:015][s:030]. This distortion was so severe that even a 5-vote candidate among five 1-vote candidates could dominate indefinitely under alphabetical tie-breaking [s:031].

## 3. What Solution Worked

The paper proves two key results. First, under a fixed electorate, the cost of winning $\left\lfloor\frac{1}{m}\sum_k \text{agg}_k^t\right\rfloor$ converges to $n$ (the number of voters) after finite time $t_0$, and once stabilized, the fraction of times each candidate wins converges to their vote share [s:036][s:041]. Second, the authors introduce a **modified Frege method** where plurality scores are normalized to $[0,1]$ and the cost of winning is fixed at $1$ from the start [s:018]. This eliminates the initialization phase entirely and guarantees that at any time $t$, each candidate's win count stays within a bounded margin of their proportional share—satisfying both upper and lower quota at every step [s:018]. The modified method also yields a novel apportionment method distinct from Adams, D'Hondt/Jefferson, Sainte-Laguë/Webster, largest remainder, and Huntington-Hill, satisfying house monotonicity and upper quota but failing population monotonicity [s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Initialize** all candidates' aggregate scores to zero; each election round $t$, voters cast plurality ballots giving each candidate a plurality score $\pi_j^t$ [s:027][s:028].
2. **Compute aggregate scores:** $\text{agg}_j^1 = \pi_j^1$; for $t \ge 1$, the winner's score at $t{+}1$ is $\text{agg}_j^t + \pi_j^{t+1} - \lfloor\frac{1}{m}\sum_k \text{agg}_k^t\rfloor$, while all others simply add $\pi_j^{t+1}$ [s:028].
3. **Elect** the candidate with the highest aggregate score; ties broken lexicographically [s:028].
4. **Cost convergence:** Under a fixed electorate, the total aggregate score $a(t) = \sum_k \text{agg}_k^t$ is monotonically increasing and reaches $n \cdot m$ at some finite $t_0$, so the cost $\lfloor a(t)/m \rfloor$ stabilizes at $n$ [s:036].
5. **Proportionality in the limit:** Once cost stabilizes, $\lim_{t\to\infty} \rho_j(t)/t = \pi_j/n$, where $\rho_j(t)$ counts candidate $j$'s wins up to time $t$ [s:041].
6. **Modified method** normalizes scores to $[0,1]$ and sets cost $= 1$, achieving bounded deviation from proportionality at every finite time, not just in the limit [s:018].

## 5. Concrete Walkthrough / Core Equation

We reproduce Example 1 from the paper: 3 candidates ($a, b, c$), 10 voters with plurality scores $(5, 3, 2)$, fixed electorate [s:029]. The cost at each round is $\lfloor\frac{1}{3}\sum_k \text{agg}_k^t\rfloor$. The winner's aggregate score is reduced by this cost before the next round. We verify the aggregate scores and winners for $t = 1$ through $t = 10$ match the paper's table exactly [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed electorate: 3 candidates, plurality scores (5, 3, 2)
pi = np.array([5, 3, 2])  # a, b, c
m = len(pi)
agg = pi.astype(float).copy()  # agg_j^1 = pi_j^1

winners = []
costs = []

for t in range(1, 11):
    winner = int(np.argmax(agg))  # tie-break: lowest index (alphabetical)
    winners.append(winner)
    cost = int(np.floor(np.sum(agg) / m))
    costs.append(cost)
    if t < 10:
        # Update aggregate scores for next round
        agg = agg + pi
        agg[winner] -= cost

# Expected winners from Table in [s:029]: a,a,b,a,c,a,b,a,b,a
expected_winners = [0, 0, 1, 0, 2, 0, 1, 0, 1, 0]
assert winners == expected_winners, f"Mismatch: {winners}"

# Expected costs from [s:029]: 3,5,7,8,9,9,9,10,10,10
expected_costs = [3, 5, 7, 8, 9, 9, 9, 10, 10, 10]
assert costs == expected_costs, f"Cost mismatch: {costs}"

# Verify cost stabilizes at n=10 after t=8
assert all(c == 10 for c in costs[7:]), "Cost did not stabilize at n=10"

# Verify aggregate scores at t=10 match [s:029]: a=15, b=4, c=11
assert np.allclose(agg, [15, 4, 11]), f"Final agg mismatch: {agg}"
```

The cost stabilizes at $n = 10$ by round 8, confirming Lemma 1's convergence guarantee [s:033][s:036]. After stabilization, candidate $a$ (50% support) wins 5 of 10 rounds, $b$ (30%) wins 3, and $c$ (20%) wins 2—exactly proportional [s:029][d:toy_check].

## 6. Verification & Where It Breaks

The proportionality guarantee holds **only** under a fixed electorate where $n_t = n$ and plurality scores are constant [s:041]. If the electorate size grows over time, convergence to proportionality fails—the paper provides a specific counterexample (Example 5 in the source) demonstrating this breakdown [s:017]. The original Frege method also fails **variable integral quota**: even when $t \cdot \pi_j / n$ is an integer for all $j$, the method can produce non-proportional win counts, as shown by the 6-candidate example where a 5-vote candidate dominates five 1-vote candidates [s:031][s:040]. The convergence of the cost of winning can be extremely slow: Frege's own examples with $n = 1000$ and $m = 25$ require $t_0 = 184$ elections, which at one election every five years means 920 years [s:016][s:037]. The modified method resolves this by fixing cost at 1, but it fails population monotonicity as an apportionment method and satisfies lower quota only when there are at most three candidates [s:020].
