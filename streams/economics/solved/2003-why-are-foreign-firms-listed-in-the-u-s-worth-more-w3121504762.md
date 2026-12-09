---
schema_version: '2.1'
id: W3121504762
kind: solved_problem
title: Why are foreign firms listed in the U.S. worth more?
year: 2003
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 57c2cc0b9e0fa40c25315b1ae8b9ee2dc2f0c33104b44211bf729da8504ec3a0
one_sentence_insight: Foreign firms listed in the U.S. are worth 16.5% more than domestic
  peers because cross-listing signals that controlling shareholders cannot extract
  excessive private benefits.
the_trick: 'The premium is not a risk-pricing artifact but a governance signal: firms
  that voluntarily accept the disciplinary constraints of a U.S. listing are precisely
  those where the controlling shareholder''s interests are already aligned with minority
  shareholders. Controlling shareholders with large growth opportunities rationally
  accept reduced private benefits because the share-value gain from accessing public
  capital markets far exceeds the lost extraction.'
counterfactual: If the premium were driven purely by reduced cost of capital from
  expanding the shareholder pool, listings should have declined as international investment
  barriers fell in the 1990s; instead, U.S. listings surged, contradicting the risk-pricing
  explanation.
enabling_conditions:
- Worldscope data covering 955 cross-listed and 7,725 non-cross-listed firms enabling
  within-country Tobin's q comparisons
- Ability to disaggregate listing types (exchange-listed, 144a private placement,
  OTC) to test governance-strength gradient
- Controls for legal origin, accounting standards, judicial efficiency, and capital
  access to rule out country-level confounds
- Endogeneity controls for the listing decision with respect to country characteristics
problem_structure:
  objects: Pairs of firms from the same home country—one set cross-listed in the U.S.,
    one set not—characterized by Tobin's q, ownership concentration, legal origin,
    and governance proxies.
  unknown: The causal magnitude and source of the cross-listing valuation premium
    (Tobin's q differential) net of country and firm-level confounds.
  constraints: Firms self-select into listing; controlling shareholders face a trade-off
    between private benefits of control and access to growth-opportunity capital;
    premium must survive controls for legal origin, accounting standards, judicial
    efficiency, and endogeneity of the listing decision.
  objective: Identify and quantify the cross-listing premium, then attribute it to
    the governance-alignment mechanism rather than to risk-pricing or cost-of-capital
    channels.
  regime: Cross-sectional firm-level data from 1997 covering 955 cross-listed and
    7,725 non-cross-listed firms across multiple countries, with time-series variation
    in listing volumes over the 1990s.
  invariants: Within-country comparison holds home-country institutional factors fixed;
    the premium ordering by listing type (exchange > 144a > OTC) is invariant across
    specifications; the premium persists after controlling for growth opportunities
    and shareholder-protection proxies.
failed_attempts:
- approach: International asset pricing models with barriers to international investment
    (risk-premium explanation)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Event-study abnormal returns around listing announcements are only
    1.15%–2.63%, far too small to account for the 16.5% premium; moreover, the premium
    varies wildly across countries (negative for Indian and Turkish firms), grows
    over time despite falling investment barriers, and is largest for exchange listings
    where the risk-pricing channel predicts no difference from private placements.
  span: s:008
- approach: Cost-of-capital reduction from expanding the shareholder pool
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: As international investment barriers fell throughout the 1990s, the
    marginal benefit of expanding the shareholder pool should have diminished, yet
    U.S. listings increased sharply—the opposite of what a cost-of-capital mechanism
    predicts.
  span: s:009
- approach: Uniform risk-premium explanation across all listing types
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Standard asset-pricing models cannot explain why the cross-listing
    premium is largest for exchange-listed firms (0.516, t-stat 4.52) versus 144a
    private placements (0.149), since both mechanisms should deliver similar shareholder-pool
    expansion.
  span: s:009
operator_interface:
  requires:
  - A population partitioned into voluntary adopters vs non-adopters of a costly commitment
  - A measurable valuation or performance metric computable for both groups
  - A mechanism by which the commitment credibly constrains a dominant agent's ability
    to extract private benefits
  - Observable heterogeneity in the dominant agent's incentive alignment across adopters
    and non-adopters
  produces:
  - A persistent valuation premium for adopters attributable to governance alignment
    rather than risk-pricing
  - A ranking of commitment intensity (strong vs weak) that orders the premium monotonically
  - A falsifiable prediction that the premium should shrink as institutional alignment
    improves endogenously
  conflicts_with:
  - When the dominant agent's private benefits are negligible relative to growth opportunity
    value, the bonding signal carries no information and the premium vanishes
  - When institutional context prevents the commitment from credibly constraining
    expropriation, the signal is non-credible and the premium inverts
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A costly, partially irreversible commitment device is voluntarily
    adopted by a subset of agents whose dominant stakeholder''s incentive alignment
    with minority stakeholders makes the bonding cost low relative to the gain from
    unlocking a previously inaccessible value-creating action, producing a self-selecting
    equilibrium where the commitment serves as a credible governance signal rather
    than a direct value-creation mechanism.

    '
  before_state: 'A population of agents each controlled by a dominant stakeholder
    who can extract private benefits at some rate; a value-creating action exists
    but is accessible only through a public commitment whose bonding cost (reduced
    private benefit extraction) scales with the dominant stakeholder''s current alignment
    level.

    '
  obstacle: 'The dominant stakeholder''s ability to extract private benefits creates
    a commitment problem: capital providers discount firm value by expected future
    expropriation, making the value-creating action inaccessible to poorly aligned
    agents, while well-aligned agents face no such discount and have no reason to
    bear the bonding cost unless the signal itself is valued.

    '
  transformation: 'The dominant stakeholder of a well-aligned agent voluntarily adopts
    a costly external commitment that credibly constrains private benefit extraction;
    this signals alignment to external capital providers, unlocking the previously
    inaccessible value-creating action and producing a valuation premium proportional
    to the gap between constrained and unconstrained extraction rates.

    '
  invariant_exploited: 'Self-selection equilibrium: the bonding cost is monotonically
    decreasing in the dominant stakeholder''s pre-existing alignment with minority
    stakeholders, so only agents whose alignment is already high enough find the net
    gain from bonding positive, creating a separating equilibrium where the commitment
    is a credible signal of alignment rather than a direct causal intervention.

    '
  cost_paid: 'The dominant stakeholder loses the present value of extracted private
    benefits; the firm incurs compliance, reporting, and regulatory costs of the commitment;
    the signal is only credible if the commitment is at least partially irreversible,
    foreclosing the option to exit without reputational or legal penalty.

    '
  preconditions:
  - A dominant stakeholder exists whose private benefit extraction rate is heterogeneous
    across agents
  - A value-creating action is gated behind access to external capital that is contingent
    on credible governance commitments
  - The commitment is costly and at least partially irreversible, making it a credible
    signal
  - The net gain from bonding (share of unlocked value minus lost private benefits)
    is positive for at least some agents
  failure_modes:
  - When private benefit extraction is negligible relative to growth opportunity value
    for all agents, the bonding signal carries no information and no separating equilibrium
    exists
  - When the institutional environment prevents the commitment from credibly constraining
    expropriation (e.g., weak enforcement), the signal is non-credible and the premium
    inverts or vanishes
  - When the dominant stakeholder's alignment is already near-perfect, the marginal
    information value of the signal is zero and the agent does not adopt
  - When external capital providers cannot distinguish commitment intensity (strong
    vs weak), the premium collapses to a single undifferentiated value
sources:
- id: W3121504762
  title: Why are foreign firms listed in the U.S. worth more?
  url: https://doi.org/10.1016/s0304-405x(03)00183-1
solves:
- P-why-are-foreign-firms-listed-in-the-u-s-worth-more
uses:
- voluntary-costly-signal-revelation
- controlling-shareholder-alignment-screening
breaks_obstacle:
- risk-premium-explanation-too-small-for-observed-valuation-gap
- time-series-reversal-under-integration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f787da19e36b
  domain_engineer:
    role: eng-03
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 65.91
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-09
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

- **One-Sentence Insight:** Foreign firms listed in the U.S. have a Tobin's q ratio that exceeds by 16.5% the q ratio of firms from the same country not listed in the U.S., and this premium is largest for exchange-listed firms where it reaches 37% [s:004].
- **The Trick:** The premium is not a risk-pricing artifact but a governance signal: controlling shareholders of cross-listed firms cannot extract as many private benefits from control, yet their firms are better able to take advantage of growth opportunities, so cross-listed firms are those where the controlling shareholder's interests are better aligned with minority shareholders [s:004].
- **Counterfactual:** If the premium were driven purely by reduced cost of capital from expanding the shareholder pool, listings should have declined in the 1990s as international investment barriers fell; instead, the 1990s saw a sharp increase in U.S. listings [s:006].

## 1. What Was the Problem?

Less than one in ten large companies from outside the U.S. choose to list their shares on U.S. markets, yet surveys of managers find many perceived benefits including lower cost of capital, access to foreign capital markets, increased ability to raise equity, a larger shareholder base, more liquidity, and added visibility and prestige [s:005]. The costs—SEC reporting, compliance, legal fees, and investment-banking fees—seem small in comparison, and in some cases direct initial costs were even picked up by depository banks [s:005]. The central puzzle is whether firms that list in the U.S. are actually worth more than firms that do not, and if so, why the premium exists and why not all firms choose to capture it [s:005]. At the end of 1997, the foreign companies listed in the U.S. have a Tobin's q ratio that exceeds by 16.5% the q ratio of firms from the same country that are not listed in the U.S. [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant explanation rested on international asset pricing models with barriers to international investment, which predict that a firm in a country not fully integrated into world capital markets faces a higher cost of capital that drops when it cross-lists [s:007]. This risk-premium explanation faces five critical difficulties. First, event-study abnormal returns are extremely small compared to the premium: Miller (1999) finds an abnormal return of 1.15% for a U.S. listing announcement, rising to 1.54% for emerging-market firms and 2.63% for exchange listings—far too small to account for the observed premium [s:008]. Second, there is a stock price run-up prior to listing but common stock underperforms after listing, with Foerster and Karolyi (1999) documenting excess returns of 0.15% per week during the year preceding the listing and −0.14% per week during the year following [s:008]. Third, the premium varies wildly across countries—some have the highest premiums while Indian and Turkish firms have a negative cross-listing premium [s:009]. Fourth, the risk-premium argument cannot explain the time-series pattern: listings grew sharply over the last ten years, and as markets become more integrated, a listing should become less valuable, yet the opposite occurred [s:009]. Fifth, standard asset-pricing models cannot explain why the cross-listing premium is largest for firms that choose to list on an exchange versus those that use a private placement [s:009].

## 3. What Solution Worked

The authors propose a theory grounded in controlling-shareholder agency costs. Large foreign firms are typically controlled by large shareholders, mostly families, and cross-listed firms are those with low controlling shareholder agency costs [s:006]. Firms where controlling shareholder agency costs are high do not list in the U.S. because of the threat a U.S. listing poses to the private benefits from control of large shareholders [s:006]. When a firm has high agency costs of controlling shareholders, accessing public capital markets becomes very expensive because capital providers expect that a significant share of firm cash flows will be expropriated, and therefore will only pay a price reflecting their expectations about future expropriation [s:011]. Controlling shareholders of firms with growth opportunities that can only be taken advantage of through public market issuance must find ways to align their incentives with those of minority shareholders [s:011]. A U.S. listing decreases the controlling shareholder's ability to extract private benefits, but this is not a cost for shareholders whose interests are already sufficiently aligned with minority shareholders [s:013]. The theory predicts that U.S.-listed firms should have a higher q ratio than those that do not list, and that the growth opportunities of cross-listed firms will be valued more highly [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Measure the premium.** Compute Tobin's q as (total assets − book value of equity + market value of equity) / total assets for 955 cross-listed firms and 7,725 non-cross-listed firms from Worldscope data [s:015]. The average across countries of individual cross-listing premiums is 0.221 with a t-statistic of 3.26, and the average of median cross-listing premiums is 0.201 with a t-statistic of 3.68 [s:019].
2. **Disaggregate by listing type.** Exchange-listed firms show the largest premium at 0.516 (t-statistic across countries of 4.52), amounting to a median premium of 45.6%, while 144a private placements show a lower average premium of 0.149 [s:020][s:021].
3. **Control for firm and country characteristics.** Regressions control for growth opportunities, legal origin (French civil law, Germanic civil law, Scandinavian law), accounting standards, judicial efficiency, stock market liquidity, and capital access index; the premium remains significant in every regression [s:022].
4. **Address endogeneity.** The authors control for the endogeneity of the listing decision with respect to country characteristics to ensure the premium is not merely an artifact of cross-listed firms being disproportionately drawn from high-q countries [s:023].
5. **Validate the governance mechanism.** The theory predicts cross-listed firms are those where controlling shareholder interests are better aligned with minority shareholders, and the data confirm that the premium persists after controlling for shareholder protection proxies, capital market development, and other country factors [s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example where a controlling shareholder owns 50% of a firm with $2 billion in growth opportunities available only through public equity issuance, and currently consumes $50 million per year in private benefits at a 10% discount rate [s:012]. The present value of private benefits consumed is $50M / 0.10 = $500M. By bonding to limit private benefit consumption via a U.S. listing, the firm gains $2 billion in growth opportunity value. The controlling shareholder loses $500M in private benefits but gains 50% × ($2B + $500M) = $1.25B in share value increase, making the bonding decision rational [s:012].

```python
# [d:toy_check]
# Verifying the controlling shareholder's net gain from bonding via U.S. listing
growth_opportunities = 2_000_000_000  # $2B in PV growth opportunities
private_benefits_annual = 50_000_000  # $50M/year consumed
discount_rate = 0.10                  # 10% discount rate
ownership = 0.50                      # controlling shareholder owns 50%

pv_private_benefits = private_benefits_annual / discount_rate  # $500M
# Shareholder loses PV of private benefits but gains share of total firm value increase
shareholder_loss = pv_private_benefits  # $500M
shareholder_gain = ownership * (growth_opportunities + pv_private_benefits)  # 0.50 * $2.5B = $1.25B
net_gain = shareholder_gain - shareholder_loss  # $1.25B - $0.5B = $0.75B

assert abs(pv_private_benefits - 500_000_000) < 1, "PV of private benefits should be $500M"
assert abs(shareholder_gain - 1_250_000_000) < 1, "Shareholder gain should be $1.25B"
assert abs(net_gain - 750_000_000) < 1, "Net gain should be $750M"
```

## 6. Verification & Where It Breaks

The cross-listing premium is statistically significant and robust across multiple regression specifications controlling for growth opportunities, legal origin, accounting standards, judicial efficiency, stock market liquidity, and capital access [s:022]. Within-country regressions using heteroskedasticity-consistent t-statistics find eight countries with a significant positive coefficient on the U.S. listing dummy, though three countries show a significant negative coefficient [s:021]. The premium is largest for exchange-listed firms (0.516, t-statistic 4.52) and smallest for OTC listings, consistent with the theory that stronger governance commitments drive higher valuations [s:021][s:020]. However, the authors caution that the premium could be an artifact if firms in high-q countries are more likely to list in the U.S., which is why they control for endogeneity of the listing decision with respect to country characteristics [s:023]. The theory also predicts that cross-listed firms raise additional equity capital, which lowers their marginal q by enabling exploitation of more marginal growth opportunities—an effect that makes it harder to detect the premium empirically [s:014]. The premium does not hold uniformly: Indian and Turkish firms exhibit a negative cross-listing premium, suggesting the governance mechanism may not operate identically across all institutional contexts [s:009].
