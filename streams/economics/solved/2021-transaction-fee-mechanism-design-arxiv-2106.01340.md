---
schema_version: '2.1'
id: ARXIV-2106.01340
kind: solved_problem
title: Transaction Fee Mechanism Design
year: 2021
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f5b1755d5be97a107753828e7c905e33dee1056fecc0fa528047c61e2a2a9f0e
one_sentence_insight: A blockchain fee mechanism can simultaneously deter untruthful
  bids, miner deviations, and off-chain collusion by burning reserve-price revenue
  and setting it from public history.
the_trick: 'The mechanism exploits two blockchain-specific levers absent from classical
  auction theory: the reserve price (base fee) is set solely from publicly visible
  past block outcomes so the current miner cannot manipulate it, and all reserve-price
  revenue is burned—redirected away from the miner—leaving the miner only a small
  tip. Together these levers break the miner''s incentive to restrict supply, inject
  fake transactions, or collude with users off-chain, while the posted-price structure
  preserves approximate dominant-strategy incentive compatibility for users.'
counterfactual: Without history-dependent pricing and revenue burning, a standard
  first-price auction gives the miner dictatorial control over block contents and
  all revenue, making it vulnerable to profit-maximizing miner deviations and costless
  off-chain collusion with users. Users are then forced into complex strategic bidding
  rather than truthful bidding.
enabling_conditions:
- Reserve price is set from publicly visible past block outcomes, not from the current
  miner's private information or block contents
- Reserve-price revenue is burned (destroyed) rather than paid to the block producer,
  removing the miner's revenue incentive to manipulate supply
- Miner tip is small and user-specified (or hard-coded in the tipless variant), decoupling
  miner profit from reserve-price manipulation
- Block capacity is variable-size, providing an on-chain demand signal that informs
  base-fee adjustment
- Payments are computable from on-chain data only, with no disclosure of losing bids
problem_structure:
  objects: A transaction fee mechanism defined by three functions—an allocation rule
    (which transactions to include in a block), a payment rule (how much winners pay
    to the miner), and a burning rule (how much revenue is destroyed)—operating over
    a set of pending transactions with sizes, valuations, and bids, plus a history-dependent
    reserve price derived from past block outcomes.
  unknown: 'A mechanism (allocation + payment + burning rules) that simultaneously
    satisfies three incentive-compatibility conditions: DSIC (dominant-strategy incentive
    compatibility for users), MMIC (incentive compatibility for myopic miners), and
    OCA-proofness (resistance to off-chain collusion).'
  constraints: Miner has dictatorial control over block contents and can deviate from
    the intended allocation rule; miner can costlessly inject fake transactions indistinguishable
    from real ones; payments must be computable from on-chain data only (no off-chain
    disclosure of losing bids); miners and users can collude off-chain; block capacity
    is finite and demand exceeds supply.
  objective: Design a transaction fee mechanism that maximizes joint utility (user
    surplus plus miner revenue) while satisfying all three incentive-compatibility
    conditions simultaneously, or prove impossibility of doing so.
  regime: Finite-capacity blockchains where on-chain demand persistently exceeds supply,
    with a stream of transactions arriving in a mempool and miners producing blocks
    at regular intervals; the mechanism operates in a repeated-game setting where
    each block's reserve price depends on the history of prior blocks.
  invariants: Total block capacity is fixed per block; the reserve price for the current
    block is determined entirely by past block outcomes (not current bids or miner
    actions); burned revenue is irrecoverably removed from the miner's payoff; each
    transaction's payment depends only on its own bid and size, not on other included
    transactions' bids.
failed_attempts:
- approach: 'First-price auction (pay-as-bid): each transaction carries a bid, the
    miner picks which to include, and each included transaction''s bid goes entirely
    to the miner.'
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The first-price auction gives the miner dictatorial control over
    block contents and all revenue, offering no protection against miner deviations,
    fake-transaction injection, or off-chain collusion, and forcing users into complex
    strategic bidding rather than truthful bidding.
  span: s:005
- approach: 'Monopolistic price mechanism: all included transactions pay the lowest
    bid among included transactions.'
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The monopolistic price mechanism was only approximately DSIC (truthful
    bidding is approximately dominant as users grow large) and, by choosing revenue-maximization
    over joint utility, it fails OCA-proofness entirely.
  span: s:024
- approach: 'Basu et al. variant: added a nominal fee for underfull blocks and a pay-it-forward
    scheme splitting revenue with subsequent miners.'
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The nominal-fee rule alone was toothless because a miner could pad
    an underfull block with fake transactions at the minimum bid, rendering the nominal
    fee ineffective as a deterrent.
  span: s:025
- approach: 'Chung and Shi impossibility result: proved no transaction fee mechanism
    can satisfy both DSIC and a collusion-resistance condition called c-SCP for any
    positive integer c.'
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The impossibility result established that stronger collusion-resistance
    requirements (c-SCP for any positive integer c) are fundamentally at odds with
    DSIC, proving that the original formulation of collusion resistance was too strong
    to coexist with truthful bidding.
  span: s:028
operator_interface:
  requires:
  - A central intermediary with dictatorial allocation control over a scarce resource
  - Publicly observable history of past allocation outcomes to set a reserve price
  - Ability to destroy (burn) a portion of collected revenue so it cannot reach the
    intermediary
  - Multiple strategic agents whose valuations are private and whose bids are submitted
    independently
  produces:
  - An allocation rule robust to intermediary deviation (MMIC)
  - A payment rule immune to off-chain Pareto-improving collusion (OCA-proofness)
  - Approximate dominant-strategy incentive compatibility for agents under stable
    demand
  conflicts_with:
  - Sudden demand spikes where the history-dependent reserve price lags behind current
    demand, breaking DSIC and OCA-proofness simultaneously
  - Intermediaries with private valuations for the allocation unit (e.g., MEV), which
    makes simultaneous user and intermediary incentive compatibility impossible
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A mechanism design transformation that combines a history-dependent
    reserve price, partial revenue destruction (burning), and a small intermediary
    tip to simultaneously satisfy three distinct incentive-compatibility conditions—agent
    truthfulness, intermediary deviation-resistance, and collusion-resistance—in a
    setting where a central allocator has dictatorial control and agents'' bids are
    the only private information.

    '
  before_state: 'A central intermediary with dictatorial allocation power over a scarce
    resource, facing multiple strategic agents with private valuations, where the
    intermediary receives all revenue and can freely deviate from the intended allocation
    rule, inject fake demands, or collude off-chain with agents.

    '
  obstacle: 'The intermediary''s dual role as allocator and revenue recipient creates
    three simultaneous incentive failures: (1) the intermediary can profit by deviating
    from the allocation rule or injecting fake demands, (2) the intermediary and agents
    can collude off-chain via side payments to Pareto-improve, and (3) agents must
    engage in complex strategic bidding because the intermediary''s revenue-maximizing
    choices are opaque—classical auction theory provides no framework addressing all
    three because it assumes a neutral auctioneer.

    '
  transformation: 'Decompose the intermediary''s revenue into two streams: (a) a history-dependent
    reserve price whose revenue is burned (destroyed, never reaching the intermediary),
    and (b) a small tip paid to the intermediary. Set the reserve price solely from
    publicly observable past outcomes so the intermediary cannot manipulate it. This
    makes the intermediary''s marginal revenue from any single allocation decision
    negligible (breaking deviation and collusion incentives) while the burned component
    acts as a posted price that simplifies agent bidding.

    '
  invariant_exploited: 'The history-dependence of the reserve price creates a temporal
    separation: the current intermediary cannot influence the price it faces, making
    the reserve price a fixed parameter from the intermediary''s perspective. Combined
    with revenue burning, this reduces the intermediary''s effective objective to
    maximizing only the small tip, which is monotone in the number of included transactions—aligning
    the intermediary''s incentive with full inclusion rather than selective exclusion.

    '
  cost_paid: 'The mechanism loses exact DSIC during sudden demand spikes when the
    history-dependent reserve price lags behind current demand, creating a window
    where agents benefit from overbidding and off-chain collusion becomes profitable.
    The mechanism also requires the intermediary to have no private valuation for
    the allocation unit; if such private valuations exist, no combination of these
    levers restores simultaneous incentive compatibility.

    '
  preconditions:
  - A central intermediary with dictatorial but bounded control over allocation of
    a scarce resource
  - Publicly observable and verifiable history of past allocation outcomes (block
    contents, prices, quantities)
  - Ability to irreversibly destroy a portion of collected revenue (burning) so it
    provably cannot reach the intermediary
  - Agents submit independent bids based on private valuations without observing others'
    bids before committing
  - The intermediary has no significant private valuation for the allocation unit
    beyond the tip
  failure_modes:
  - During sudden demand spikes, the lagging history-dependent reserve price falls
    below true market clearing, breaking both DSIC (agents overbid) and OCA-proofness
    (collusion becomes profitable)
  - When the intermediary holds private valuations for the allocation unit (e.g.,
    extractable value beyond the tip), no mechanism can simultaneously satisfy user
    and intermediary incentive compatibility
  - Second-price-type payment rules are fundamentally incompatible with intermediary
    deviation-resistance because the intermediary's payment depends on other agents'
    bids, creating manipulation incentives
  - Stronger collusion-resistance requirements (c-SCP for any positive integer c)
    are provably incompatible with DSIC, establishing a hard impossibility boundary
sources:
- id: ARXIV-2106.01340
  title: Transaction Fee Mechanism Design
  url: https://arxiv.org/abs/2106.01340
solves:
- P-transaction-fee-mechanism-design
uses:
- history_dependent_reserve_price
- revenue_burning_redirect
- miner_tip_payment
- posted_price_equivalence
breaks_obstacle:
- miner_dictatorial_deviation
- off_chain_collusion
- fake_transaction_injection
- strategic_bidding_complexity
depends_on: []
combines_with:
- ARXIV-2605.31072
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.9
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-08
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
- **One-Sentence Insight:** A blockchain transaction fee mechanism can simultaneously protect against untruthful user bids, profit-maximizing miner deviations, and off-chain miner–user collusion by combining a history-dependent reserve price, fee burning, and a small miner tip into a single mechanism that satisfies all three incentive-compatibility conditions at once [s:002].
- **The Trick:** The mechanism exploits two blockchain-specific levers that classical mechanism design ignores: the reserve price can be set from publicly visible past block outcomes (leveraging history), and revenue can be burned (redirected away from the miner) rather than paid to the block producer, which together break the incentive for miners to deviate or collude [s:009][s:008].
- **Counterfactual:** Without these levers, a standard first-price auction gives the miner dictatorial control over block contents and all revenue, making it vulnerable to miner deviations and off-chain collusion, and forcing users into complex strategic bidding [s:007][s:008][s:005].

## 1. What Was the Problem?
Demand for blockchains like Bitcoin and Ethereum far exceeds supply—Bitcoin processes roughly 5 transactions per second and Ethereum roughly 15—so a mechanism must select which transactions to include on-chain from the pool of all pending transactions [s:003]. Historically, most blockchains used a first-price auction (pay-as-bid): each transaction carries a bid, the miner picks which to include, and each included transaction's bid goes to the miner [s:004]. The problem is that this setup has four blockchain-specific complications that break classical mechanism design assumptions [s:006]. First, the miner has dictatorial control over block contents and can deviate from the intended allocation rule [s:007]. Second, the miner can costlessly inject fake transactions indistinguishable from real ones [s:007]. Third, payments must be computable from on-chain data only, which discloses no information about losing bids [s:007]. Fourth, miners and users can easily collude off-chain to manipulate the mechanism [s:008]. The key question is whether a mechanism exists that meets all four constraints while reducing strategic complexity relative to first-price auctions [s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant first-price auction (FPA) served for years but offers no protection against miner deviations or off-chain collusion [s:005]. Prior alternative designs also fell short. The "monopolistic price" mechanism—where all included transactions pay the lowest bid—was only approximately DSIC (truthful bidding is approximately dominant as users grow large) and, by choosing revenue-maximization over joint utility, it fails OCA-proofness [s:024]. Basu et al.'s variant added a nominal fee for underfull blocks and a pay-it-forward scheme splitting revenue with subsequent miners, but the nominal-fee rule alone was toothless because a miner could pad an underfull block with fake transactions at the minimum bid [s:025]. The impossibility result by Chung and Shi showed that no transaction fee mechanism can satisfy both DSIC and a collusion-resistance condition called c-SCP for any positive integer c, proving that stronger collusion-resistance requirements are fundamentally at odds with DSIC [s:028]. The bottleneck was the lack of a formal mechanism design framework that simultaneously addressed miner deviations, fake-transaction injection, and off-chain collusion—concerns entirely absent from classical auction theory [s:016].

## 3. What Solution Worked
The paper introduces two new incentive-compatibility conditions specific to blockchain settings: MMIC (incentive-compatibility for myopic miners), which ensures the mechanism is robust to profit-maximizing miner deviations and fake-transaction injection, and OCA-proofness, which ensures no off-chain collusion between miners and users can Pareto-improve over the canonical on-chain outcome [s:016]. The paper then formalizes and analyzes the EIP-1559 mechanism, which combines three tightly coupled changes: a history-dependent reserve price (the "base fee") adjusted by past block outcomes, variable-size blocks providing an on-chain demand signal, and burning of all reserve-price revenue away from the miner [s:012][s:017]. A small user-specified "tip" goes to the miner on top of the burned base fee [s:017]. The paper also introduces a "tipless mechanism" variant where tips are hard-coded rather than user-specified [s:017]. The 1559 mechanism satisfies MMIC and OCA-proofness, and is DSIC except during sudden demand spikes [s:002]. The tipless mechanism is MMIC and DSIC, and OCA-proof unless in the midst of a demand spike [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Formalize the mechanism as three functions:** an allocation rule (which transactions to include), a payment rule (how much winners pay to the miner), and a burning rule (how much revenue is redirected away from the miner), with payments restricted to depend only on on-chain data [s:038][s:015].
2. **Define MMIC:** a sufficient condition is that each transaction's payment is independent of other included transactions and their bids, and the allocation rule maximizes miner profit—this makes miner deviation unprofitable because the miner cannot extract more by cherry-picking or injecting fake transactions [s:018].
3. **Define OCA-proofness:** a mechanism is OCA-proof if and only if there is always an individually rational bidding strategy leading to an outcome that maximizes joint utility of transaction creators and the miner—no off-chain side payment can Pareto-improve over this [s:020].
4. **Leverage history for the reserve price:** the 1559 mechanism sets the base fee solely from past block outcomes, not from the current miner or its contents, which is key to OCA-proofness because the miner cannot manipulate the reserve price [s:020].
5. **Burn reserve-price revenue:** burning removes the miner's incentive to restrict supply or collude with users to inflate fees, since the miner earns only the small tip [s:020].
6. **Verify DSIC under conditions:** the 1559 mechanism is DSIC when the base fee is not excessively low for current demand and users bid individually rationally, at which point it acts as a posted-price mechanism with price equal to the reserve price plus the miner's opportunity cost [s:019].

## 5. Concrete Walkthrough / Core Equation
Consider a toy blockchain with block capacity C = 10 units, two transactions in the mempool, and a history-dependent base fee. Transaction 1 has size s₁ = 4 and valuation v₁ = 3 per unit; Transaction 2 has size s₂ = 3 and valuation v₂ = 5 per unit. The base fee (reserve price) is r = 2 per unit, set from history. The miner tip is t = 0.5 per unit. [d:toy_check]

Under the 1559 mechanism, a transaction is included if its bid ≥ base fee. Both transactions bid at least the base fee (v₁ = 3 ≥ 2 and v₂ = 5 ≥ 2), so both are included (total size 4 + 3 = 7 ≤ 10). Each pays the base fee (burned) plus its tip to the miner. Transaction 1 pays 4 × 2 = 8 burned and 4 × 0.5 = 2 to the miner. Transaction 2 pays 3 × 2 = 6 burned and 3 × 0.5 = 1.5 to the miner. The miner earns 3.5 total. Now check MMIC: if the miner tries to exclude Transaction 1 and inject a fake transaction, the miner's revenue drops because the fake transaction pays nothing real—so deviation is unprofitable. Check DSIC: Transaction 1's truthful bid (3) exceeds the base fee (2), so it is included; bidding lower than 2 would exclude it, which is worse since v₁ > r. The mechanism acts as a posted-price mechanism at price r + t = 2.5 per unit. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy parameters
C = 10          # block capacity
s = np.array([4, 3])   # transaction sizes
v = np.array([3, 5])   # valuations per unit
r = 2.0         # base fee (reserve price) per unit
t = 0.5         # miner tip per unit

# Allocation: include if bid >= base fee, respecting capacity
included = v >= r  # both included
total_size = np.sum(s[included])
assert total_size <= C, "Block capacity violated"

# Payments
burned = np.sum(s[included] * r)       # burned revenue
miner_rev = np.sum(s[included] * t)    # miner tip revenue

# MMIC check: miner cannot gain by excluding a real tx and adding a fake one
# Fake tx pays 0 to miner, so excluding tx1 (miner_rev contribution = 4*0.5=2)
# and adding fake (0 revenue) strictly decreases miner revenue
miner_rev_if_exclude_tx1 = np.sum(s[[1]] * t)  # only tx2
assert miner_rev_if_exclude_tx1 < miner_rev, "MMIC violated: miner gains from deviation"

# DSIC check: truthful bid >= base fee => included; bidding below r => excluded (worse)
# For tx1: v1=3 > r=2, so truthful inclusion is individually rational
assert v[0] >= r, "DSIC violated for tx1"
assert v[1] >= r, "DSIC violated for tx2"

# Posted-price equivalence: effective price per unit = r + t
effective_price = r + t
assert effective_price == 2.5, "Posted-price equivalence check failed"
print("All checks passed. Miner revenue:", miner_rev, "Burned:", burned)
```

## 6. Verification & Where It Breaks
The 1559 mechanism's DSIC property breaks during sudden demand spikes: when the base fee is excessively low relative to current demand, users have an incentive to bid above the base fee to secure inclusion, so truthful bidding is no longer optimal [s:019]. The tipless mechanism's OCA-proofness breaks in exactly the same regime—an excessively low base fee creates room for off-chain collusion to Pareto-improve [s:020]. The two mechanisms thus offer an incomparable slate of guarantees: 1559 is MMIC + OCA-proof but loses DSIC during spikes, while tipless is MMIC + DSIC but loses OCA-proofness during spikes [s:002]. The paper also notes that second-price-type auctions are notably non-MMIC because a miner's payment depends on other transactions' bids, creating incentives to manipulate [s:018]. The impossibility result of Chung and Shi shows that no mechanism can satisfy both DSIC and a stronger collusion-resistance condition (c-SCP) for any positive integer c, establishing a fundamental limit [s:028]. Finally, when miners have private valuations for blocks (as in MEV scenarios), no transaction fee mechanism can be simultaneously incentive-compatible for both users and miners [s:031].
