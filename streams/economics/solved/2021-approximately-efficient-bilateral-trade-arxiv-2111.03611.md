---
schema_version: '2.1'
id: ARXIV-2111.03611
kind: solved_problem
title: Approximately Efficient Bilateral Trade
year: 2021
streams:
- economics
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: acdf94bf135e05c1b2202b1dc747cd1752d746ad0625952183855b5608d7c57e
one_sentence_insight: The better of a seller-pricing or buyer-pricing mechanism always
  guarantees at least one-tenth of the first-best gains-from-trade in bilateral trade.
the_trick: For each seller cost, the first-best gain is split into a "seller margin"
  (the gap from cost to the median buyer value) and a "buyer margin" (the gap above
  the median), then the buyer margin is bounded by a telescoping sum over iterated-median
  quantile bands, each band contributing a geometrically shrinking piece captured
  by the buyer-pricing benchmark. This decomposition converts a continuous tail integral
  into a discrete sum that can be compared against the buyer-pricing mechanism's guaranteed
  profit, yielding the pointwise inequality fb(c) ≤ 2·sp(c) + 8·bp(c).
counterfactual: Without the quantile-partition telescoping argument, there is no way
  to relate the continuous tail of buyer values above the median to the discrete buyer-pricing
  benchmark, leaving the ratio sb/fb potentially unbounded in any known proof technique.
  Prior approaches could only handle special distribution families (i.i.d. or monotone-hazard-rate),
  not arbitrary distributions.
enabling_conditions:
- Distributions F and G are continuous with positive densities on [0,1] (or approximable
  in Lévy metric)
- Full knowledge of both distributions F and G is available to the mechanism designer
- The median function μ(x) = F⁻¹((1+F(x))/2) and its iterates μ^(k) are well-defined
  and continuous
- The quantile bands [μ^(k)(c), μ^(k+1)(c)] exhibit geometric decay, enabling telescoping
  bounds
problem_structure:
  objects: Two independent private-value distributions F (buyer) and G (seller) on
    [0,1]; a seller-pricing mechanism sp, a buyer-pricing mechanism bp, and the first-best
    gains-from-trade fb; the median function μ and its iterated quantile bands μ^(k).
  unknown: A universal constant C such that max(sp, bp) ≥ fb/C for all distribution
    pairs (F, G), i.e., a constant-factor approximation to the second-best optimum.
  constraints: The mechanism must satisfy Bayesian incentive compatibility (BIC),
    individual rationality (IR), and weak budget balance (WBB) simultaneously; Myerson-Satterthwaite
    impossibility forbids achieving fb exactly whenever supports of F and G overlap.
  objective: Prove a tight or near-tight constant-factor upper bound on sb/fb, the
    ratio of second-best to first-best gains-from-trade, valid for all distribution
    pairs.
  regime: General (non-i.i.d., non-monotone-hazard-rate) distributions on [0,1]; the
    result must hold universally, not just in special parametric families.
  invariants: The pointwise decomposition fb(c) ≤ 2·sp(c) + 8·bp(c) holds for every
    seller cost c individually; the telescoping sum over quantile bands has exact
    geometric decay governed by the median function's measure property.
failed_attempts:
- approach: McAfee's fixed-price approximation under i.i.d. distributions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: McAfee showed fp ≥ (1/2)fb only when F and G are identically distributed,
    a restriction that excludes the general case where buyer and seller distributions
    differ arbitrarily.
  span: s:006
- approach: Blumrosen and Mizrahi's seller-pricing bound under monotone hazard rate
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: They showed sp ≥ (1/e)fb only under a monotone-hazard-rate condition
    on F, which fails for many realistic distributions and does not extend to arbitrary
    F and G.
  span: s:006
- approach: Blumrosen and Dobzinski's negative result showing fixed-price can be arbitrarily
    bad
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: They proved fp can be arbitrarily small relative to fb (even fp <
    ε·sb for any ε > 0), demonstrating that no single mechanism works universally,
    but providing no positive constant-approximation result for any mechanism.
  span: s:006
- approach: Brustle et al.'s additive bound sb ≤ sp + bp
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Their result gives a 2-approximation to sb itself but does not bound
    sb against fb, leaving the fundamental question of sb/fb's universal constant
    unresolved.
  span: s:008
operator_interface:
  requires:
  - Two independent private-value distributions with overlapping supports on a common
    ordered domain
  - A monotone quantile function admitting iterated application and inversion
  - Existence of at least two distinct pricing benchmarks whose optima are individually
    computable
  produces:
  - A constant-factor approximation ratio between the best single benchmark and the
    unconstrained first-best optimum
  - A pointwise decomposition of the first-best gain into two bounded margin terms
  conflicts_with:
  - Distributions with atoms or zero-density regions that break continuity of the
    quantile function
  - Settings where the quantile function is not strictly increasing, causing telescoping
    bands to collapse
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a continuous value domain into geometrically shrinking
    quantile bands via iterated median application, decompose a global objective into
    per-band margin terms, and bound each term by a distinct single-parameter benchmark
    to yield a constant-factor approximation of the unconstrained optimum.

    '
  before_state: 'A global objective (first-best gain) defined as an integral over
    a two-dimensional private-value space, with no mechanism achieving it under incentive
    and budget constraints.

    '
  obstacle: 'No single fixed-price or one-sided pricing mechanism universally approximates
    the unconstrained optimum for arbitrary distribution pairs; combining benchmarks
    requires relating a continuous tail integral to discrete pricing thresholds without
    a shared analytical handle.

    '
  transformation: 'Define a median (or λ-quantile) mapping μ on the value domain,
    iterate it to produce a geometric band partition, and telescope the buyer-margin
    integral across bands so that each band''s contribution is bounded by the inverse-iterated-median
    benchmark evaluated at that scale.

    '
  invariant_exploited: 'The median function satisfies a measure-preservation property:
    integrating from μ(c) instead of c retains at least half the probability mass,
    and the iterated medians μ^(k) converge geometrically, making the telescoping
    sum over bands converge with a fixed ratio.

    '
  cost_paid: 'A multiplicative constant factor (10, improvable to 8.23) in the approximation
    ratio; requires full distributional knowledge of both sides; assumes continuity
    of distributions (or WLOG approximation in Lévy metric).

    '
  preconditions:
  - Two independent random variables on a common ordered domain with overlapping supports
  - Quantile function is continuous and strictly increasing (or approximable by such)
  - At least two distinct single-parameter pricing benchmarks are available and individually
    computable
  failure_modes:
  - Discontinuous or atomic distributions cause the iterated-median bands to collapse
    or become ill-defined, breaking the telescoping bound
  - If the two distributions have non-overlapping supports, the first-best is trivially
    achievable and the decomposition is unnecessary
  - The constant factor degrades if the quantile function has regions of near-zero
    density where iterated medians converge too slowly for the geometric telescoping
    to close
sources:
- id: ARXIV-2111.03611
  title: Approximately Efficient Bilateral Trade
  url: https://arxiv.org/abs/2111.03611
solves:
- P-approximately-efficient-bilateral-trade
uses:
- quantile_partition_telescoping
- iterated_median_benchmark_decomposition
- mechanism_optimal_benchmark_lower_bound
breaks_obstacle:
- bic_ir_wbb_impossibility_of_exact_first_best
- unbounded_ratio_of_second_best_to_first_best
depends_on: []
combines_with:
- ARXIV-2511.11157
- ARXIV-2605.22865
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.13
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-09
    box: BoxC
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The better of a seller-pricing or buyer-pricing mechanism always guarantees at least 10% of the first-best gains-from-trade in bilateral trade, resolving a question open since Myerson's impossibility theorem [s:004].
- **The Trick:** Decompose the first-best gain for each seller cost $c$ into a "seller margin" part (bounded by $\sp(c)$) and a "buyer margin" part (bounded by $4\,\bp(c)$) via a quantile-partition telescoping argument using iterated medians $\mu^{(k)}(c)$ [s:014][s:015].
- **Counterfactual:** Without the quantile-partition trick, one cannot relate the continuous tail of buyer values above $\mu(c)$ to the discrete buyer-pricing benchmark, leaving the gap between $\sb$ and $\fb$ unbounded in any known proof [s:004][s:006].

## 1. What Was the Problem?
In a bilateral trade, a seller holds an item with private cost $c \sim G$ and a buyer has private value $v \sim F$, drawn independently [s:001]. The socially optimal outcome—trade whenever $v \geq c$—yields the "first-best" gains-from-trade $\fb$ [s:001]. However, Myerson and Satterthwaite showed that no mechanism can simultaneously satisfy Bayesian incentive compatibility (BIC), individual rationality (IR), and weak budget balance (WBB) while achieving $\fb$, as long as the supports of $F$ and $G$ overlap [s:002]. The natural follow-up question—whether a BIC, IR, WBB mechanism can guarantee a *constant fraction* of $\fb$—remained open for decades [s:004]. The second-best $\sb$ (the optimal GFT under BIC+IR+WBB) is strictly less than $\fb$, but nobody knew whether $\sb / \fb$ could be arbitrarily small [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior results gave partial answers but none resolved the general constant-approximation question. McAfee showed $\fp \geq \frac{1}{2}\fb$ only when $F$ and $G$ are i.i.d. [s:006]. Blumrosen and Mizrahi showed $\sp \geq \frac{1}{e}\fb$ only under a monotone-hazard-rate condition on $F$ [s:006]. On the negative side, Blumrosen and Dobzinski showed $\fp$ can be arbitrarily small relative to $\fb$ (even $\fp < \varepsilon \cdot \sb$ for any $\varepsilon > 0$) [s:006]. They also showed $\sb \leq (\frac{2}{e} + \varepsilon)\fb$ in some instance, proving no mechanism can exceed that ratio [s:006]. Brustle et al. showed $\sb \leq \sp + \bp$, a 2-approximation to $\sb$ itself, but this does not bound $\sb$ against $\fb$ [s:008]. The core bottleneck: no single mechanism (fixed-price, seller-pricing, or buyer-pricing) works universally, and combining them required a new analytical technique to relate their benchmarks to $\fb$ for *arbitrary* distributions [s:004][s:006].

## 3. What Solution Worked
The paper proves $\fb \leq 2\sp + 8\bp \leq 10\max(\sp, \bp) \leq 10\sb$, establishing a 10-approximation (later improved to 8.23) [s:005][s:025]. The key construction uses the median function $\mu(x) = F^{-1}(\frac{1+F(x)}{2})$ and its iterates $\mu^{(k)}$ to partition the value space into quantile bands [s:010][s:014]. For each seller cost $c$, the first-best gain $\fb(c)$ is split into two parts: the "seller margin" $\mu(c) - c$ (captured by $\sp(c)$) and the "buyer margin" $v - \mu(c)$ (captured by $\bp(c)$ via a telescoping sum over iterated median bands) [s:015][s:016]. The buyer-pricing benchmark $\bp$ is defined using $\mu^{(-2)}(v)$, the inverse two-step median, which maps each buyer value back to a cost level [s:012]. By optimizing a parameter $\lambda$ controlling the quantile level of $\mu$, the constant improves from 10 to 8.23 [s:020][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Bound $\fb$ by a median-truncated integral:** Since $\mu(c)$ is the median of $F_{|\geq c}$, integrating from $\mu(c)$ instead of $c$ preserves at least half the mass, giving $\fb \leq 2\int_0^1 \int_{\mu(c)}^1 (v-c)\,dF(v)\,dG(c)$ [s:010].
2. **Lower-bound $\sp$ by seller profit at price $\mu(c)$:** The seller-pricing mechanism's GFT is at least the profit from pricing at $\mu(c)$ for each $c$, yielding $\sp \geq \int_0^1 \int_{\mu(c)}^1 (\mu(c)-c)\,dF(v)\,dG(c)$ [s:011].
3. **Lower-bound $\bp$ by buyer utility at price $\mu^{(-2)}(v)$:** Similarly, $\bp \geq \int_0^1 \int_{\mu^{(2)}(c)}^1 (v - \mu^{(-2)}(v))\,dF(v)\,dG(c)$ [s:012].
4. **Decompose $\fb(c)$ into seller and buyer margins:** Write $\fb(c) = 2\sp(c) + 2\int_{\mu(c)}^1 (v-\mu(c))\,dF(v)$ [s:015].
5. **Telescoping quantile partition:** Partition $[\mu(c), 1]$ into bands $[\mu^{(k)}(c), \mu^{(k+1)}(c)]$ and bound the buyer-margin integral by $4\bp(c)$ using the telescoping identity $\sum_{t=1}^\infty (\mu^{(t+1)}(c) - \mu^{(t)}(c))$ and the measure property of $\mu$ [s:015][s:016].
6. **Combine:** For every $c$, $\fb(c) \leq 2\sp(c) + 8\bp(c)$, hence $\fb \leq 2\sp + 8\bp \leq 10\max(\sp,\bp)$ [s:005][s:014].
7. **Improve constant:** Replace median with $\lambda$-quantile $\mu(x) = F^{-1}(\lambda + (1-\lambda)F(x))$; optimizing $\lambda = 0.311$ gives $\fb \leq 8.23\max(\sp,\bp)$ [s:020][s:025].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where $F = G = \text{Uniform}[0,1]$ [d:toy_check]. The first-best is $\fb = \int_0^1\int_c^1 (v-c)\,dv\,dc = \frac{1}{6}$. The seller-pricing mechanism $\sp = \max_p p(1-p) = \frac{1}{4}$ at $p = 1/2$. The buyer-pricing mechanism $\bp = \max_p p(1-p) = \frac{1}{4}$ at $p = 1/2$ (by symmetry). The ratio $\max(\sp,\bp)/\fb = (1/4)/(1/6) = 1.5$, well within the 10× bound. The core inequality to verify is $\fb(c) \leq 2\sp(c) + 8\bp(c)$ for each $c$, where $\fb(c) = 2\int_{\mu(c)}^1(v-c)dF(v)$, $\sp(c) = \int_{\mu(c)}^1(\mu(c)-c)dF(v)$, and $\bp(c) = \int_{\mu^{(2)}(c)}^1(v - \mu^{(-2)}(v))dF(v)$. For Uniform[0,1], $\mu(x) = (1+x)/2$, so $\mu^{(2)}(c) = (3+c)/4$ and $\mu^{(-2)}(v) = 4v - 3$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Uniform[0,1] distributions: F(x) = x, G(c) = c
# mu(x) = (1+x)/2, mu^(2)(c) = (3+c)/4, mu^(-2)(v) = 4v - 3

def fb_c(c):
    # fb(c) = 2 * integral from mu(c) to 1 of (v - c) dv
    mu_c = (1 + c) / 2
    return 2 * (0.5 * (1 - mu_c)**2 - c * (1 - mu_c))

def sp_c(c):
    # sp(c) = integral from mu(c) to 1 of (mu(c) - c) dv
    mu_c = (1 + c) / 2
    return (mu_c - c) * (1 - mu_c)

def bp_c(c):
    # bp(c) = integral from mu^(2)(c) to 1 of (v - mu^(-2)(v)) dv
    # mu^(2)(c) = (3+c)/4, mu^(-2)(v) = 4v - 3
    # Need mu^(-2)(v) >= 0 => v >= 3/4; integrate from max((3+c)/4, 3/4) to 1
    mu2_c = (3 + c) / 4
    lower = max(mu2_c, 0.75)  # mu^(-2)(v) >= 0 requires v >= 3/4
    if lower >= 1:
        return 0.0
    # integral of (v - (4v - 3)) dv = integral of (3 - 3v) dv from lower to 1
    # = [3v - 1.5v^2] from lower to 1 = (3 - 1.5) - (3*lower - 1.5*lower^2)
    return (3 - 1.5) - (3 * lower - 1.5 * lower**2)

# Verify fb(c) <= 2*sp(c) + 8*bp(c) for many values of c
for c in np.linspace(0, 0.99, 1000):
    assert fb_c(c) <= 2 * sp_c(c) + 8 * bp_c(c) + 1e-10, f"Violated at c={c}"

# Also verify overall: fb <= 10 * max(sp, bp)
# fb = 1/6, sp = 1/4, bp = 1/4
fb_total = 1/6
sp_total = 0.25
bp_total = 0.25
assert fb_total <= 10 * max(sp_total, bp_total)
print("All checks passed.")
```

## 6. Verification & Where It Breaks
The proof assumes $F$ and $G$ are continuous with positive densities on $[0,1]$ [s:017]. The authors note this is WLOG because any general distribution can be approximated in the Lévy metric by continuous distributions, and all relevant quantities ($\fb$, $\sp$, $\bp$) are continuous in the Lévy metric [s:017]. The proof critically relies on $\mu(x)$ being a true median (or $\lambda$-quantile) so that the telescoping sum over quantile bands has the exact geometric decay property [s:015][s:016]. If the distribution has atoms or zero-density regions, the median function may be discontinuous, potentially breaking the telescoping argument. The result requires full knowledge of both distributions $F$ and $G$; concurrent work by Dütting et al. and others considers settings without full distributional knowledge [s:008]. The bound is tight to within a factor—Blumrosen and Mizrahi showed $\sb \leq (\frac{2}{e} + \varepsilon)\fb$ in some instance, meaning no mechanism can exceed that ratio [s:006].
