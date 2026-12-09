---
schema_version: '2.1'
id: W2887416572
kind: solved_problem
title: Anticompetitive Effects of Common Ownership
year: 2018
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: ea27dde7412a0e0720527e406d3ebf5208983b0431fe46127c60b73eab259857
one_sentence_insight: When large institutional investors hold significant stakes in
  competing firms, those firms compete less aggressively, raising prices for consumers.
the_trick: The authors construct a Modified Herfindahl-Hirschman Index (MHHI) that
  decomposes total market concentration into standard industry concentration (HHI)
  and a common-ownership component (MHHI delta), isolating the pricing effect of shared
  shareholders. They then exploit BlackRock's 2009 acquisition of Barclays Global
  Investors as a quasi-exogenous shock to common ownership, breaking the reverse-causality
  loop that plagues simple cross-industry regressions.
counterfactual: Without the MHHI decomposition, antitrust authorities would measure
  market concentration that is roughly ten times smaller than the true economic concentration
  implied by shared investor portfolios. Without the quasi-exogenous merger shock,
  any observed correlation between common ownership and prices remains ambiguous because
  higher prices could themselves drive ownership changes.
enabling_conditions:
- High-quality route-level price and quantity data publicly available in the US domestic
  airline industry
- A plausibly exogenous portfolio-merger event (BlackRock-BGI 2009) whose variation
  in common ownership is unrelated to expected airline pricing
- Institutional investors holding 70-80% of US publicly traded firms, creating measurable
  common-ownership overlap
- Proportional-control assumption linking shareholder incentives to firm behavior,
  with robustness checks for alternative governance frictions
problem_structure:
  objects: Market shares per firm, ownership matrices mapping each investor to fractional
    stakes in each firm, route-level prices and quantities, and concentration indices
    (HHI, MHHI, MHHI delta).
  unknown: The causal effect of common ownership concentration (MHHI delta) on product
    prices, net of traditional industry concentration and controls.
  constraints: Reverse causality between prices and ownership changes must be ruled
    out; omitted-variable bias from unobserved route or firm characteristics; identification
    requires exogenous variation in common ownership independent of pricing expectations.
  objective: Identify and quantify the causal price premium attributable to common
    ownership, decomposed from standard concentration effects.
  regime: Cross-sectional and within-route variation in US airline markets with high
    institutional ownership density; quasi-experimental event-study regime around
    a single large portfolio merger.
  invariants: Market shares sum to one within each route; MHHI decomposes additively
    into HHI plus MHHI delta; ownership weights are non-negative and sum to one per
    firm across investors.
failed_attempts:
- approach: Simple cross-industry or cross-firm regressions of common ownership on
    profit margins or price-cost margins
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Correlations of common ownership and price-cost margins across firms
    or industries lack causal interpretation because higher prices might cause ownership
    changes rather than the reverse, and omitted controls confound the relationship.
  span: s:005
- approach: Prior empirical literature assuming common ownership by financial institutions
    does not matter for firms' objectives or product market outcomes
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous studies failed to examine effects of common ownership on
    product prices, focusing instead on profit margins or market share growth, leaving
    the consumer-price channel entirely unmeasured.
  span: s:009
- approach: Traditional antitrust concentration measurement ignoring beneficial ownership
    by financial investors
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Regulators traditionally ignore beneficial ownership by financial
    investors when calculating market concentration, focusing only on direct competitors,
    which means the hidden social cost of reduced competition from shared shareholders
    goes completely unmeasured.
  span: s:011
operator_interface:
  requires:
  - A set of agents with measurable market shares or influence weights
  - A bipartite ownership/participation matrix mapping agents to external stakeholders
  - A quasi-exogenous shock or instrument that varies stakeholder overlap independently
    of agent behavior
  - Route-level or granular outcome data enabling within-unit (not just cross-sectional)
    variation
  produces:
  - A decomposed concentration metric separating baseline concentration from stakeholder-overlap
    concentration
  - A causal estimate of the effect of stakeholder overlap on agent behavior, purged
    of reverse causality
  - A robustness-verified magnitude bound on the behavioral distortion attributable
    to shared ownership
  conflicts_with:
  - Markets where governance or informational frictions fully prevent stakeholders
    from influencing agent decisions
  - Settings where the quasi-exogenous shock is correlated with anticipated outcome
    changes (violating exclusion restriction)
  - Markets dominated by state control or bankruptcy where private ownership incentives
    are inoperative
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Decompose a composite concentration measure into a baseline component
    and an

    overlap-attributable component, then use a quasi-exogenous portfolio-merger shock

    as an instrumental variable to identify the causal effect of stakeholder overlap

    on agent behavior, ruling out reverse causality via distributed-lag tests.

    '
  before_state: 'A market with N agents whose pairwise competitive intensity is unobserved;

    a set of K external stakeholders each holding partial ownership across multiple

    agents, creating hidden incentive alignment invisible to standard concentration

    metrics that only count direct market shares.

    '
  obstacle: 'Cross-sectional correlation between stakeholder overlap and agent outcomes
    is

    confounded by reverse causality (outcomes may drive ownership changes) and by

    omitted variables; standard concentration measures are blind to the ownership

    network, underestimating effective concentration by an order of magnitude.

    '
  transformation: '(1) Construct a modified concentration index MHHI = sum_k (sum_j
    alpha_kj * s_j)^2

    over all stakeholders k, where alpha_kj is stakeholder k''s share in agent j and

    s_j is agent j''s market share; (2) decompose MHHI into standard HHI (sum_j s_j^2)

    and MHHI_delta = MHHI - HHI, isolating the overlap-attributable component;

    (3) instrument MHHI_delta with a quasi-exogenous merger of two large stakeholders,

    computing the hypothetical post-merger portfolio overlap as of the pre-announcement

    quarter; (4) validate directionality via distributed-lag regressions showing current

    outcomes do not predict future MHHI_delta changes.

    '
  invariant_exploited: 'Algebraic additivity of the Herfindahl decomposition: MHHI
    = HHI + MHHI_delta,

    which cleanly separates baseline market concentration from the incremental

    concentration induced by shared ownership, enabling the overlap term to serve

    as a standalone treatment variable in the IV regression.

    '
  cost_paid: 'Reliance on a single quasi-exogenous event (the stakeholder merger)
    limits

    external validity; the proportional-control assumption may not hold when

    stakeholders have heterogeneous governance influence; the IV excludes

    direct channels from the merger to agent outcomes, which may be violated

    if the merger signals broader industry consolidation.

    '
  preconditions:
  - Granular agent-level outcome data (not just aggregate industry averages)
  - A measurable bipartite ownership/participation matrix with sufficient variation
  - At least one quasi-exogenous shock that changes stakeholder overlap without being
    anticipated by agents
  - Stakeholders have at least some governance or informational channel to influence
    agent decisions
  failure_modes:
  - If governance frictions fully insulate agents from stakeholder influence, MHHI_delta
    has no causal effect and the IV estimate is zero by construction
  - If the quasi-exogenous shock is correlated with anticipated outcome changes, the
    exclusion restriction fails and the IV is biased
  - In markets with extreme concentration or state ownership, the proportional-control
    assumption breaks down and MHHI_delta loses interpretability
  - When stakeholder portfolios are too diversified (near-equal weights across all
    agents), MHHI_delta can be negative or near-zero, masking incentive alignment
sources:
- id: W2887416572
  title: Anticompetitive Effects of Common Ownership
  url: https://doi.org/10.1111/jofi.12698
solves:
- P-anticompetitive-effects-of-common-ownership
uses:
- modified-concentration-index-decomposition
- quasi-exogenous-merger-shock-identification
- distributed-lag-reverse-causality-test
breaks_obstacle:
- endogeneity-of-common-ownership-and-outcome-correlation
- regulatory-blind-spot-to-hidden-ownership-network
depends_on: []
combines_with:
- ARXIV-2510.20606
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.82
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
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
- **One-Sentence Insight:** Partial common ownership of natural competitors by the same investors reduces firms' incentives to compete aggressively, pushing product markets toward monopolistic outcomes and creating a deadweight loss for the economy [s:004].
- **The Trick:** The authors decompose total market concentration (MHHI) into industry concentration (HHI) and common ownership concentration (MHHI delta), then use route-level airline data and a quasi-exogenous shock — BlackRock's 2009 acquisition of Barclays Global Investors — to causally identify the effect on ticket prices [s:011][s:007].
- **Counterfactual:** Without accounting for common ownership, antitrust authorities would measure market concentration that is ten times smaller than what is "presumed likely to enhance market power" by the FTC/DOJ 2010 horizontal merger guidelines [s:003][s:006].

## 1. What Was the Problem?
A long theoretical literature in industrial organization predicts that partial common ownership of natural competitors by the same investors can reduce firms' incentives to compete, because the benefits of competing aggressively for one firm come at the expense of firms in the same investor's portfolio [s:004]. Institutional investors now hold a high (70%-80%) and increasing share of US publicly traded firms, and several asset management companies are so large that the same fund family is often the single largest shareholder of several firms in the same industry [s:005]. Theory thus predicts reduced competition, monopolistic outcomes, and adverse consequences for consumers, yet the empirical literature had largely assumed that common ownership interests by financial institutions do not matter for firms' objectives and product market outcomes [s:004]. The question of whether this assumption is warranted has first-order implications for finance, industrial organization, macroeconomics, and antitrust policy [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core identification challenge is that correlations of common ownership and price-cost margins across firms or industries do not necessarily have a causal interpretation, due to potentially omitted controls and reverse causality concerns [s:005]. No study prior to the present one had examined effects of common ownership on product prices; the closest prior work, Azar (2012), found a positive effect on profit margins in cross-industry panel regressions, and He and Huang (2014) correlated a binary common ownership measure with firm-level outcomes such as profitability and market share growth [s:009]. Regulators worldwide use the MHHI to assess competitive risks from holdings by direct competitors but usually ignore beneficial ownership by financial investors [s:011]. This meant the hidden social cost — reduced product market competition accompanying the private benefits of diversification and good governance — remained unmeasured and unaddressed by antitrust policy [s:003].

## 3. What Solution Worked
The authors calculate the MHHI taking into account all beneficial owners of shares, including industry outsiders, and decompose total market concentration into industry concentration (HHI) and common ownership concentration (MHHI delta) [s:011]. They focus on the US domestic airline industry as a laboratory because high-quality route-level price and quantity data is publicly available and each route can be considered a separate market [s:005]. For identification, they exploit BlackRock's acquisition of Barclays Global Investors (BGI) in 2009, using only variation in common ownership across routes implied by the hypothetical combination of the two parties' portfolios as of the quarter before the announcement [s:007]. Since airline stocks constituted only a small fraction of the merging parties' portfolios, this variation is unlikely to be driven by expected changes in US airline ticket prices [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Compute MHHI delta per route per quarter:** Calculate MHHI for each route for each quarter between 2001Q1 and 2014Q4, then subtract HHI to isolate MHHI delta, the part of market concentration generated by common ownership [s:015].
2. **Run panel regressions:** Regress the logarithm of average price for carrier j in route r at time t on MHHI delta, HHI, controls, time fixed effects, and market-carrier fixed effects, weighting by average passengers and clustering standard errors two-ways [s:017].
3. **Rule out reverse causality with leads and lags:** Use distributed-lag regressions to show that current prices do not predict future changes in MHHI delta, rejecting the hypothesis that pricing causes ownership changes [s:021].
4. **Apply the BlackRock-BGI quasi-exogenous shock:** Use the 2009 acquisition event to isolate variation in common ownership unrelated to expected airline pricing, finding that product prices may be 10-12% higher due to common ownership [s:007].
5. **Quantify the acquisition's price effect:** Multiplying the estimates with the average route-level increase in common ownership due to the consolidation event indicates the acquisition itself increased average ticket prices by about half a percent [s:007].
6. **Run placebo tests:** Show that variation in MHHI delta driven by changes in ownership by shareholders with little effective control does not correlate with price changes, consistent with the hypothesis that endogeneity of market shares does not drive the results [s:018].

## 5. Concrete Walkthrough / Core Equation
Consider a toy market with two firms, A and B, with market shares $s_A = 0.6$ and $s_B = 0.4$ [d:toy_check]. Two investors each hold 50% of both firms, so the ownership matrix is $\alpha = [[0.5, 0.5], [0.5, 0.5]]$ [d:toy_check]. The standard HHI equals $\sum_j s_j^2 = 0.6^2 + 0.4^2 = 0.52$ [d:toy_check]. The MHHI equals $\sum_k (\sum_j \alpha_{kj} s_j)^2 = (0.5)^2 + (0.5)^2 = 0.50$ [d:toy_check]. The MHHI delta equals $MHHI - HHI = 0.50 - 0.52 = -0.02$, showing that perfectly diversified ownership (equal weights across firms) can produce a negative delta, while skewed ownership would produce a positive delta [d:toy_check]. The identity $MHHI = HHI + MHHI\_delta$ holds by construction [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Market shares for Firm A and Firm B
s = np.array([0.6, 0.4])

# Ownership matrix: Rows = Investors, Columns = Firms
alpha = np.array([
    [0.5, 0.5],  # Investor 1: 50% of A, 50% of B
    [0.5, 0.5]   # Investor 2: 50% of A, 50% of B
])

# HHI = sum(s_j^2)
hhi = np.sum(s**2)

# MHHI = sum_k (sum_j alpha_kj * s_j)^2
weighted_shares = alpha.dot(s)
mhhi = np.sum(weighted_shares**2)

# MHHI delta = MHHI - HHI
mhhi_delta = mhhi - hhi

# Verify the identity: MHHI = HHI + MHHI_delta
assert np.isclose(hhi, 0.52), f"Expected HHI 0.52, got {hhi}"
assert np.isclose(mhhi, 0.50), f"Expected MHHI 0.50, got {mhhi}"
assert np.isclose(mhhi_delta, -0.02), f"Expected Delta -0.02, got {mhhi_delta}"
assert np.isclose(mhhi, hhi + mhhi_delta), "Identity MHHI = HHI + Delta failed"
```

## 6. Verification & Where It Breaks
The baseline results are robust to alternative sub-periods and are not driven by bankruptcies in particular; the effect is generally weaker in markets affected by bankruptcies, consistent with shareholders not being in control during such times [s:020]. Robustness checks include adding institutional ownership and institutional ownership concentration controls, using city pairs as an alternative market definition, and testing alternative specifications interpretable in the context of a Bertrand model of competition [s:020][s:021]. The placebo tests confirm that variation in MHHI delta driven by shareholders with little effective control does not correlate with price changes [s:018]. The paper acknowledges that endogeneity of market shares could bias the MHHI delta coefficient in either direction, and that instrumented versions produce higher estimates of the coefficient, suggesting the baseline may understate the true effect [s:018]. The measure relies on the "proportional control" assumption, though alternative measures relaxing this assumption are also tested [s:012].
