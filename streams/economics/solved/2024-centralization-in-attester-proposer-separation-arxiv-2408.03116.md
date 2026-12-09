---
schema_version: '2.1'
id: ARXIV-2408.03116
kind: solved_problem
title: Centralization in Attester-Proposer Separation
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5d23bd29372e62d4fbad5ecd41981318dd79599ca377c484b76cc313e5e48d7e
one_sentence_insight: Selling block-proposal rights ahead of time lets the strongest
  builder set a resale reserve above their own value, compounding their advantage
  and winning every auction.
the_trick: Model the market as a two-stage game—first an execution auction where builders
  bid based on known value distributions, then a just-in-time resale auction where
  the winner exercises market power via Myerson optimal reserve pricing—then solve
  for subgame-perfect Nash equilibrium by backward induction. The key mechanism is
  that the execution-auction winner can set a resale reserve price strictly above
  their own realized value, creating a compounding advantage that only the strongest
  builder (under hazard-rate dominance) can fully exploit, making their willingness
  to pay in the first auction strictly highest.
counterfactual: Without modeling the two-stage interaction, the centralizing force
  of APS remains invisible because the resale market's reserve-price distortion looks
  like a minor detail rather than a compounding advantage. Under MEV-Boost alone,
  a single real-time auction gives Builder 2 a chance whenever their realized value
  exceeds Builder 1's, but APS raises the bar to a Myerson reserve strictly above
  Builder 1's value.
enabling_conditions:
- Builders draw values from distinct distributions ordered in hazard-rate order (stronger
  than first-order stochastic dominance)
- The execution-auction winner can resell the proposal right in a just-in-time auction
- The resale winner optimally (or near-optimally) exercises market power via Myerson
  reserve pricing
problem_structure:
  objects: Two builders with private valuations drawn from known distributions; a
    two-stage auction mechanism consisting of an ahead-of-time execution auction (English
    or second-price) and a just-in-time resale auction; Myerson optimal reserve pricing
    function mapping realized values to take-it-or-leave-it prices.
  unknown: Whether Builder 1 (the strongest) wins the execution auction with certainty
    in subgame-perfect equilibrium, and whether Builder 1's block-proposal probability
    strictly exceeds their MEV-Boost share.
  constraints: Hazard-rate ordering F_1 ≻ F_2 (stronger than first-order stochastic
    dominance); resale of proposal rights is permitted; the execution-auction winner
    acts as a monopolist in the resale market; builders are risk-neutral expected-profit
    maximizers.
  objective: Prove that Builder 1's willingness to pay in the execution auction strictly
    exceeds Builder 2's and all non-builders', establishing that Builder 1 wins every
    execution auction and proposes blocks more often than under MEV-Boost.
  regime: Finite two-builder (extendable to three-builder) auction game with continuous
    value distributions; no asymptotic regime—result holds for any hazard-rate-ordered
    pair of distributions.
  invariants: The inequality p_1 - s^1_2 > p_2 - s^2_1 > p_0 holds across all hazard-rate-ordered
    distribution pairs; Builder 1's resale reserve v_2*(v_1) always exceeds v_1, making
    Builder 2's proposal threshold strictly higher than under MEV-Boost.
failed_attempts:
- approach: Single-stage analysis of MEV-Boost auctions without modeling ahead-of-time
    execution auctions
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior analyses focused on multi-block MEV concerns rather than the
    fundamental centralizing force, and did not model the two-stage strategic interaction
    between the execution auction and the JIT resale market, leaving the compounding
    advantage invisible.
  span: s:002
- approach: Analysis treating execution-auction bidders as knowing their realized
    values
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In the execution auction, bidders only know the distribution of their
    valuations, not their realized values; ignoring this informational gap misses
    the critical mechanism where the winner's market power in the resale market feeds
    back into their execution-auction willingness to pay.
  span: s:006
operator_interface:
  requires:
  - A two-stage sequential game where stage-1 agents bid on distributions (not realizations)
    and stage-2 agents hold private realizations
  - Agents' value distributions are ordered by hazard-rate dominance (strictly stronger
    than first-order stochastic dominance)
  - Stage-1 winner can exercise unilateral market power (set reserve price) in stage-2
    resale
  produces:
  - Proof that the stage-1 strongest agent wins with probability one in subgame-perfect
    equilibrium
  - Quantitative amplification of the winner's share relative to a single-stage benchmark
  conflicts_with:
  - Agents have identical value distributions (hazard-rate ordering fails)
  - Stage-2 resale is prohibited or the winner cannot set a reserve above own realization
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Solve a two-stage sequential auction game by backward induction,
    showing that a stage-1 winner''s ability to set a stage-2 reserve price above
    their own realized value creates a compounding willingness-to-pay advantage that
    guarantees victory to the ex-ante strongest agent.

    '
  before_state: 'N agents with known but distinct value distributions compete in a
    single-stage auction; the strongest agent wins with probability strictly less
    than one, leaving room for weaker agents to win when their realized value exceeds
    the strongest agent''s.

    '
  obstacle: 'In a two-stage game where stage-1 bidders know only distributions and
    stage-2 bidders know realizations, the stage-1 winner can extract surplus from
    weaker stage-2 opponents by setting a reserve price above their own realized value,
    creating a compounding advantage invisible to single-stage analysis.

    '
  transformation: 'Decompose each agent''s total expected payoff into (stage-1 winning
    profit) minus (expected stage-2 surplus given to opponents), then apply backward
    induction: compute Myerson-optimal reserve prices in stage 2, derive willingness-to-pay
    in stage 1, and show hazard-rate dominance of distributions implies a strict ordering
    of willingness-to-pay that guarantees the strongest agent wins stage 1 with certainty.

    '
  invariant_exploited: 'Hazard-rate dominance ordering is preserved through the Myerson
    virtual-value mapping and the backward-induction composition, so the inequality
    chain on willingness-to-pay is strict and transitive across all agents.

    '
  cost_paid: 'Requires parametric distributional assumptions (hazard-rate ordering)
    and closed-form or numerical computation of Myerson reserves and expected surpluses;
    the result is distribution-specific rather than distribution-free.

    '
  preconditions:
  - Agents' value distributions are ordered by hazard-rate dominance (strictly stronger
    than FOSD)
  - Stage-1 winner retains the right to resell in stage 2 and can set a take-it-or-leave-it
    price
  - Stage-2 buyers' value distributions are common knowledge (or estimable) by the
    stage-1 winner
  failure_modes:
  - Identical value distributions across agents collapse the willingness-to-pay ordering,
    restoring single-stage competitive outcomes
  - Prohibition of stage-2 resale eliminates the compounding advantage, reverting
    to single-stage dynamics
  - Suboptimal stage-2 pricing (e.g., uniform markup) may weaken but does not reverse
    the centralization result in tested regimes
sources:
- id: ARXIV-2408.03116
  title: Centralization in Attester-Proposer Separation
  url: https://arxiv.org/abs/2408.03116
solves:
- P-centralization-in-attester-proposer-separation
uses:
- backward-induction-subgame-perfect-equilibrium
- myerson-optimal-reserve-pricing
- hazard-rate-dominance-ordering
breaks_obstacle:
- two-stage-auction-centralization-blindness
depends_on: []
combines_with:
- ARXIV-2605.31072
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.73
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
- **One-Sentence Insight:** Execution Tickets and Execution Auctions dramatically increase centralization in the market for block proposals because the ex-ante strongest builder always wins the ahead-of-time auction and then proposes blocks even more often than under MEV-Boost [s:002][s:005].
- **The Trick:** Model the two-stage game—execution auction followed by a just-in-time resale auction—solve for subgame-perfect Nash equilibrium, and show the winner's ability to set a reserve price above their own realized value creates a compounding advantage that only the strongest builder can exploit [s:002][s:007][s:008].
- **Counterfactual:** Without APS, MEV-Boost runs a single real-time English auction where the builder with the highest realized value wins each slot, giving Builder 2 a chance whenever $v_2 \geq v_1$ [s:026].

## 1. What Was the Problem?
Attester-Proposer Separation (APS) proposes splitting consensus duties from block-proposal duties, selling the right to propose a block in advance via Execution Tickets (ET) or Execution Auctions (EA) [s:003][s:004]. The concern is that APS will worsen an already concentrated builder market: currently 3 builders produce over 90% of blocks, with the top builder winning roughly half of MEV-Boost auctions [s:005][s:009]. The problem is to formally determine whether APS amplifies or mitigates this centralization, accounting for the interaction between the ahead-of-time execution auction and the just-in-time resale market that will inevitably develop [s:002][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous analyses insufficiently or incorrectly modeled the interaction between ahead-of-time auctions and just-in-time auctions [s:002]. They focused primarily on multi-block MEV concerns rather than the fundamental centralizing force already present [s:005]. The key bottleneck is that in the execution auction, bidders only know the distribution of their valuations, not their realized values [s:006]. The winner of the execution auction then holds a JIT resale auction where they can set a reserve price higher than their own realized value to extract surplus from weaker bidders [s:007]. Without modeling this two-stage strategic interaction—where the execution auction winner exercises market power in the resale market—the centralizing effect remains invisible [s:002][s:008].

## 3. What Solution Worked
The authors construct a two-period game-theoretic model: Period 1 is a standard English (or second-price) execution auction where bidders bid based on known value distributions; Period 2 is a JIT resale auction where the winner optimally exercises market power via Myerson's optimal auction mechanism [s:014][s:018]. They solve for subgame-perfect Nash equilibrium by backward induction: compute each builder's expected profit as execution-auction winner ($p_i$) and expected surplus as loser ($s^j_i$), then show Builder 1's willingness to pay $p_1 - \min(s^1_2, s^1_0)$ exceeds Builder 2's $p_2 - \min(s^2_1, s^2_0)$, which exceeds any non-builder's $p_0$ [s:023][s:024]. The main theorem proves Builder 1 always wins the execution auction in equilibrium [s:020], and a corollary shows Builder 1 proposes blocks with higher probability than under MEV-Boost [s:026].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Period 2 setup:** Builder $i$ who owns the proposal right realizes value $v_i$ and offers a take-it-or-leave-it price $v_j^*(v_i)$ to Builder $j$, solving $v_j^* - \frac{1-F_j(v_j^*)}{f_j(v_j^*)} = v_i$ (Myerson reserve pricing) [s:021]. If Builder $j$ declines, Builder $i$ proposes their own block and earns $v_i$ [s:022].
2. **Hazard-rate ordering:** Assume $F_1 \succ F_2$ in hazard-rate order (stronger than first-order stochastic dominance), meaning Builder 1's value distribution is superior [s:016].
3. **Period 1 willingness to pay:** Builder 1's max bid is $p_1 - \min(s^1_2, s^1_0)$, Builder 2's is $p_2 - \min(s^2_1, s^2_0)$, and non-builders bid $p_0 = \mathbb{E}[v^{1:2}]$ [s:023].
4. **Key inequality:** Under hazard-rate ordering, $p_1 - s^1_2 > p_2 - s^2_1 > p_0$, so Builder 1 has the highest willingness to pay and wins under truthful bidding [s:024].
5. **Centralization amplification:** Builder 1 sets reserve $v_2^*(v_1) > v_1$, so Builder 2 only proposes when $v_2 \geq v_2^*(v_1)$, a stricter condition than MEV-Boost's $v_2 \geq v_1$, reducing Builder 2's block share [s:026][s:027].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider Builder 1 with $v_1 \sim U[0, 5/4]$ and Builder 2 with $v_2 \sim U[0, 1]$. Under MEV-Boost (JIT auction), Builder 1 wins with probability $3/5$ and Builder 2 with probability $2/5$ [s:028]. JIT auction revenue is $\frac{1}{5} \times \frac{1}{2} + \frac{4}{5} \times \frac{1}{3} = \frac{11}{30}$ [s:029]. Builder 1's expected surplus is $\frac{4}{30} + \frac{1}{32}$ and Builder 2's is $\frac{4}{30}$ [s:029]. When Builder 1 wins the EA, their expected profit is $p_1 = \frac{33}{40}$ and Builder 2's surplus is $s^2_1 = \frac{1}{30}$ [s:030]. When Builder 2 wins the EA, Builder 2's expected profit is $p_2 = \frac{604}{15 \times 64} \approx 0.629$ and Builder 1's surplus is $s^1_2 = \frac{124}{1870} \approx \frac{1}{15}$ [s:031]. By backward induction, Builder 1's willingness to pay is $\frac{33}{40} - \frac{1}{15} \approx 0.758$, exceeding Builder 2's $0.629 - \frac{1}{30} \approx 0.596$ [s:032]. Builder 1 wins every execution auction [s:033].

```python
# [d:toy_check]
import numpy as np

# Builder 1: U[0, 5/4], Builder 2: U[0, 1]
# JIT auction revenue
prob_v1_high = 1/5  # v1 in [1, 5/4]
rev_jit = prob_v1_high * (1/2) + (4/5) * (1/3)
assert np.isclose(rev_jit, 11/30), f"JIT revenue: {rev_jit}"

# Builder 1 expected surplus in JIT
surplus_b1_jit = 4/30 + 1/32
surplus_b2_jit = 4/30

# When Builder 1 wins EA: p1 = 33/40, s2_1 = 1/30
p1 = 33/40
s2_1 = 1/30

# When Builder 2 wins EA: p2 = 604/(15*64), s1_2 = 124/1870
p2 = 604 / (15 * 64)
s1_2 = 124 / 1870

# Builder 1's WTP in EA
wtp_b1 = p1 - s1_2  # min(s1_2, s1_0) where s1_0 = surplus_b1_jit
wtp_b2 = p2 - s2_1

# Verify Builder 1 has higher WTP
assert wtp_b1 > wtp_b2, f"WTP comparison failed: {wtp_b1} vs {wtp_b2}"
assert np.isclose(wtp_b1, 0.758, atol=0.01), f"Builder 1 WTP: {wtp_b1}"
assert np.isclose(wtp_b2, 0.596, atol=0.01), f"Builder 2 WTP: {wtp_b2}"
```

## 6. Verification & Where It Breaks
The theorem relies on three assumptions: (1) builders draw values from different distributions with hazard-rate ordering, (2) the execution auction winner can resell the proposal right, and (3) the winner optimally exercises market power in the resale market [s:009][s:011][s:012]. The authors validate assumption (1) empirically: currently 2 builders win almost all MEV-Boost auctions, with the top builder winning roughly half and the second roughly four-tenths [s:009]. Assumption (2) is explicitly considered in the original APS proposals [s:011]. For assumption (3), numerical examples show the result holds even with suboptimal markup (e.g., selling for 10% more than the winner's own value) [s:012]. The model extends to 3 builders with Lognormal distributions matching observed MEV-Boost market shares (50%, 40%, 10%), confirming centralization amplification [s:034][s:035][s:036]. The result breaks if builders have identical value distributions or if resale is prohibited, but the paper's empirical evidence and numerical examples support the assumptions in realistic settings [s:037][s:042].
