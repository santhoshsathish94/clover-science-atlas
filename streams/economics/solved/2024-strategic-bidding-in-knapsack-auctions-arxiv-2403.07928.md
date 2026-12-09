---
schema_version: '2.1'
id: ARXIV-2403.07928
kind: solved_problem
title: Strategic Bidding in Knapsack Auctions
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: f26c4a36e13526f103de2afe44c2b98731a107e321249a63baf08dc51a78e398
one_sentence_insight: In knapsack auctions with public sizes and private values, the
  uniform-price auction is the unique dominant-strategy incentive-compatible mechanism,
  yet it generates lower revenue than discriminatory or generalized second-price formats.
the_trick: The Greedy allocation rule—ranking objects by per-unit bid and packing
  until the next object doesn't fit—is monotone in each bidder's bid, which by Myerson's
  Lemma guarantees a unique DSIC payment rule. That unique payment rule turns out
  to be exactly the uniform-price rule where every winner pays the per-unit bid of
  the highest losing bidder, making UP the only truthful mechanism in this setting.
counterfactual: Without the monotonicity guarantee from Myerson's Lemma, one might
  have assumed (as in prior multi-unit auction literature) that UP would suffer from
  untruthful bidding and demand reduction, when in fact the knapsack structure flips
  that intuition entirely. Without uniqueness, multiple payment rules could coexist,
  leaving designers without a clear canonical mechanism.
enabling_conditions:
- Object sizes are publicly known to all bidders
- Values are independently drawn from a continuous distribution
- Single-parameter environment (each bidder has one private value)
- Allocation rule is Greedy (sort by per-unit bid, pack until capacity exhausted)
- Greedy allocation is monotone in each bidder's bid
problem_structure:
  objects: A knapsack of fixed capacity K, N indivisible objects each with a known
    public size k_i and a privately known value v_i, and a set of bidders submitting
    per-unit bids.
  unknown: The unique dominant-strategy incentive-compatible payment rule that implements
    truthful bidding under the Greedy allocation.
  constraints: Total sizes of selected objects must not exceed capacity K; sizes are
    public; values are private and independently drawn; the allocation rule is Greedy
    (not socially optimal).
  objective: Prove that the uniform-price auction is the unique DSIC mechanism and
    characterize its revenue relative to DP and GSP alternatives.
  regime: Finite combinatorial auction setting with indivisible objects; no asymptotic
    regime—results hold for any finite number of bidders and objects under independent
    private values.
  invariants: Monotonicity of the Greedy allocation rule in each bidder's bid; the
    critical bid for every winner equals the highest losing per-unit bid regardless
    of whether removing that winner lets additional losers fit.
failed_attempts:
- approach: VCG (Vickrey-Clarke-Groves) mechanism applied to knapsack auctions
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Computing VCG payments requires knowing the socially optimal allocation,
    which is NP-hard for the knapsack problem, making VCG payments themselves computationally
    intractable.
  span: s:010
- approach: VCG payments with a tractable Greedy approximation replacing optimal allocation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Even when the optimal allocation is replaced by the Greedy algorithm,
    VCG payments are no longer necessarily truthful because a highest losing bidder
    could benefit from overbidding—paying a higher per-unit rate on only a small fraction
    of their capacity while still netting positive payoff, which is impossible under
    uniform pricing.
  span: s:032
- approach: Prior knapsack auction literature seeking a truthful equilibrium via broad
    mechanism design
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior literature focused almost entirely on broad mechanism design
    seeking a truthful equilibrium without examining whether any practical auction
    format achieves truthfulness given a Greedy allocation rule, leaving the specific
    question of UP versus DP versus GSP unaddressed.
  span: s:010
operator_interface:
  requires:
  - A single-parameter private-value environment where each agent's type reduces to
    one scalar (per-unit value)
  - A monotone allocation rule computable in polynomial time (e.g., greedy ranking
    by per-unit bid)
  - Publicly known item sizes or resource consumptions so that per-unit bids are well-defined
  produces:
  - A unique DSIC payment rule (uniform-price) fully determined by the monotone allocation
    rule via Myerson's critical-bid characterization
  - Dominant-strategy truthful bidding as a weakly dominant strategy for every agent
  conflicts_with:
  - Multi-parameter or correlated-value environments where per-unit bids are not well-defined
    or monotonicity fails
  - Settings requiring revenue maximization rather than incentive compatibility (DP/GSP
    outperform UP on revenue)
  - Combinatorial settings where the optimal allocation is NP-hard and no tractable
    monotone surrogate exists
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A monotone allocation rule over a constrained resource-packing problem
    uniquely determines a dominant-strategy incentive-compatible payment rule via
    the critical-bid characterization, yielding a uniform-price mechanism that is
    the sole DSIC format for the setting.

    '
  before_state: 'A multi-agent allocation problem with private scalar valuations,
    publicly known resource consumptions, and a finite capacity constraint; multiple
    candidate auction formats (uniform-price, discriminatory-price, generalized second-price)
    are available, and the socially optimal allocation is computationally intractable.

    '
  obstacle: 'The standard truthful mechanism (VCG) requires computing the optimal
    allocation, which is NP-hard; substituting a tractable approximate allocation
    (greedy) into VCG destroys incentive compatibility because non-uniform payments
    create overbidding incentives for marginal losers.

    '
  transformation: 'Prove that the greedy allocation rule (rank by per-unit bid, pack
    until capacity exhausted) is monotone in each agent''s bid, then invoke Myerson''s
    Lemma to derive the unique DSIC payment rule—shown to be exactly the uniform-price
    rule where every winner pays the per-unit bid of the highest-ranked loser.

    '
  invariant_exploited: 'Monotonicity of the greedy allocation rule: raising an agent''s
    per-unit bid never removes that agent from the winning set, which is the necessary
    and sufficient condition for a unique DSIC payment rule to exist.

    '
  cost_paid: 'Allocative efficiency is sacrificed because the greedy rule can leave
    unused capacity when a smaller subsequent item would fit; revenue is sub-maximal
    compared to discriminatory-price or GSP formats; the result holds only under independent
    private values with publicly known sizes.

    '
  preconditions:
  - Single-parameter environment (each agent's private type is a scalar per-unit value)
  - Item sizes or resource consumptions are publicly observable
  - A polynomial-time monotone allocation rule exists (greedy suffices)
  - Values are independently drawn from a known continuous distribution
  failure_modes:
  - Correlated values or private sizes break the single-parameter structure, invalidating
    Myerson's uniqueness argument
  - If the allocation rule is non-monotone (e.g., a different packing heuristic),
    the critical-bid characterization no longer yields a unique DSIC payment
  - Revenue-maximizing designs (Myerson reserve prices, DP auctions) are incompatible
    with the DSIC guarantee of uniform pricing
sources:
- id: ARXIV-2403.07928
  title: Strategic Bidding in Knapsack Auctions
  url: https://arxiv.org/abs/2403.07928
solves:
- P-strategic-bidding-in-knapsack-auctions
uses:
- monotone_allocation_to_unique_dsic_payment_mapping
- greedy_ranking_and_packing
breaks_obstacle:
- vcg_intractability_under_np_hard_optimal_allocation
- non_uniform_payment_induces_overbidding_in_combinatorial_settings
depends_on: []
combines_with:
- ARXIV-2106.01340
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.06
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
- **One-Sentence Insight:** In a knapsack auction where object values are private but sizes are public, the uniform-price (UP) auction is the unique dominant-strategy incentive-compatible mechanism, yet it generates significantly lower revenue than discriminatory-price (DP) or generalized second-price (GSP) auctions [s:007].
- **The Trick:** The Greedy allocation rule—ranking objects by per-unit bid and packing until the next object doesn't fit—is monotone in each bidder's bid, which by Myerson's Lemma guarantees a unique DSIC payment rule, and that rule turns out to be exactly the uniform-price rule where every winner pays the per-unit bid of the highest losing bidder [s:025][s:031].
- **Counterfactual:** Without this uniqueness result, one might have assumed (as in the literature on multi-unit auctions) that UP would suffer from untruthful bids and demand reduction, when in fact the knapsack setting makes UP the unique DSIC mechanism [s:018].

## 1. What Was the Problem?
The knapsack problem asks: given a knapsack of capacity $K$ and $N$ indivisible objects each with a known size $k_i$ and a privately known value $v_i$, which subset of objects maximizes total value while fitting? [s:014][s:015]. With divisible objects, a Greedy algorithm (sort by value-per-unit, fill until full) is optimal, but with indivisible objects the problem is NP-hard with no polynomial-time solution [s:009]. The paper translates this into a market design problem: a seller owns knapsack space and buyers submit bids for their objects, with sizes public but values private [s:006]. The core question is whether any of three standard multi-unit auction formats—uniform price (UP), discriminatory price (DP), and generalized second price (GSP)—can implement truthful bidding and efficient allocation when the allocation rule itself (Greedy) is sub-optimal [s:003][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard tool for truthful mechanism design in combinatorial settings is the VCG mechanism, but it breaks down here for two compounding reasons. First, computing VCG payments requires knowing the socially optimal allocation, which is NP-hard for the knapsack problem—so VCG payments themselves are computationally intractable [s:010]. Second, even if one replaces the optimal allocation with a tractable approximation like the Greedy algorithm, VCG payments are no longer necessarily truthful [s:010]. The paper demonstrates this concretely: a highest losing bidder could benefit from overbidding the last winner because they would only pay a higher per-unit rate on a small fraction of their capacity, still netting positive payoff—something impossible under UP where the per-unit price applies to all units [s:032]. Prior literature on knapsack auctions focused almost entirely on a broad mechanism design approach seeking a truthful equilibrium, without examining whether any practical auction format achieves truthfulness given a Greedy allocation rule [s:010].

## 3. What Solution Worked
The paper proves that the UP auction—where every packed bidder pays the same per-unit price equal to the highest per-unit bid among losers—is the unique DSIC mechanism for knapsack auctions [s:019][s:031]. The proof proceeds in two parts. First, incentive compatibility: bidding $b_i = v_i / k_i$ weakly dominates any overbid (which risks negative payoff on all units) and weakly dominates any underbid (which risks losing a profitable allocation) [s:020][s:021]. Second, uniqueness: by Myerson's Lemma, the Greedy allocation rule is monotone (raising your bid never removes you from the winning set), so a unique DSIC payment rule exists, and the critical bid for every winner equals $b_{m+1}$, the per-unit bid of the first losing bidder—exactly the UP payment rule [s:025][s:026][s:030][s:031]. The paper also shows via lab experiments and AI-enriched Q-learning simulations that UP achieves the highest truthful bidding and efficiency, while DP and GSP generate superior revenue [s:003][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Setup:** Each buyer $i$ has an object of public size $k_i$ and private value $v_i$; total sizes exceed capacity $K$, so not all can be packed [s:014][s:015]. Bidders submit bids $B_i$; the auctioneer ranks by per-unit bid $b_i = B_i / k_i$ and applies the Greedy algorithm, packing from highest per-unit bid downward until the next object doesn't fit [s:016].
2. **UP payment rule:** Every winner pays $k_i \cdot b_j$ where $b_j$ is the highest per-unit bid among losers [s:017]. This means all winners pay the same per-unit rate [s:018].
3. **No incentive to overbid:** If bidder $i$ bids $b'_i > v_i / k_i$ and wins, they pay $b_j$ per unit; if $b_j > v_i / k_i$, they earn negative payoff on every unit—strictly worse than truthful bidding which yields zero [s:020].
4. **No incentive to underbid:** If bidder $i$ bids $b''_i < v_i / k_i$, they might lose an allocation that would have been profitable when the cutoff bid falls between $b''_i$ and $v_i / k_i$ [s:021].
5. **Uniqueness via Myerson:** The Greedy allocation is monotone in each bid, so by Myerson's Lemma a unique DSIC payment rule exists [s:022][s:025]. The critical bid $\hat{z}$ for any winner equals $b_{m+1}$ in all cases—whether or not removing that winner lets additional losers fit [s:029][s:030]. Since UP is the only DSIC mechanism, VCG cannot be truthful [s:031][s:033].
6. **Efficiency caveat:** UP is truthful but not necessarily efficient, because the Greedy algorithm itself can leave knapsack space unused even when a smaller subsequent object would fit [s:036][s:037].

## 5. Concrete Walkthrough / Core Equation
Consider a knapsack with capacity $K = 10$ and three bidders [d:toy_check]:
- Bidder 1: size $k_1 = 4$, value $v_1 = 12$ → per-unit bid $b_1 = 3.0$ [d:toy_check]
- Bidder 2: size $k_2 = 5$, value $v_2 = 10$ → per-unit bid $b_2 = 2.0$ [d:toy_check]
- Bidder 3: size $k_3 = 3$, value $v_3 = 3$ → per-unit bid $b_3 = 1.0$ [d:toy_check]

Greedy packs Bidder 1 (4 units used, 6 remaining), then Bidder 2 (9 units used, 1 remaining). Bidder 3 (size 3) doesn't fit, so the highest losing per-unit bid is $b_3 = 1.0$. Under UP, both winners pay $1.0$ per unit: Bidder 1 pays $4.0$ (payoff $= 12 - 4 = 8$), Bidder 2 pays $5.0$ (payoff $= 10 - 5 = 5$). If Bidder 1 overbids to $b'_1 = 4.0$, they still pay $b_3 = 1.0$ per unit (same payoff), confirming no gain from overbidding. If Bidder 2 underbids to $0.9$, Bidder 2 drops below Bidder 3 in the ranking, and the Greedy algorithm packs Bidder 1 (4 units) then Bidder 3 (3 units), leaving 3 units—Bidder 2 (size 5) doesn't fit, losing payoff 5. This confirms truthful bidding is optimal [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def greedy_knapsack(bids, sizes, K):
    """Rank by per-unit bid descending, pack greedily, return winners and cutoff bid."""
    n = len(bids)
    order = np.argsort(-bids)  # descending per-unit bid
    used = 0
    winners = []
    cutoff = None
    for idx in order:
        if used + sizes[idx] <= K:
            winners.append(idx)
            used += sizes[idx]
        else:
            cutoff = bids[idx]
            break
    if cutoff is None:
        cutoff = 0.0
    return winners, cutoff, used

# Toy instance
K = 10
sizes = np.array([4, 5, 3])
values = np.array([12, 10, 3])
bids = values / sizes  # truthful bids: [3.0, 2.0, 1.0]

winners, cutoff, used = greedy_knapsack(bids, sizes, K)
print(f"Winners: {winners}, Cutoff bid: {cutoff}, Used: {used}")

# UP payments: each winner pays cutoff * size
up_payments = {w: cutoff * sizes[w] for w in winners}
up_payoffs = {w: values[w] - up_payments[w] for w in winners}
print(f"UP payments: {up_payments}")
print(f"UP payoffs: {up_payoffs}")

# Verify truthful bidding yields positive payoffs for winners
assert all(p > 0 for p in up_payoffs.values()), "Truthful payoffs should be positive"

# Verify Bidder 1 cannot improve by overbidding (still pays cutoff)
bids_over = bids.copy()
bids_over[0] = 4.0  # overbid
winners_o, cutoff_o, _ = greedy_knapsack(bids_over, sizes, K)
payoff_over_1 = values[0] - cutoff_o * sizes[0]
assert payoff_over_1 <= up_payoffs[0], "Overbidding should not improve payoff"

# Verify Bidder 2 underbidding causes loss
bids_under = bids.copy()
bids_under[1] = 0.9  # underbid below bidder 3
winners_u, cutoff_u, _ = greedy_knapsack(bids_under, sizes, K)
assert 1 not in winners_u, "Underbidding should cause Bidder 2 to lose"

# Verify UP cutoff equals highest losing per-unit bid
assert cutoff == bids[2], "Cutoff should equal highest losing per-unit bid"
print("All assertions passed!")
```

## 6. Verification & Where It Breaks
The UP auction's DSIC property is verified through both a direct dominance argument and Myerson's uniqueness theorem, making it robust within the single-parameter domain [s:019][s:031]. However, truthfulness does not imply efficiency: the Greedy allocation rule can leave unused knapsack space when a smaller subsequent object would fit, and no payment rule can fix this allocation inefficiency [s:036][s:037]. The paper's experiments and AI simulations confirm that while UP achieves the highest truthful bidding and efficiency among the three formats, DP and GSP generate superior revenue—creating a genuine design trade-off [s:003][s:007]. The GSP auction, used by internet search engines, lacks a truthful equilibrium in this knapsack setting just as it does in advertising contexts [s:011]. The VCG mechanism is provably non-truthful here because its payment rule is non-uniform and creates overbidding incentives for highest losing bidders [s:032][s:033]. The results hold under the assumption that sizes are public and values are independently drawn from a continuous distribution $F(\cdot)$ [s:015]; correlated values or private sizes would require different analysis.
