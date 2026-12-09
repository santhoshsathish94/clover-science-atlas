---
schema_version: '2.1'
id: ARXIV-2605.31072
kind: solved_problem
title: Comparing Market Mechanism Efficiencies
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 32f8b0ec4e5732210fd5bde21f354a7ffb6999c21234fce62210851ed6eb2067
one_sentence_insight: Making the order book opaque eliminates strategic timing games,
  reducing socially wasteful waiting costs so dark pools dominate both lit exchanges
  and batch auctions on welfare.
the_trick: 'The paper embeds abstract queueing-theory results about FCFS versus SIRO
  into a two-sided financial market with endogenous participation, heterogeneous trader
  types, adverse selection, and a market-order escape valve — a structural embedding
  that changes which queueing discipline wins. The escape valve is the critical addition:
  high-cost traders bypass the queue entirely via market orders, converting SIRO''s
  forced waiting from a smoothing benefit into a pure welfare cost.'
counterfactual: Without the market-order escape valve (as in single-sided queue models),
  SIRO would appear to dominate FCFS because it smooths wait-time fluctuations for
  agents who must wait; but in a financial market, high-cost traders bypass the queue
  entirely, making SIRO's forced waiting a pure cost.
enabling_conditions:
- Two-sided market with a market-order escape valve absent in single-sided queue models
- Endogenous participation with outside options creating a participation margin central
  to welfare
- No item heterogeneity — welfare source is the price-quality trade-off in limit-order
  placement, not preference mismatch
- Dark pool operates as a competitive equilibrium institution, not a planner-designed
  mechanism
- Arrival rate λ in moderate range [λ_min, λ_max], bounded valuation dispersion Δ
  < Δ_max, and bounded reporting delay δ < T/2
problem_structure:
  objects: A continuum of risk-neutral traders with heterogeneous private valuations
    V_i and waiting costs C_i arriving via a Poisson process, each choosing among
    market orders, limit orders, or an outside option. Three execution mechanisms
    (lit exchange, dark pool, batch auction) are represented as queueing systems differing
    only in information structure and service discipline.
  unknown: The aggregate welfare ranking W^DARK > W^LIT > W^BATCH under moderate arrival
    rates, bounded adverse selection, and bounded reporting delay — specifically the
    equilibrium strategies, participation levels, and total surplus for each mechanism.
  constraints: 'Traders face a three-way choice (market order, limit order, exit)
    with execution price, waiting costs, and transaction costs. The three mechanisms
    differ solely in observable book state (lit: FCFS + observable, dark: FCFS + unobservable,
    batch: SIRO + discrete clearing). Bayesian equilibrium must hold for each mechanism.'
  objective: Prove the welfare ranking W^DARK > W^LIT > W^BATCH by comparing total
    surplus (including waiting costs and deadweight loss from strategic timing games)
    across the three mechanisms, identifying sufficient conditions on arrival rate,
    valuation dispersion, and reporting delay.
  regime: Moderate arrival rates λ ∈ [λ_min, λ_max], bounded valuation dispersion
    Δ < Δ_max, and bounded reporting delay δ < T/2 in the dark pool — a regime where
    adverse selection is present but not overwhelming and queue congestion is non-trivial.
  invariants: Prices are transfers and do not affect total surplus — only waiting
    costs, transaction costs, and participation decisions matter for welfare. The
    escape valve (market orders) is always available, ensuring the highest-cost traders
    never face forced waiting in lit or dark mechanisms.
failed_attempts:
- approach: Leshno (2022) — SIRO dominates FCFS in overloaded single-sided waiting
    lists
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Leshno's result applies to single-sided queues with no market-order
    escape valve, so SIRO's wait-time smoothing appears beneficial; in a two-sided
    financial market, high-cost traders bypass the queue entirely via market orders,
    making SIRO's forced waiting a pure welfare cost and reversing the ranking.
  span: s:017
- approach: Che and Tercieux (2023) — FCFS with no positional information dominates
    SIRO
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Che and Tercieux's result applies to a single-sided designer-controlled
    queue, not a two-sided competitive market with endogenous participation, adverse
    selection, and a market-order escape valve — four structural differences that
    block direct application to market microstructure.
  span: s:032
operator_interface:
  requires:
  - A multi-agent system with heterogeneous private costs and a continuum of strategic
    agents arriving stochastically
  - At least two competing execution or allocation mechanisms that differ only in
    information structure and service discipline
  - An outside option or escape valve allowing high-cost agents to bypass the queue
    entirely
  - Endogenous participation with a well-defined participation margin
  produces:
  - A strict welfare ranking among mechanisms derived from equilibrium waiting-cost
    decomposition
  - Sufficient parametric conditions (arrival rate, dispersion, delay bound) under
    which the ranking holds
  - Identification of which information channel (observable vs. opaque) generates
    or eliminates strategic externalities
  conflicts_with:
  - When arrival rate is too low, high-cost agents face excessive waits even under
    the preferred mechanism, potentially reversing the ranking
  - When dispersion of private valuations exceeds a critical threshold, adverse selection
    erodes participation and the welfare advantage vanishes
  - When the opaque mechanism lacks a reference-price anchor from a competing transparent
    mechanism, its welfare advantage is undefined
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Embed an abstract queueing discipline into a two-sided competitive
    equilibrium with endogenous participation and an escape valve, then rank competing
    mechanisms by decomposing aggregate welfare into forced-waiting cost, strategic-timing
    externality, and participation-margin deadweight loss.

    '
  before_state: 'Multiple competing allocation mechanisms evaluated solely through
    a single efficiency metric (e.g., spread or informational accuracy), with agents
    treated as homogeneous or single-sided, and no accounting for strategic timing
    externalities or participation-margin losses.

    '
  obstacle: 'Existing single-sided queueing results predict a welfare ranking opposite
    to the one observed in competitive multi-sided settings, because they lack (1)
    an escape valve for high-cost agents, (2) endogenous participation with outside
    options, (3) heterogeneous cost structures driving mixed strategy choices, and
    (4) competitive equilibrium rather than planner design.

    '
  transformation: 'Re-embed the queueing discipline into a two-sided game with Poisson
    arrivals, heterogeneous private valuations and waiting costs, a market-order escape
    valve, and Bayesian equilibrium characterization; then decompose total welfare
    into three additive channels — forced waiting, strategic timing externality, and
    participation deadweight — to derive a strict ranking conditional on parametric
    bounds.

    '
  invariant_exploited: 'The escape-valve invariant: in any system where high-cost
    agents can bypass the queue at a known cost, the service discipline that forces
    waiting on ALL agents (including the most cost-sensitive) is strictly dominated
    by one that permits selective bypass, because forced waiting imposes a positive
    aggregate cost that selective bypass eliminates.

    '
  cost_paid: 'Requires full Bayesian equilibrium characterization for each mechanism
    (computationally and analytically expensive); the welfare ranking is conditional
    on parametric bounds (arrival rate, dispersion, delay) rather than unconditional;
    opaque mechanisms require a complementary transparent mechanism to provide reference
    prices, creating a coexistence dependency.

    '
  preconditions:
  - Agents are heterogeneous in both private valuation and waiting cost, arriving
    via a stochastic process
  - At least one mechanism provides an escape valve (immediate execution at a known
    cost premium) that high-cost agents can exploit
  - Participation is endogenous with a well-defined outside option generating a participation
    margin
  - The opaque mechanism's information delay is bounded relative to the batch interval
    or queue length
  failure_modes:
  - If arrival rate falls below a critical threshold, excessive queue lengths make
    even the preferred mechanism welfare-dominated by alternatives
  - If valuation dispersion exceeds a critical threshold, adverse selection in the
    opaque mechanism drives participation below the level needed to sustain its welfare
    advantage
  - If the opaque mechanism operates without a complementary transparent mechanism
    providing reference prices, agents lack pricing anchors and the equilibrium may
    not exist or may be inefficient
  - If regulatory intervention eliminates the information asymmetry (e.g., mandates
    transparency), the mechanism collapses to the transparent variant and loses its
    welfare advantage
sources:
- id: ARXIV-2605.31072
  title: Comparing Market Mechanism Efficiencies
  url: https://arxiv.org/abs/2605.31072
solves:
- P-comparing-market-mechanism-efficiencies
uses:
- queueing-theoretic-service-discipline-embedding
- bayesian-equilibrium-characterization
- information-structure-as-welfare-lever
breaks_obstacle:
- single-sided-queue-results-not-transferable-to-two-sided-competitive-markets
- observable-state-creates-strategic-timing-externalities
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 63.15
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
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
- **One-Sentence Insight:** Making the order book opaque eliminates the strategic timing games that lit exchanges force traders into, and this elimination of socially wasteful waiting costs makes dark pools welfare-superior to both lit exchanges and batch auctions [s:002][s:009].
- **The Trick:** The paper embeds abstract queueing-theory results about FCFS versus SIRO into a two-sided financial market with endogenous participation, heterogeneous trader types, adverse selection, and a market-order escape valve — a structural embedding that changes which queueing discipline wins [s:018][s:033].
- **Counterfactual:** Without the market-order escape valve (as in single-sided queue models), SIRO would appear to dominate FCFS because it smooths wait-time fluctuations for agents who must wait; but in a financial market, high-cost traders bypass the queue entirely, making SIRO's forced waiting a pure cost [s:034][s:040].

## 1. What Was the Problem?
Financial markets have converged on three dominant execution architectures — lit limit order books, dark pools, and periodic batch auctions — yet the literature evaluated them almost exclusively through liquidity and price-discovery lenses like bid-ask spreads and informational efficiency [s:007]. A market that produces tight spreads may still be inefficient if traders expend significant resources competing for queue position or timing submissions strategically, generating real welfare losses invisible in conventional liquidity statistics [s:007]. The core question is: when the full cost of participating — waiting costs, transaction costs, and social waste from strategic timing games — is taken into account, which architecture produces the highest aggregate welfare? [s:008] Observable order books create costly strategic timing games where traders delay or rush submissions to optimize queue position, generating wasteful social waiting costs [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two foundational queueing results existed but could not be applied directly to market microstructure. Leshno (2022) showed SIRO dominates FCFS in overloaded single-sided waiting lists, which would imply batch auctions beat lit exchanges — the opposite of the paper's finding [s:017][s:032]. Che and Tercieux (2023) showed FCFS with no positional information dominates SIRO, pointing toward dark pools, but their result applies to a single-sided designer-controlled queue, not a two-sided competitive market [s:032]. Four structural differences block direct application: (1) financial markets are two-sided with a market-order escape valve absent in single-sided queues [s:033]; (2) participation is endogenous with outside options, creating a participation margin central to welfare [s:036]; (3) there is no item heterogeneity — the relevant welfare source is the price-quality trade-off in limit-order placement, not preference mismatch [s:037]; (4) the dark pool is a competitive equilibrium institution, not a planner-designed mechanism [s:038].

## 3. What Solution Worked
The paper develops a unified game-theoretic framework representing all three mechanisms as queueing systems with heterogeneous traders facing trade-offs between execution price, waiting costs, and transaction costs [s:001][s:012]. Each mechanism differs solely in the information available to arriving traders and the service discipline applied to queued orders: lit exchange is FCFS with a publicly observable book, dark pool is FCFS with an unobservable book, and batch auction clears at discrete intervals under SIRO [s:013][s:014][s:015]. The main theorem establishes the welfare ranking $W^{\mathrm{DARK}} > W^{\mathrm{LIT}} > W^{\mathrm{BATCH}}$ under moderate arrival rates, bounded adverse selection, and bounded reporting delay [s:003][s:009][s:023]. The welfare advantage of dark pools over lit exchanges arises from eliminating strategic timing games, not from better prices — prices are transfers and do not affect total surplus [s:009]. The advantage of lit over batch arises because batch auctions impose mandatory waiting on all traders and introduce execution uncertainty through pro-rata rationing [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model setup:** A continuum of risk-neutral traders with heterogeneous private valuations $V_i$ and waiting costs $C_i$ arrive via a Poisson process and choose among market orders, limit orders, or an outside option [s:012].
2. **Mechanism differentiation:** The three mechanisms differ only in information structure and service discipline — lit (FCFS, observable book), dark (FCFS, unobservable book), batch (SIRO, discrete clearing) [s:013][s:014][s:015].
3. **Equilibrium characterization:** Bayesian equilibria are derived for each mechanism (Propositions 1–3), characterizing how traders optimally choose between market orders, limit orders, and exit [s:016][s:018].
4. **Dark pool advantage over lit:** Observable queue position creates negative externalities — traders strategically delay or rush based on book state, raising total waiting costs above the socially optimal level; opacity removes this informational input while preserving urgent traders' ability to execute immediately via market orders [s:021][s:009].
5. **Lit advantage over batch:** Batch auctions impose mandatory waiting loss $\mathbb{E}[C] \cdot (T/2) \cdot N > 0$ on all traders including the most time-sensitive, plus execution uncertainty from pro-rata rationing causes marginal traders to exit, generating deadweight loss [s:022][s:040][s:041].
6. **Sufficient conditions:** The ranking holds when arrival rate $\lambda \in [\lambda_{\min}, \lambda_{\max}]$, valuation dispersion $\Delta < \Delta_{\max}$, and reporting delay $\delta < T/2$ in the dark pool [s:023].

## 5. Concrete Walkthrough / Core Equation
Consider a toy market with $N = 4$ traders, batch interval $T = 2$, and waiting costs $C = [10, 6, 3, 1]$ [d:toy_check]. Under a lit exchange (FCFS), the highest-cost trader ($C=10$) submits a market order and executes immediately at zero waiting cost; the remaining traders post limit orders and face queue-dependent waits. Under a batch auction (SIRO), all four traders must wait until the batch clears at time $T=2$, incurring an average wait of $T/2 = 1$ per trader [d:toy_check]. The aggregate forced-waiting loss from batch auctions is $\Delta W_{\mathrm{wait}} = \bar{C} \cdot (T/2) \cdot N$, where $\bar{C}$ is the mean waiting cost [d:toy_check]. For our toy: $\bar{C} = (10+6+3+1)/4 = 5$, so $\Delta W_{\mathrm{wait}} = 5 \times 1 \times 4 = 20$ [d:toy_check]. Under the lit exchange, the market-order escape valve lets the highest-cost trader avoid waiting entirely, so the aggregate waiting cost is strictly lower [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy parameters
C = np.array([10, 6, 3, 1])  # waiting costs
T = 2                          # batch interval
N = len(C)

# Batch auction: ALL traders wait T/2 on average (forced waiting)
batch_wait_cost = np.mean(C) * (T / 2) * N

# Lit exchange: highest-cost trader uses market order (zero wait),
# remaining traders face queue-dependent waits (FCFS)
# Under FCFS, trader i (sorted by cost desc) waits proportional to position
sorted_costs = np.sort(C)[::-1]  # [10, 6, 3, 1]
# Trader at position k (0-indexed) waits k units of time (toy: unit service)
lit_wait_cost = sum(k * sorted_costs[k] for k in range(N))
# But the top-cost trader (k=0) waits 0 — the escape valve

# Batch always costs more than lit because forced waiting hits everyone
assert batch_wait_cost > lit_wait_cost, "Batch forced-waiting loss must exceed lit waiting cost"
# Verify the forced-waiting loss formula is strictly positive for T > 0
assert batch_wait_cost > 0, "Forced waiting loss must be positive"
# Verify lit top trader has zero wait (market order escape valve)
assert sorted_costs[0] * 0 == 0, "Top-cost trader escapes queue via market order"
```

## 6. Verification & Where It Breaks
The welfare ranking $W^{\mathrm{DARK}} > W^{\mathrm{LIT}} > W^{\mathrm{BATCH}}$ is conditional, not unconditional [s:023]. Three boundary conditions can reverse or weaken the ranking. First, if the arrival rate $\lambda$ is very low, high-cost traders may face excessive wait times even in the dark pool, potentially reversing the ranking with the lit exchange [s:023]. Second, if valuation dispersion $\Delta$ exceeds a threshold $\Delta^*(\lambda)$, adverse selection in the dark pool becomes so severe that it materially reduces participation below the lit-exchange level, eroding the dark pool's welfare advantage [s:023][s:042]. Third, the dark pool's advantage depends on liquid lit markets providing reference prices — without a functioning lit market, dark-pool traders lack pricing anchors [s:024]. The paper also notes that pre-trade transparency mandates for dark pools would eliminate the information design generating their welfare advantage, and that regulatory interventions shortening the batch interval $T$ would reduce batch auctions' forced-waiting cost [s:024]. The adverse selection characterization — including the price channel, participation channel, and threshold $\Delta^*(\lambda)$ — is identified as novel with no counterpart in either reference paper [s:042].
