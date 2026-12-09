---
schema_version: '2.1'
id: ARXIV-2410.17444
kind: solved_problem
title: Gains-from-Trade in Bilateral Trade with a Broker
year: 2024
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: b0a7145337ce6f7309559dd366f36d3731db5ec635f90e63d6ebeab3bbcb9be8
one_sentence_insight: A profit-maximizing broker can still preserve a constant fraction of first-best
  gains-from-trade under posted pricing with symmetric MHR distributions, but can destroy it entirely
  under arbitrary mechanisms with general distributions.
the_trick: Decompose total gains-from-trade into the broker's arbitrage profit plus a residual term involving
  the integral of G(x)(1-F(x)) over the price gap, then case-split on whether this residual integral is
  small or moderately large relative to first-best. In the large-residual regime, MHR properties guarantee
  the broker's profit is at least proportional to the price gap, which itself lower-bounds the residual,
  yielding a multiplicative constant-factor bound on total welfare.
counterfactual: Without the decomposition inequality, one cannot cleanly separate the broker's profit
  from the welfare loss, making it impossible to certify any multiplicative approximation factor for posted-pricing
  mechanisms. The endogenous coupling between the price gap, broker profit, and trade suppression resists
  direct bounding.
enabling_conditions:
- Symmetric agents with monotone hazard rate (MHR) distributions for posted-pricing results
- Posted-pricing mechanism structure (fixed prices p >= q rather than arbitrary mechanisms)
- Quantile-based pricing requires mu_G(beta) <= mu_F(alpha) so seller price is below buyer price
- Uniform distributions enable tight 1/2-approximation under arbitrary BNIC+IR mechanisms via linear virtual
  valuations
problem_structure:
  objects: Two agents (buyer with valuation v drawn from F, seller with valuation c drawn from G) interacting
    through a broker who posts prices (p, q). The broker's mechanism is characterized by posted prices
    or, more generally, by BNIC+IR payment rules. Key derived quantities include virtual valuations phi_F,
    phi_G, the price gap Delta = p - q, and the residual integral H(p,q).
  unknown: The multiplicative approximation factor between achievable gains-from-trade (GFT) under the
    broker's profit-maximizing mechanism and the first-best gains-from-trade (FB), as a function of distributional
    assumptions.
  constraints: The broker's mechanism must satisfy Bayesian-Nash incentive compatibility (BNIC) and individual
    rationality (IR). The broker maximizes her own profit Pi_ro, which need not align with social welfare.
    Distributions F and G are independent, publicly known, and may be asymmetric. MHR is assumed for positive
    results; general distributions are allowed for inapproximability.
  objective: Prove a lower bound on GFT/FB (the ratio of achieved gains-from-trade to first-best) under
    profit-maximizing broker behavior, or construct distributions where this ratio vanishes.
  regime: Single-period bilateral trade with continuous type distributions; results are distributional
    (no asymptotic regime), but the inapproximability construction exploits heavy-tailed behavior of F(x)
    = -a/x + 1 truncated to bounded support.
  invariants: First-best GFT = E[(v-c) * 1(v >= c)] is fixed by the distributions and serves as the normalization
    benchmark. The decomposition GFT >= Pi_ro + min(G(q), 1-F(p)) * (FB - H(p,q)) holds for all posted-price
    mechanisms. Under MHR, virtual valuations are monotone, preserving the ordering structure needed for
    case-split arguments.
failed_attempts:
- approach: Naive bounding of the residual integral H(p,q) = integral_q^p G(x)(1-F(x))dx by Delta * max(G(p),
    1-F(q))
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The bounding quantities Delta, G(p), and 1-F(q) are all endogenous to the broker's optimization
    problem, making them mutually coupled and impossible to control multiplicatively without additional
    structural assumptions like MHR.
  span: s:017
- approach: Extending McAfee's median-based posted pricing (p = q) to the broker setting
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Setting p = q eliminates broker profit entirely, recovering the no-broker 1/2-approximation,
    but the broker's profit-maximizing optimum always satisfies p* > q*, creating a gap that simultaneously
    generates profit and suppresses trade volume—so the p = q trick cannot capture the broker's actual
    behavior.
  span: s:016
- approach: Direct application of Myerson's optimal mechanism characterization without decomposition
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Myerson's characterization shows the broker trades only when phi_F(v) >= phi_G(c), which
    can strictly reduce trade volume compared to GFT-maximizing mechanisms, but without a decomposition
    inequality there is no way to cleanly separate the welfare loss from the broker's profit to certify
    a multiplicative bound.
  span: s:028
operator_interface:
  requires:
  - Two private-value agents with known or estimable distribution families F and G over valuations
  - A profit-maximizing intermediary whose mechanism satisfies BNIC and IR constraints
  - A decomposition of total welfare into intermediary profit plus a residual integral term
  produces:
  - A multiplicative lower bound on gains-from-trade as a fraction of first-best, parameterized by pricing
    quantiles or distributional regularity constants
  - A constructive pricing rule (quantile-based or MHR-optimal) achieving the certified approximation
    factor
  conflicts_with:
  - General (non-MHR, non-uniform) distributions where virtual valuations can be universally ordered to
    suppress all trade
  - Mechanisms that are profit-maximizing but not posted-pricing under non-uniform distributions
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'Decompose a two-agent strategic-intermediary system''s total welfare into the intermediary''s
    profit plus a residual integral, then case-split on the residual''s magnitude relative to first-best
    to certify a constant-factor approximation under structural regularity conditions on the agents''
    distributions.

    '
  before_state: 'Two agents with private valuations drawn from potentially asymmetric distributions interact
    through a strategic intermediary who sets prices to maximize her own arbitrage profit, creating an
    endogenous price spread that simultaneously generates profit and suppresses mutually beneficial exchanges.

    '
  obstacle: 'The intermediary''s profit-maximizing price spread is endogenous to her optimization and
    entangles with the welfare residual integral, making it impossible to directly bound the fraction
    of first-best welfare retained without separating the two competing objectives.

    '
  transformation: 'Prove a structural inequality decomposing total gains-from-trade into (i) the intermediary''s
    profit and (ii) a residual term involving the integral of the product of the two CDFs over the price-spread
    interval, then case-split on whether this residual integral is small or large relative to first-best,
    exploiting distributional regularity (monotone hazard rate) to bound each case multiplicatively.

    '
  invariant_exploited: 'The monotone hazard rate property ensures that quantile-based pricing yields constant
    lower bounds on the CDF products at the spread boundaries, converting the multiplicative structure
    of the decomposition into a tight approximation factor; for uniform distributions, the linear virtual
    valuation function yields an exact trade-threshold ratio.

    '
  cost_paid: 'The approximation factor degrades with distributional irregularity (bounded by 2/M² where
    M bounds hazard rates); for general distributions the factor collapses to zero, requiring strong structural
    assumptions (MHR, symmetry, or uniformity) to retain any guarantee.

    '
  preconditions:
  - Agent valuations drawn from distributions with known or estimable monotone hazard rate (or uniform)
    for positive results
  - Intermediary constrained to BNIC and IR mechanisms (or posted pricing for the strongest bounds)
  - Price spread interval [q, p] is non-degenerate (p > q) for the decomposition to be informative
  failure_modes:
  - General distributions with heavy-tailed or non-MHR structure allow virtual valuations to be universally
    ordered, suppressing all trade and driving welfare to zero
  - Asymmetric distributions without symmetry assumptions prevent the quantile-based construction from
    yielding constant lower bounds on CDF products
  - Non-posted-pricing mechanisms under general distributions can achieve zero trade even with symmetric
    MHR distributions
sources:
- id: ARXIV-2410.17444
  title: Gains-from-Trade in Bilateral Trade with a Broker
  url: https://arxiv.org/abs/2410.17444
solves:
- P-gains-from-trade-in-bilateral-trade-with-a-broker
uses:
- myerson_virtual_valuation_characterization
- posted_pricing_mechanism
- integral_decomposition_inequality
- case_split_on_residual_integral
breaks_obstacle:
- endogenous_spread_obscures_welfare_residual
- strategic_intermediary_suppresses_trade_volume
depends_on:
- id: ARXIV-2111.03611
  span: s:007
  reason: Paper explicitly builds on the prior constant-factor approximability result for bilateral trade
    without a broker, extending it to the broker-present setting.
combines_with:
- ARXIV-2605.31072
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 55.97
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A strategic broker who maximizes her own arbitrage profit can still leave society with a constant fraction of the first-best gains-from-trade under posted-pricing mechanisms with symmetric MHR distributions, but can drive GFT arbitrarily close to zero under arbitrary profit-maximizing mechanisms with general distributions [s:002][s:004].
- **The Trick:** Decompose GFT into the broker's profit plus a residual term involving the integral $\int_q^p G(x)(1-F(x))\,dx$, then case-split on whether this integral is small or moderately large relative to FB, exploiting MHR properties to bound the residual multiplicatively [s:015][s:018][s:019][s:020].
- **Counterfactual:** Without the decomposition inequality (Theorem 1), one cannot cleanly separate the broker's profit from the welfare loss, making it impossible to certify any multiplicative approximation factor for posted-pricing mechanisms [s:014][s:015].

## 1. What Was the Problem?
In bilateral trade, a buyer with private valuation $v$ and a seller with private valuation $c$ interact through a broker who sets prices to maximize her own profit via arbitrage [s:001][s:040]. The central question is whether the broker's presence interferes with achieving a constant-factor approximation to the first-best gains-from-trade (FB), defined as $\text{FB} = \mathbb{E}[(v-c)\cdot\mathbf{1}(v \ge c)]$ [s:038]. Prior to this work, constant-factor approximability of FB was established for bilateral trade *without* a broker [s:007]. The broker complicates matters because she strategically sets prices $(p, q)$ to maximize $\Pi_{\text{ro}} = \int\int (p_b - p_s)\,dF\,dG$, which need not align with social welfare maximization [s:041]. The problem asks: does the broker's profit-seeking inherently destroy GFT, or can society retain a guaranteed fraction? [s:010]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Myerson's seminal characterization shows that the broker's profit-maximizing mechanism trades only when $\phi_F(v) \ge \phi_G(c)$, which can strictly reduce trade volume compared to a GFT-maximizing mechanism [s:028][s:029]. Without a broker, posted-pricing mechanisms were known to achieve $1/2$-approximation via median-based pricing (McAfee), but this relied on setting $p = q$ so broker profit vanishes [s:016]. With a broker present, the optimal prices satisfy $p^* > q^*$, creating a gap $\Delta = p - q$ that simultaneously generates broker profit and suppresses trade [s:017]. The bottleneck is that naively bounding the residual integral $\int_q^p G(x)(1-F(x))\,dx$ by $\Delta \cdot \max(G(p), 1-F(q))$ involves quantities ($\Delta$, $G(p)$, $1-F(q)$) that are all endogenous to the broker's optimization and hard to control multiplicatively [s:017]. No prior work characterized which distributional regimes preserve constant-factor GFT under broker interference [s:009][s:010].

## 3. What Solution Worked
The authors prove a structural decomposition inequality (Theorem 1): $\text{GFT} \ge \Pi_{\text{ro}} + \min(G(q), 1-F(p)) \cdot (\text{FB} - \int_q^p G(x)(1-F(x))\,dx)$ [s:015]. This cleanly separates broker profit from the welfare residual. For symmetric MHR distributions under optimal posted pricing, they case-split: if the integral $H(p,q)$ is small, broker profit is also small; if $H(p,q)$ is moderately large ($\ge C \cdot \text{FB}$), then the broker's optimal profit is at least $\Delta/16$, which combined with $\Delta$ upper-bounding $H$ yields a constant lower bound on profit proportional to FB [s:018][s:019][s:020]. This gives a $1/36$-approximation for symmetric MHR distributions, improvable to $2/M^2$ when hazard rates are bounded by $M$ [s:002][s:022]. For quantile-based pricing $(\alpha, \beta)$, the approximation factor is exactly $\beta(1-\alpha)$ [s:024]. For uniform distributions under *any* BNIC+IR profit-maximizing mechanism, a tight $1/2$-approximation holds [s:003][s:029]. For general distributions, however, GFT can be driven arbitrarily close to zero [s:004][s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Decomposition inequality.** Starting from McAfee's analysis, decompose GFT using posted prices $(p,q)$ into broker profit plus a residual involving $\min(G(q), 1-F(p))$ times $(\text{FB} - H(p,q))$ where $H(p,q) = \int_q^p G(x)(1-F(x))\,dx$ [s:015].
2. **Special case recovery.** Setting $p = q$ kills both $\Pi_{\text{ro}}$ and $H$, recovering McAfee's $1/2$-approximation as a corollary [s:016].
3. **Case-split on $H(p,q)$.** If $H$ is small, then $\Pi_{\text{ro}} \le H$ is also small, but $\min(G(q), 1-F(p))$ may be small too—so no multiplicative bound is available [s:018]. If $H \ge C \cdot \text{FB}$, then the broker's optimal profit $\ge \Pi_{\text{ro}}(p,q) \ge \Delta/16$, and since $\Delta \ge H \ge C \cdot \text{FB}$, the broker's profit is $\ge C'/16 \cdot \text{FB}$ [s:019][s:020].
4. **MHR exploitation for symmetric agents.** For symmetric MHR distributions, construct a specific pair $(p,q)$ at quantiles $(3/4, 1/4)$ where $G(p) \ge 3/4$ and $1-F(q) \ge 3/4$, ensuring $\min(G(q), 1-F(p))$ is a constant and $H(p,q)$ is at least a constant times FB, yielding $1/36$-approximation [s:020].
5. **Bounded hazard rates.** When hazard rates are bounded by $M$, expand FB and GFT differently using symmetry and MHR properties to get the tighter $2/M^2$ bound [s:022].
6. **Quantile-based pricing.** For $\alpha$-quantile to buyer and $\beta$-quantile to seller, GFT $\ge \beta(1-\alpha) \cdot \text{FB}$ follows directly from the decomposition without needing MHR assumptions [s:024][s:025].
7. **Uniform distributions, arbitrary mechanisms.** For $U[0,1]$ distributions, Myerson's virtual valuations give $\phi_F(v) = 2v-1$ and $\phi_G(c) = 2c$, so trade occurs iff $v - c \ge 1/2$; a GFT-maximizing mechanism trades iff $v-c \ge 1/4$; the ratio yields tight $1/2$-approximation [s:029].
8. **General inapproximability.** Construct $F(x) = -a/x + 1$ (truncated to bounded support) so that $\phi_F(v) < \phi_G(c)$ for all $v, c$, making trade never occur under any profit-maximizing BNIC+IR mechanism, driving GFT/FB to zero [s:030].

## 5. Concrete Walkthrough / Core Equation
Consider symmetric uniform distributions $F = G = U[0,1]$ with quantile-based posted pricing at $\alpha = 3/4$ (buyer price) and $\beta = 1/4$ (seller price) [d:toy_check]. The buyer pays $p = \mu_F(3/4) = 3/4$ and the seller receives $q = \mu_G(1/4) = 1/4$. The broker's profit is $\Pi_{\text{ro}} = (p - q)(1-\alpha)\beta = (3/4 - 1/4)(1/4)(3/4) = 3/16$. The first-best GFT for $U[0,1]$ is $\text{FB} = \int_0^1 \int_0^v (v-c)\,dc\,dv = 1/6$. The GFT under posted pricing is $\text{GFT} = \int_0^{1/4}\int_{3/4}^1 (v-c)\,dv\,dc + \int_{1/4}^{3/4}\int_{\max(v,3/4)}^1(v-c)\,dv\,dc$—but more directly, trade occurs when $v \ge p = 3/4$ and $c \le q = 1/4$, so $\text{GFT} = \int_0^{1/4}\int_{3/4}^1 (v-c)\,dv\,dc$. The theorem guarantees $\text{GFT} \ge \beta(1-\alpha)\cdot\text{FB} = (1/4)(1/4)(1/6) = 1/96$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Symmetric U[0,1] distributions, quantile-based posted pricing
alpha, beta = 3/4, 1/4
p = alpha  # buyer price = 3rd quartile of U[0,1]
q = beta   # seller price = 1st quartile of U[0,1]

# First-best GFT for U[0,1]: E[(v-c)*1(v>=c)] = 1/6
FB = 1/6

# GFT under posted pricing: trade iff v >= p and c <= q
# GFT = integral_0^q integral_p^1 (v - c) dv dc
#     = q*(1/2 - p^2/2) + q^2/2*(p - 1)
GFT_actual = q * (0.5 - p**2 / 2) + q**2 / 2 * (p - 1)

# Theoretical lower bound from Theorem 3: beta*(1-alpha)*FB
GFT_bound = beta * (1 - alpha) * FB

# Verify the bound holds
assert GFT_actual >= GFT_bound, f"GFT {GFT_actual} < bound {GFT_bound}"

# Verify broker profit: Pi_ro = (p - q) * (1 - alpha) * beta
Pi_ro = (p - q) * (1 - alpha) * beta
assert abs(Pi_ro - 3/32) < 1e-10

# Verify approximation factor: GFT/FB >= beta*(1-alpha)
approx_factor = GFT_actual / FB
assert approx_factor >= beta * (1 - alpha), f"approx {approx_factor} < {beta*(1-alpha)}"
```

## 6. Verification & Where It Breaks
The positive results hold under specific structural assumptions: symmetric agents with MHR distributions guarantee $1/36$-approximation under optimal posted pricing [s:020], and bounded hazard rates by $M$ tighten this to $2/M^2$ [s:022]. For uniform distributions under *any* BNIC+IR profit-maximizing mechanism, the tight bound is $1/2$ [s:029]. The quantile-based pricing result $\beta(1-\alpha)$ requires $\mu_G(\beta) \le \mu_F(\alpha)$ (i.e., the seller's quantile price is below the buyer's) [s:024]. The results break down catastrophically for general distributions: Theorem 4 shows GFT can be driven arbitrarily close to zero under any profit-maximizing BNIC+IR mechanism [s:030]. This inapproximability persists even with a public seller (singleton $G$) or symmetric identical distributions [s:031][s:032]. The construction uses $F(x) = -a/x + 1$ truncated to bounded support, ensuring $\phi_F(v) < \phi_G(c)$ universally so no trade ever occurs [s:030]. The inapproximability also extends to social welfare in general-distribution and public-seller settings [s:033].
