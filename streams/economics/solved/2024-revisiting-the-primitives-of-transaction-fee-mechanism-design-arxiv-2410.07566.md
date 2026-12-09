---
schema_version: '2.1'
id: ARXIV-2410.07566
kind: solved_problem
title: Revisiting the Primitives of Transaction Fee Mechanism Design
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: c51e0caa780b2db772a12dc5f509031798c5b58400e40241b0ad8ebb0cb0775f
one_sentence_insight: Transaction fee mechanisms must be tested against off-chain
  miner deviations and miner-user collusion, not just on-chain rules, revealing that
  no canonical mechanism satisfies all three simplicity properties simultaneously.
the_trick: Model the miner as a strategic gatekeeper who can run off-chain side contracts
  or collude with users, then evaluate each canonical TFM against three distinct simplicity
  properties—on-chain simplicity, off-chain influence proofness, and strong collusion
  proofness—within a unified game-theoretic framework. This separation exposes that
  EIP-1559 fails off-chain influence proofness (miner posts a higher off-chain price
  and censors) while C(k+1)PA fails strong collusion proofness (a colluding user bids
  inflated virtual values to displace honest bidders).
counterfactual: Without separating the three properties, one would incorrectly conclude
  EIP-1559 is fully collusion-resistant, missing that a miner can post an off-chain
  price φ⁻¹(p), collect the spread from users, and censor the rest for strictly positive
  profit. Prior frameworks that assumed truthful user strategies also misclassified
  the winner-pays-bid mechanism as collusion-resistant.
enabling_conditions:
- Miner modeled as a gatekeeper with ability to fabricate, censor, or run off-chain
  mechanisms
- Equilibrium-level (not mechanism-level) analysis of simplicity properties
- Formal on-chain and off-chain games defined separately with distinct strategy spaces
- Regular distributions assumed so virtual value functions are monotone and monopoly
  reserves well-defined
problem_structure:
  objects: Transaction fee mechanisms (TFMs) mapping user bids to block inclusion
    and payment rules; miner gatekeeper strategies; off-chain side-contract mechanisms;
    miner-user coalition deviation strategies; virtual value functions φ(v) derived
    from user value distributions.
  unknown: Whether each canonical TFM satisfies all three simplicity properties (on-chain
    simplicity, off-chain influence proofness, strong collusion proofness) simultaneously,
    and which equilibria support each property.
  constraints: Users have private values drawn from known distributions; miner sees
    bids but not values; miner can censor or fabricate bids; burnt payments (EIP-1559)
    are unrecoverable; block capacity may be unlimited (simplified) or finite; regular
    distributions assumed for virtual value monotonicity.
  objective: Classify each canonical TFM by which subset of the three simplicity properties
    holds, identifying explicit profitable deviations (off-chain or collusion) where
    properties fail.
  regime: Finite-user Bayesian auction setting with regular value distributions; simplified
    unlimited-supply regime for EIP-1559 analysis; monopoly reserve set at φ⁻¹(0).
  invariants: On-chain truthful bidding equilibrium (DSIC) for EIP-1559 and C(k+1)PA;
    revenue optimality of C(k+1)PA over all BNE for regular distributions; non-colluding
    users' best responses unaffected by collusion in C(k+1)PA.
failed_attempts:
- approach: OCA-proofness (Roughgarden 2020) assuming truthful user strategies
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: By assuming users play truth-telling strategies, this framework conflated
    mechanism properties with equilibrium properties, causing it to classify the winner-pays-bid
    mechanism as collusion-resistant even though it is not strongly collusion proof
    when users play their actual equilibrium strategies (bid shading).
  span: s:042
- approach: Side-contract proofness (Chung & Shi 2023) assuming truthful user strategies
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This framework also assumed truthful user strategies, obscuring critical
    miner-user coalition deviations available under actual equilibrium play, and its
    analysis of EIP-1559 assumed a pricing oracle ensuring demand never exceeds supply,
    missing the off-chain influence proofness failure in the simplified unlimited-supply
    setting.
  span: s:034
- approach: Treating simplicity as a property of the mechanism itself rather than
    of a particular equilibrium strategy profile
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This conflation obscured that the winner-pays-bid mechanism admits
    two distinct equilibria with different simplicity profiles, making it impossible
    to correctly classify collusion resistance without equilibrium-level analysis.
  span: s:034
operator_interface:
  requires:
  - A strategic agent model with explicit information asymmetry between a gatekeeper
    and multiple private-value participants
  - A well-defined equilibrium strategy profile (not merely a mechanism-level truthfulness
    assumption)
  - A regular virtual-value function admitting a monotone inverse for revenue characterization
  produces:
  - A partition of each mechanism into which of three distinct simplicity properties
    (on-chain, off-chain, collusion) hold or fail at the equilibrium level
  - Explicit constructive deviations (off-chain side contracts or coalition bids)
    whenever a property fails
  conflicts_with:
  - Mechanisms with finite capacity where equilibrium structure changes qualitatively
    from the unlimited-supply regime
  - Irregular distributions where virtual-value monotonicity and monopoly-reserve
    characterization break down
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Decompose a single strategic-design evaluation into three independent
    equilibrium-level simplicity properties, then construct explicit profitable deviations
    (off-chain or coalition-based) to determine which properties each mechanism satisfies.

    '
  before_state: 'A mechanism mapping private participant types to allocation and payment
    rules, evaluated under a single undifferentiated notion of "simplicity" or "collusion
    resistance" that conflates on-chain compliance, off-chain influence, and coalition
    stability.

    '
  obstacle: 'Treating simplicity as a property of the mechanism alone (assuming all
    participants play truthful strategies) obscures profitable deviations available
    when participants play their actual equilibrium strategies, causing false-positive
    classifications of collusion resistance.

    '
  transformation: 'Elevate the evaluation unit from the mechanism to the equilibrium
    strategy profile; define three orthogonal deviation games (on-chain best-response,
    off-chain side-contract, miner–participant coalition); solve each game independently
    and classify the mechanism by which deviation games admit profitable deviations.

    '
  invariant_exploited: 'Revenue equivalence under regular distributions: the revenue-optimal
    auction achieves the same expected revenue as any Bayes-Nash equilibrium, making
    off-chain deviation unprofitable for that mechanism but leaving coalition deviation
    profitable because the coalition can reallocate surplus among its members.

    '
  cost_paid: 'No single mechanism satisfies all three properties simultaneously; satisfying
    off-chain influence proofness (revenue optimality) necessarily permits coalition
    deviations that reallocate surplus, and satisfying strong collusion proofness
    (zero or minimal extractable surplus) permits off-chain extraction via posted-price
    side contracts.

    '
  preconditions:
  - Participant value distributions are regular (virtual-value function is monotone)
  - The gatekeeper observes bids but not private values directly
  - Equilibrium existence and uniqueness (or explicit enumeration of multiple equilibria)
    is established for the on-chain game
  failure_modes:
  - Irregular distributions where virtual-value monotonicity fails and the monopoly
    reserve is not uniquely characterized
  - Finite-capacity regimes where equilibrium structure shifts qualitatively and the
    unlimited-supply deviation constructions no longer apply
  - Mechanisms with multiple equilibria where simplicity properties differ across
    equilibria, requiring equilibrium-specific rather than mechanism-level classification
sources:
- id: ARXIV-2410.07566
  title: Revisiting the Primitives of Transaction Fee Mechanism Design
  url: https://arxiv.org/abs/2410.07566
solves:
- P-revisiting-the-primitives-of-transaction-fee-mechanism-d
uses:
- miner-gatekeeper-game-model
- virtual-value-revenue-optimization
- bayes-nash-equilibrium-analysis
breaks_obstacle:
- conflated-simplicity-properties
- equilibrium-blind-collusion-assessment
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-11
    box: BoxC
    port: '19011'
    tok_s: 50.97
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Transaction fee mechanisms must be evaluated not just by their on-chain rules but by whether a miner can profitably deviate via off-chain side payments or collusion with users, and the paper shows that EIP-1559 fails off-chain influence proofness while the Cryptographic $(k+1)$th-price Auction satisfies it at the cost of strong collusion proofness [s:008][s:018].
- **The Trick:** Model the miner as a strategic gatekeeper who can run off-chain mechanisms or collude with users, then check each canonical TFM against three distinct simplicity properties—on-chain simplicity, off-chain influence proofness, and strong collusion proofness—revealing that no single mechanism satisfies all three simultaneously [s:001][s:008][s:027].
- **Counterfactual:** Without separating these three properties, one would incorrectly conclude EIP-1559 is fully collusion-resistant (as prior frameworks did), missing that a miner can post an off-chain price $\phi^{-1}(p)$ and extract positive expected revenue by censoring users below that threshold [s:014][s:042].

## 1. What Was the Problem?

Transaction fee mechanisms (TFMs) govern how blockchain users pay for block space inclusion and how miners extract revenue from that process [s:001]. The core challenge is designing a mechanism where users bid truthfully, the miner cannot manipulate outcomes, and no miner-user collusion can increase joint utility at others' expense [s:008]. Prior work defined individual simplicity properties but never systematically tested whether canonical mechanisms like EIP-1559 and first-price auctions satisfy all desiderata simultaneously under a unified game-theoretic framework [s:009][s:018]. The paper asks: for each mechanism, does the equilibrium strategy profile satisfy on-chain simplicity (users and miner best-respond by simple strategies), off-chain influence proofness (miner cannot gain via off-chain side contracts), and strong collusion proofness (no miner-user coalition can profitably deviate)? [s:001][s:008]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior collusion-resistance notions—OCA-proofness from Roughgarden (2020) and side-contract proofness from Chung & Shi (2023)—both assumed users play truth-telling strategies, which conflates mechanism properties with equilibrium properties [s:042]. This assumption caused these frameworks to classify the winner-pays-bid mechanism as collusion-resistant, even though the paper demonstrates it is not strongly collusion proof when users play their actual equilibrium strategies (bid shading) [s:034][s:042]. The bottleneck was treating simplicity as a property of the mechanism itself rather than of a particular equilibrium strategy profile, which obscured critical deviations available to miner-user coalitions [s:034][s:042]. Additionally, prior analyses of EIP-1559 (e.g., Chung & Shi 2023) assumed a pricing oracle ensuring demand never exceeds supply, missing the off-chain influence proofness failure that arises even in the simplified unlimited-supply setting [s:007].

## 3. What Solution Worked

The paper introduces a three-property evaluation framework applied to canonical TFMs under a miner-gatekeeper model with formal on-chain and off-chain games [s:001][s:008]. For EIP-1559 (unlimited supply), it proves on-chain simplicity and strong collusion proofness hold, but constructs an explicit off-chain mechanism where the miner posts price $\phi^{-1}(p)$, collects $\phi^{-1}(p) - p$ from users, and censors the rest—yielding strictly positive expected revenue and violating off-chain influence proofness [s:012][s:014]. For the Cryptographic $(k+1)$th-price Auction (C$(k+1)$PA) with monopoly reserve, it proves on-chain simplicity and off-chain influence proofness hold (since the on-chain equilibrium is already revenue-optimal), but strong collusion proofness fails because a colluding user can bid $\phi^{-1}(v_i)$ to displace lower-virtual-value bids [s:018][s:026]. For the winner-pays-bid mechanism, two distinct equilibria exist with different simplicity profiles, further motivating equilibrium-level analysis [s:034][s:036][s:039].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the miner-gatekeeper model:** The miner acts as a gatekeeper who sees submitted bids, decides inclusion, and can fabricate or censor bids, but cannot see user values directly [s:003][s:016].
2. **Formalize three simplicity properties:** On-chain simplicity requires truthful bidding (users) and compliant strategy (miner) to form a Bayes-Nash equilibrium; off-chain influence proofness requires no off-chain mechanism to give the miner higher expected revenue; strong collusion proofness requires no miner-user coalition to increase joint utility [s:008][s:018][s:023].
3. **Analyze EIP-1559:** Posted-price mechanism with burnt payments; DSIC for users gives on-chain simplicity; zero miner revenue makes collusion trivially unprofitable; but off-chain, the miner can post $\phi^{-1}(p)$ and extract $\phi^{-1}(p) - p$ per included user, breaking off-chain influence proofness [s:009][s:011][s:014].
4. **Analyze C$(k+1)$PA:** The $(k+1)$th-price auction with monopoly reserve is DSIC for users and revenue-optimal over all BNE for regular distributions, giving on-chain simplicity and off-chain influence proofness; but collusion lets user $i$ bid $\phi^{-1}(v_i)$ to capture slots where the $k$th-largest virtual value is below $v_i$, increasing cartel utility [s:019][s:020][s:026].
5. **Analyze winner-pays-bid:** Two equilibria exist—$\sigma_{\text{val}}^{\text{onCG}}$ (users below reserve bid their value) and $\sigma_0^{\text{onCG}}$ (users below reserve bid zero)—with different simplicity profiles, demonstrating that simplicity is an equilibrium property, not a mechanism property [s:034][s:036][s:039].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with $n=3$ users, block capacity $k=1$, and a regular distribution where the virtual value function is $\phi(v) = 2v - 1$ (corresponding to a uniform distribution on $[0,1]$). The monopoly reserve is $a_{\text{m}} = \phi^{-1}(0) = 0.5$ [d:toy_check].

**EIP-1559 off-chain attack:** Suppose the posted price is $p = 0.3$. The miner's optimal off-chain mechanism posts price $\phi^{-1}(p) = \phi^{-1}(0.3) = 0.65$ off-chain. Users with $v_i \geq 0.65$ pay $0.65 - 0.3 = 0.35$ to the miner and burn $0.3$ on-chain. The miner earns $0.35$ per included user—strictly positive—violating off-chain influence proofness [d:toy_check].

**C$(k+1)$PA collusion:** User $i$ with $v_i = 0.8$ colludes with the miner. The colluding user bids $\phi^{-1}(v_i) = \phi^{-1}(0.8) = 0.9$. If the other users' $k$th-largest bid has virtual value below $0.8$, user $i$ displaces them, increasing the grand auctioneer's (miner + user $i$) joint utility [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Virtual value function for uniform [0,1]: phi(v) = 2v - 1
def phi(v):
    return 2 * v - 1

def phi_inv(p):
    return (p + 1) / 2

# EIP-1559 off-chain attack verification
p = 0.3  # posted on-chain price
off_chain_price = phi_inv(p)  # miner's optimal off-chain posted price
miner_revenue_per_user = off_chain_price - p  # miner's take

assert abs(off_chain_price - 0.65) < 1e-10, "Off-chain price should be 0.65"
assert abs(miner_revenue_per_user - 0.35) < 1e-10, "Miner earns 0.35 per user off-chain"
assert miner_revenue_per_user > 0, "Miner has positive off-chain revenue => EIP-1559 not off-chain influence proof"

# C(k+1)PA collusion: user i with v_i=0.8 bids phi_inv(0.8)
v_i = 0.8
collusion_bid = phi_inv(v_i)
assert abs(collusion_bid - 0.9) < 1e-10, "Colluding user bids 0.9"

# Verify: if other user has v_j=0.4, virtual value phi(0.4) = -0.2 < v_i = 0.8
v_j = 0.4
assert phi(v_j) < v_i, "Colluding user displaces lower-virtual-value bid"
```

## 6. Verification & Where It Breaks

The three-property framework cleanly separates mechanisms: EIP-1559 satisfies on-chain simplicity and strong collusion proofness but fails off-chain influence proofness [s:009][s:012]; C$(k+1)$PA satisfies on-chain simplicity and off-chain influence proofness but fails strong collusion proofness [s:018][s:023]; winner-pays-bid fails on-chain user simplicity in both its equilibria [s:036][s:039]. The strong collusion proofness failure in C$(k+1)$PA is mitigated by two observations: (1) under weak collusion proofness (where the colluding user must strategically participate in the proposed contract), C$(k+1)$PA satisfies the property [s:028]; (2) even under strong collusion, non-colluding users' best responses are unaffected—they continue bidding truthfully [s:029]. The framework breaks down when considering mechanisms with finite block capacity where EIP-1559's tips and fee caps become strategically relevant, as the simplified unlimited-supply analysis no longer applies [s:007]. Additionally, the paper's results assume regular distributions; for irregular distributions, the monopoly reserve and virtual value monotonicity arguments require modification [s:017][s:026].
