---
schema_version: '2.1'
id: ARXIV-2410.12723
kind: solved_problem
title: Federated Learning and Free-riding in a Competitive Market
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 7d9644dc7a4f584cfcb49cb686efcc8c00a7cdacc70be220149416d572a13633
one_sentence_insight: Firms in a competitive market still fully contribute data to
  federated learning because quality-driven profit gains outweigh the competitive
  damage of helping a rival.
the_trick: Embed the FL data-contribution decision inside a three-stage Hotelling-style
  price-competition game so that free-riding is priced through its downstream effect
  on the rival's product quality, demand, and profit rather than treated as an abstract
  incentive problem. Backward induction then reveals that the positive own-quality
  effect always dominates the negative rival-boost effect, making full contribution
  the equilibrium even under free-riding incentives.
counterfactual: Without the competitive-market pricing layer, the benefit of free-riding—helping
  a rival improve quality, expand market share, and raise profits—remains invisible,
  so one cannot predict when FL formation actually collapses. The dominant firm's
  reluctance to form FL would appear unexplainable rather than being driven by product
  substitutability γ and the data gap D₁ − D₂.
enabling_conditions:
- Concavity of the quality-improvement function f(·), ensuring diminishing returns
  to data and bounding the free-rider's quality advantage
- Differentiated-duopoly demand structure with substitution degree γ ∈ [0,1] linking
  quality improvements to prices and profits
- No information overlap between firms' datasets and symmetric training effectiveness
  under FL
- Zero marginal production cost assumption
problem_structure:
  objects: Two competing firms with baseline qualities v₁, v₂, private data holdings
    D₁, D₂, a concave increasing quality function f(·), and a product-substitutability
    parameter γ ∈ [0,1] in a linear differentiated-duopoly demand system.
  unknown: Whether each firm contributes all its data under FL, whether FL forms at
    all (equilibrium participation), and the threshold conditions on γ and D₂ that
    determine FL viability.
  constraints: f(·) must be concave and increasing; γ ∈ [0,1]; zero marginal cost;
    no data overlap; symmetric FL training; three-stage sequential game (contribute
    → price → demand realization).
  objective: Prove that full data contribution is the Nash equilibrium under FL (Lemma
    2), derive the Theorem 1 ratio condition for dominant-firm FL participation, and
    characterize comparative statics of FL formation.
  regime: Two-firm duopoly with finite data pools; no asymptotic or large-sample regime—results
    hold for all parameter values satisfying the structural constraints.
  invariants: The weaker firm always prefers FL (Π₂ᶠˡ > Π₂ᵐˡ unconditionally); the
    quality function's concavity ensures diminishing returns to pooled data; the equilibrium
    pricing formula pᵢ = [(2−γ²)vᵢ − γv₋ᵢ] / (4−γ²) is invariant to the FL/ML regime,
    changing only through quality inputs.
failed_attempts:
- approach: Repeated-game punishment mechanisms to deter free-riding in FL
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These approaches focused on non-competitive settings and did not
    internalize how free-riding interacts with product-market competition, leaving
    the downstream profit effects of helping a rival invisible and unable to predict
    when FL formation actually collapses.
  span: s:010
- approach: Fairness metrics and contractual penalties for FL contribution
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Fairness and contract-based approaches treated free-riding as an
    abstract incentive problem without connecting the FL contribution decision to
    a differentiated-duopoly demand system where quality improvements feed back into
    strategic pricing and profit.
  span: s:011
- approach: Standalone FL contribution models without competitive pricing layer
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a competitive pricing layer, the benefit of free-riding—helping
    a rival improve product quality, expand its market share, and raise profits—remains
    unobservable, so these models cannot identify the conditions under which FL formation
    collapses or persists.
  span: s:009
operator_interface:
  requires:
  - Two or more agents whose private contributions feed a shared quality or capability
    function
  - A downstream competitive stage where quality translates into strategic advantage
    (price, demand, or payoff)
  - A concave increasing aggregation function mapping pooled contributions to shared
    quality
  - A measurable substitutability or interaction parameter governing how much one
    agent's gain hurts another
  produces:
  - A participation-stability condition (threshold on interaction strength and contribution
    asymmetry) determining whether collaboration forms
  - A proof that full contribution is individually rational at the contribution stage
    despite free-riding incentives
  - Comparative statics showing which parameter shifts move the system toward or away
    from collaboration
  conflicts_with:
  - Near-perfect substitutability between agents' outputs (interaction parameter approaching
    its upper bound)
  - Asymmetric contribution where the weaker agent holds disproportionately more of
    the critical resource
  - Non-concave or non-monotone aggregation functions where marginal returns do not
    diminish
  - Multi-agent settings where pairwise profit decomposition does not extend to N>2
    participants without additional structure
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Embed a resource-pooling decision inside a multi-stage game where
    backward induction reveals that a concave aggregation of pooled resources always
    raises the contributor''s own payoff enough to offset the competitive damage of
    helping a rival, yielding a closed-form threshold on the interaction parameter
    for collaboration viability.

    '
  before_state: 'N agents each hold private resources; each faces a binary choice
    to pool or withhold; a downstream competitive stage converts pooled quality into
    strategic payoffs; free-riding incentives exist because pooling benefits rivals.

    '
  obstacle: 'Without a downstream competitive pricing or payoff layer, the net effect
    of contributing (own gain minus rival gain) cannot be evaluated, so the contribution
    decision remains indeterminate and collaboration may spuriously appear unstable.

    '
  transformation: 'Construct a three-stage sequential game (pool → compete → realize
    payoff), solve the competitive sub-game in closed form via Nash equilibrium, then
    substitute equilibrium payoffs back into the pooling stage to compare pooled vs.
    withheld profits, exploiting concavity of the aggregation function to show the
    own-gain term dominates the rival-gain term.

    '
  invariant_exploited: 'Concavity of the aggregation function ensures diminishing
    marginal returns, which bounds the free-rider''s quality advantage and guarantees
    the ratio of marginal quality gains stays within a finite interval; the Nash-equilibrium
    profit formula is a smooth quadratic form in qualities, making the sign of the
    profit difference analytically tractable.

    '
  cost_paid: 'Requires closed-form solvability of the downstream competitive sub-game
    (restricts to linear-quadratic or similar structures); assumes no resource overlap
    between agents; assumes symmetric training or processing effectiveness; limited
    to pairwise analysis unless extended.

    '
  preconditions:
  - Downstream competition admits a closed-form Nash equilibrium in strategic variables
  - Aggregation of pooled resources is concave and increasing (diminishing returns)
  - Payoff is a smooth function of quality differences with a single interaction parameter
  - Agents' resources are non-overlapping (independent information or inputs)
  failure_modes:
  - Interaction parameter exceeds the derived threshold, causing the dominant agent
    to reject collaboration
  - Resource asymmetry reverses (weaker agent holds more), invalidating the assumed
    profit ordering
  - Aggregation function is non-concave, breaking the dominance of own-gain over rival-gain
  - Extension to N>2 agents where pairwise decomposition fails and multi-lateral free-riding
    creates new equilibria
sources:
- id: ARXIV-2410.12723
  title: Federated Learning and Free-riding in a Competitive Market
  url: https://arxiv.org/abs/2410.12723
solves:
- P-federated-learning-and-free-riding-in-a-competitive-mark
uses:
- backward-induction-sequential-decomposition
- concave-diminishing-returns-aggregation
- differentiated-competition-equilibrium
breaks_obstacle:
- free-riding-collapse-without-market-feedback
- missing-link-between-contribution-and-downstream-outcome
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 51.89
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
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
    exec_on: eng-09
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In a competitive product market, firms under federated learning still contribute all their data despite free-riding incentives, because the profit gain from higher product quality and pricing power always dominates the loss from helping a rival—yet the dominant firm may still refuse FL formation when competition is too fierce or the data gap too wide [s:007][s:032].
- **The Trick:** Embed the FL data-contribution decision inside a three-stage Hotelling-style price-competition game (contribute data → set prices → realize demand) so that free-riding is priced through its effect on the rival's product quality, demand, and profit, rather than treated as an abstract incentive problem [s:021][s:012].
- **Counterfactual:** Without the competitive-market pricing layer, one cannot see that the dominant firm's reluctance to form FL is driven by the degree of product substitutability γ and the information gap D₁ − D₂, not by any algorithmic flaw in FL itself [s:041][s:042].

## 1. What Was the Problem?
Federated learning lets multiple firms collaboratively train a shared model without exchanging raw data, but in a competitive market each firm faces a free-riding incentive: it can benefit from the pooled global model without contributing its own data [s:001][s:003]. If every firm reasons this way, the pooled information shrinks or FL collapses entirely, defeating the purpose of collaboration [s:005]. The core complication is that FL simultaneously improves both firms' product quality, so contributing data helps a rival gain competitive advantage in the product market [s:003][s:005]. Prior work studied free-riding in FL but largely ignored the competitive-market context where firms are profit-maximizing and consumers self-select products based on quality and price [s:011][s:009]. This paper asks: does free-riding actually deter full data contribution? Under what market conditions does FL form at all? And can subsidizing the free-rider rescue FL? [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing FL free-riding studies focused on non-competitive settings—repeated-game punishment mechanisms, fairness metrics, or contractual penalties—but did not internalize how free-riding interacts with product-market competition [s:010][s:011]. Without a competitive pricing layer, the benefit of free-riding (helping a rival improve product quality, expand its market share, and raise profits) remains invisible, so those models cannot predict when FL formation actually collapses [s:011]. The bottleneck was the missing link between data contribution and downstream product-market outcomes: pooled information changes product quality, which shifts demand and prices, which in turn changes each firm's profit and its willingness to participate [s:009][s:004]. No prior framework connected the FL contribution decision to a differentiated-duopoly demand system where quality improvements feed back into strategic pricing.

## 3. What Solution Worked
The paper builds a three-stage game: (1) firms decide whether to form FL and how much data to contribute, (2) firms simultaneously set prices, (3) demands are realized [s:021]. Product quality under ML is vᵢ + f(Dᵢ); under FL it is vᵢ + f(D₁ + D₂), where f is concave increasing [s:015][s:016]. Inverse demands follow the classical differentiated-duopoly structure with substitution degree γ ∈ [0,1] [s:013]. Backward induction yields two key lemmas: under ML, each firm uses all its data (Lemma 1); under FL, each firm also contributes all its data (Lemma 2)—free-riding does not reduce contribution [s:028][s:032]. The dominant firm 1's willingness to form FL depends on a ratio condition involving the marginal quality gains and γ (Theorem 1) [s:039]. FL forms if and only if competition is sufficiently low (γ < γ*) or the weaker firm's data is sufficiently small (D₂ < D₂*) [s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up inverse demands.** Under ML, pᵢ = vᵢ + f(Dᵢ) − qᵢ − γq₋ᵢ; under FL, pᵢ = vᵢ + f(D₁+D₂) − qᵢ − γq₋ᵢ [s:018][s:019][s:020]. The only difference is whether quality improvement uses own data alone or pooled data.
2. **Solve the pricing sub-game.** Given qualities, each firm maximizes pᵢqᵢ. The Nash-equilibrium price is pᵢ = [(2−γ²)vᵢ − γv₋ᵢ] / (4−γ²), and profit is Πᵢ = [(2−γ²)vᵢ − γv₋ᵢ]² / [(1−γ²)(4−γ²)²] [s:028][s:032].
3. **Show full contribution under ML.** Since f is concave increasing, more data always raises quality, pricing power, and demand—so each firm uses all its data Dᵢ under ML (Lemma 1) [s:028].
4. **Show full contribution under FL.** Under FL, contributing more data raises pooled quality for both firms. The positive effect (higher own quality → higher price and demand) dominates the negative effect (helping the rival), so each firm still contributes all its data (Lemma 2) [s:032].
5. **Compare profits to determine FL formation.** The weaker firm 2 always prefers FL because it free-rides on firm 1's larger data pool (Π₂ᶠˡ > Π₂ᵐˡ always holds) [s:038]. The dominant firm 1 prefers FL only when the quality-gain ratio condition (Theorem 1) is satisfied: 1 < [f(D₁+D₂)−f(D₂)] / [f(D₁+D₂)−f(D₁)] < (2−γ²)/γ [s:039].
6. **Derive comparative statics.** A lower γ (less product substitutability) weakens the free-riding damage, making FL more likely; a smaller D₂ (less data from the weaker firm) reduces the rival's quality boost, also favoring FL (Theorem 2) [s:041][s:042].

## 5. Concrete Walkthrough / Core Equation
We instantiate a toy example with concrete numbers to verify the core profit comparison and the Theorem 1 condition [d:toy_check]. Let γ = 0.5, v₁ = 10, v₂ = 8, D₁ = 6, D₂ = 2, and f(R) = √R (concave increasing). Under ML, firm 1's quality is 10 + √6 ≈ 12.4499 and firm 2's is 8 + √2 ≈ 9.4142. Under FL, both firms' quality improvement is √8 ≈ 2.8284, so firm 1's quality is 12.8284 and firm 2's is 10.8284 [d:toy_check]. We compute equilibrium profits under both strategies and verify that firm 2 always prefers FL while firm 1's preference depends on the Theorem 1 ratio condition [d:toy_check].

```python
# [d:toy_check]
import numpy as np

gamma = 0.5
v1, v2 = 10.0, 8.0
D1, D2 = 6.0, 2.0
f = lambda R: np.sqrt(R)

# Qualities under ML
v1_ml = v1 + f(D1)
v2_ml = v2 + f(D2)

# Qualities under FL
v1_fl = v1 + f(D1 + D2)
v2_fl = v2 + f(D1 + D2)

# Equilibrium profit formula: Pi_i = [(2-g^2)*v_i - gamma*v_j]^2 / [(1-g^2)*(4-g^2)^2]
denom = (1 - gamma**2) * (4 - gamma**2)**2

Pi1_ml = ((2 - gamma**2)*v1_ml - gamma*v2_ml)**2 / denom
Pi2_ml = ((2 - gamma**2)*v2_ml - gamma*v1_ml)**2 / denom

Pi1_fl = ((2 - gamma**2)*v1_fl - gamma*v2_fl)**2 / denom
Pi2_fl = ((2 - gamma**2)*v2_fl - gamma*v1_fl)**2 / denom

# Lemma 3: firm 2 (weaker) always prefers FL
assert Pi2_fl > Pi2_ml, "Firm 2 should always prefer FL"

# Theorem 1 ratio condition
numerator = f(D1 + D2) - f(D2)   # firm 2's net quality gain from FL
denominator = f(D1 + D2) - f(D1)  # firm 1's net quality gain from FL
ratio = numerator / denominator
upper_bound = (2 - gamma**2) / gamma

assert ratio > 1, "Ratio must exceed 1"

# Verify firm 1's profit comparison is consistent with Theorem 1
if ratio < upper_bound:
    assert Pi1_fl > Pi1_ml, "Firm 1 should prefer FL when Theorem 1 holds"
else:
    assert Pi1_fl < Pi1_ml, "Firm 1 should prefer ML when Theorem 1 fails"

print(f"Pi1_ml={Pi1_ml:.4f}, Pi1_fl={Pi1_fl:.4f}")
print(f"Pi2_ml={Pi2_ml:.4f}, Pi2_fl={Pi2_fl:.4f}")
print(f"Ratio={ratio:.4f}, Upper bound={upper_bound:.4f}")
print("All assertions passed.")
```

## 6. Verification & Where It Breaks
The model's central prediction—that firms fully contribute data under FL despite free-riding incentives—relies on the assumption that the positive quality/pricing effect dominates the competitive damage from helping a rival [s:032]. This breaks down when γ is high (products are near-perfect substitutes) or when the weaker firm holds disproportionately more data, because then the rival's quality boost from free-riding overwhelms firm 1's own gain, and FL collapses [s:041][s:042]. The concavity of f(·) is essential: it ensures diminishing returns to data, which bounds the free-rider's quality advantage and keeps the Theorem 1 ratio condition satisfiable for moderate γ [s:015]. The model assumes no information overlap between firms' datasets and symmetric training effectiveness under FL [s:016]; if data overlaps or FL training is asymmetric, the pooled quality formula changes and the clean profit comparison may no longer hold. The model also ignores production costs and assumes zero marginal cost [s:013], so introducing cost heterogeneity could shift the FL formation threshold. Finally, the two-firm duopoly structure limits generalization to multi-firm markets where free-riding incentives would be further diluted across more participants [s:009].
