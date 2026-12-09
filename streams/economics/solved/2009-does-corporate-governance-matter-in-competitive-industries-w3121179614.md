---
schema_version: '2.1'
id: W3121179614
kind: solved_problem
title: Does corporate governance matter in competitive industries?
year: 2009
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 25ae2df11a6730b89cf2e562cff64a2043570a8d5f20809ed3f74d4d7287f77d
one_sentence_insight: Product market competition completely eliminates managerial slack—firms in competitive
  industries show virtually no performance decline when corporate governance weakens, while firms in concentrated
  industries suffer a significant ROA drop of approximately 1.5 percentage points.
the_trick: Exploit the staggered state-by-state passage of 30 Business Combination laws (1985–1991) as
  an exogenous shock to corporate governance, since BC laws applied based on state of incorporation—a
  legal formality unrelated to a firm's industry or economic conditions. Then interact the BC dummy with
  industry-level Herfindahl indices in a difference-in-differences design to isolate whether competition
  disciplines managers when hostile takeover threats are removed.
counterfactual: Without BC laws as an exogenous governance shock, corporate governance remains endogenous—firms
  choose their governance structures and poorly performing firms may lobby for antitakeover protections—making
  it impossible to separate whether weak governance causes poor performance or vice versa. Any observed
  correlation between weak governance and poor performance could reflect reverse causation rather than
  a true causal mechanism.
enabling_conditions:
- BC laws applied uniformly to all firms incorporated in a state regardless of industry, creating plausibly
  exogenous variation in governance strength
- Lack of congruence between state of incorporation, state of location, and industry allows inclusion
  of time-varying industry and state-year controls to absorb concurrent shocks
- Staggered passage timing (1985–1991) provides sufficient pre- and post-treatment variation for difference-in-differences
  identification
- Industry concentration (Herfindahl index) is measurable at multiple granularities (2-digit SIC, 4-digit
  SIC, Census Bureau) and via alternative proxies (import penetration, net profit margin)
problem_structure:
  objects: Firm-level ROA observations, state-level BC law passage dummies, industry-level Herfindahl
    concentration indices, and their interaction terms within a panel regression framework with firm and
    year fixed effects.
  unknown: The causal effect of weakened corporate governance on firm performance, and how that effect
    varies as a function of product market competition intensity (Herfindahl index).
  constraints: Corporate governance is endogenous to firm quality; industry concentration is itself potentially
    endogenous; unobserved firm-level factors may correlate with both incorporation state and industry
    conditions; reverse causation from anticipated performance declines must be ruled out.
  objective: Identify the causal effect of an exogenous governance shock on ROA, and determine whether
    product market competition moderates or eliminates that effect.
  regime: Large-sample panel regime with staggered treatment adoption across 30 state laws over 1985–1991,
    observed through Compustat firm-year data with industry concentration measured at multiple SIC levels.
  invariants: The BC law dummy captures a discrete legal change at the state-of-incorporation level; the
    Herfindahl index measures industry structure independently of governance; the interaction BC × Herfindahl
    isolates the differential treatment effect by competition intensity; pre-treatment placebo terms remain
    zero under the null of no anticipation.
failed_attempts:
- approach: Cross-sectional or simple panel regressions correlating governance measures (takeover defenses,
    board structures, shareholder rights) with firm performance
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Corporate governance measures are chosen by firms and correlated with unobserved firm
    quality, making causal inference impossible—prior studies could not separate whether weak governance
    causes poor performance or whether poorly performing firms seek weaker governance protections.
  span: s:012
- approach: Using industry concentration as a proxy for governance effectiveness without exogenous variation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Industry concentration and governance quality are themselves endogenous—concentrated
    industries may tolerate managerial slack because they already enjoy monopoly rents, confounding the
    relationship between competition and governance effectiveness.
  span: s:011
- approach: Relying on theoretical arguments alone (Leibenstein vs. Alchian/Friedman/Stigler) about whether
    competition eliminates X-inefficiencies
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Economists widely agreed competition mitigates agency problems but disagreed on how completely,
    and no existing dataset or identification strategy provided the exogenous variation needed to settle
    the question empirically.
  span: s:004
operator_interface:
  requires:
  - A treatment variable whose assignment is driven by an exogenous administrative or legal rule unrelated
    to unit-level outcomes or unobserved heterogeneity
  - A continuous or ordinal moderator variable that varies across units and plausibly conditions the treatment
    effect
  - Pre-treatment periods for placebo / parallel-trends verification
  - Unit-level and time-level fixed effects to absorb time-invariant confounders and common shocks
  produces:
  - A causal estimate of the treatment effect that varies as a function of the moderator, free from reverse-causation
    and omitted-variable bias under the stated assumptions
  - Quantitative bounds on how the treatment effect scales with the moderator (e.g., near-zero at one
    extreme, large at the other)
  conflicts_with:
  - When the treatment assignment is correlated with unobserved unit-level factors that also drive the
    outcome (violates exogeneity)
  - When the moderator is itself endogenous to the treatment or to anticipated outcome changes
  - When pre-treatment trends in the moderator-treatment interaction are non-zero (violates parallel trends)
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Identify the causal effect of an exogenously assigned treatment on an outcome by exploiting
    staggered adoption of a policy whose assignment rule is orthogonal to unit characteristics, then interact
    the treatment indicator with a continuous moderator to reveal heterogeneous treatment effects across
    the moderator''s support.

    '
  before_state: 'A panel of units observed over time, each receiving a binary treatment at a staggered
    point in time. The treatment assignment is endogenous—correlated with unobserved unit quality or anticipated
    outcome changes—so naive comparisons of treated vs. untreated units yield biased estimates. A continuous
    moderator variable is available that may condition the treatment effect.

    '
  obstacle: 'The treatment variable is endogenous: units self-select into treatment based on unobserved
    characteristics that also affect the outcome, making it impossible to separate causal from correlational
    effects with cross-sectional or simple panel designs. Reverse causation (poor outcomes → treatment)
    and omitted-variable bias (confounders → both treatment and outcome) are both present.

    '
  transformation: '(1) Exploit a policy or rule whose assignment depends on an administrative criterion
    (e.g., legal jurisdiction) that is plausibly exogenous to unit-level outcomes, creating a binary treatment
    indicator. (2) Estimate a difference-in-differences regression with unit and time fixed effects, including
    the treatment dummy, the moderator, and their interaction. (3) Compute the total treatment effect
    as a linear function of the moderator: β_treatment + β_interaction × moderator, evaluated at each
    unit''s moderator value. (4) Validate with pre-treatment placebo interactions and alternative moderator
    measures.

    '
  invariant_exploited: 'The assignment rule for the treatment is invariant to unit-level unobservables
    that drive the outcome—i.e., the administrative criterion (e.g., state of incorporation) is orthogonal
    to the error term in the outcome equation conditional on fixed effects. This orthogonality is the
    exclusion restriction that converts a correlational panel into a causal design.

    '
  cost_paid: '(1) Requires finding a genuinely exogenous assignment rule, which may not exist for many
    treatments. (2) The interaction specification assumes the treatment effect is linear in the moderator;
    non-linear moderation is not captured. (3) Staggered adoption with heterogeneous effects can bias
    two-way fixed-effects estimates if treatment effects vary over time (recent econometric literature
    on dynamic DiD). (4) Statistical power to detect effects in low-moderator subgroups may be limited.

    '
  preconditions:
  - Treatment assignment is driven by an administrative or legal rule plausibly orthogonal to unit-level
    outcome determinants
  - A continuous moderator variable exists that varies across units and is not itself affected by the
    treatment
  - Pre-treatment periods are available to test parallel trends via placebo interaction terms
  - Unit fixed effects absorb time-invariant unit heterogeneity; time fixed effects absorb common shocks
  failure_modes:
  - If the treatment assignment rule is correlated with unobserved unit characteristics that also drive
    the outcome (e.g., firms lobby for the policy based on expected performance), the exogeneity assumption
    fails and estimates are biased
  - If the moderator is endogenous—correlated with the treatment or with anticipated outcome changes—the
    interaction coefficient is confounded
  - If pre-treatment interaction terms are significant, parallel trends is violated and the DiD estimate
    is unreliable
  - If the true treatment effect is non-linear in the moderator, the linear interaction specification
    misspecifies the functional form and produces misleading marginal effects
sources:
- id: W3121179614
  title: Does corporate governance matter in competitive industries?
  url: https://doi.org/10.1016/j.jfineco.2009.10.008
solves:
- P-does-corporate-governance-matter-in-competitive-industri
uses:
- staggered-policy-adoption-as-exogenous-shock
- interaction-difference-in-differences
breaks_obstacle:
- endogenous-treatment-confounded-causal-effect
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 62.59
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Product market competition completely eliminates managerial slack—firms in competitive industries show virtually no performance decline when corporate governance weakens, while firms in non-competitive industries suffer a significant ROA drop of approximately 1.5 percentage points in the most concentrated quintile [s:003][s:016].
- **The Trick:** Use the staggered state-by-state passage of 30 Business Combination (BC) laws between 1985–1991 as an exogenous shock to corporate governance, then interact the BC dummy with industry-level Herfindahl indices to isolate whether competition disciplines managers when takeover threats are removed [s:005][s:011].
- **Counterfactual:** Without BC laws, firms face hostile takeover threats that keep managerial slack in check; the laws reduce this fear, creating opportunity for managers to shirk—but only where product market competition does not already enforce discipline [s:003][s:005].

## 1. What Was the Problem?

Economists widely agree that product market competition mitigates managerial agency problems, but they disagree on how completely it does so [s:004]. Leibenstein (1966) argued competition reduces but does not eliminate X-inefficiencies, while Alchian (1950), Friedman (1953), and Stigler (1958) claimed competitive industries leave no room for managerial slack at all [s:004]. The empirical bottleneck was identification: corporate governance is endogenous—firms choose governance structures, and poorly performing firms may lobby for antitakeover protections, making it nearly impossible to isolate the causal effect of governance on performance [s:012][s:013]. Without exogenous variation in governance strength, any observed correlation between weak governance and poor performance could reflect reverse causation rather than a true causal mechanism [s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental obstacle was that corporate governance measures—such as takeover defenses, board structures, or shareholder rights—are chosen by firms and correlated with unobserved firm quality, making causal inference impossible with cross-sectional or simple panel designs [s:012]. Prior studies could not separate whether weak governance causes poor performance or whether poorly performing firms seek weaker governance protections [s:013]. Additionally, industry concentration and governance quality are themselves endogenous: concentrated industries may tolerate managerial slack because they already enjoy monopoly rents, confounding the relationship between competition and governance effectiveness [s:011]. The authors needed a source of variation in governance that was truly exogenous to firm-level decisions and industry conditions, which no existing dataset or identification strategy provided [s:005][s:012].

## 3. What Solution Worked

The solution exploits 30 Business Combination laws passed state-by-state between 1985–1991, which imposed moratoriums on mergers and asset sales after a shareholder crossed a threshold, making hostile takeovers more difficult [s:005]. Because BC laws applied based on state of incorporation—a legal formality largely unrelated to a firm's industry or economic conditions—this created exogenous variation in governance strength [s:012]. The key identification move is a difference-in-differences design: compare ROA changes before and after BC law passage for firms in competitive versus non-competitive industries, using the interaction BC × Herfindahl to capture differential effects [s:011]. The lack of congruence between state of incorporation, state of location, and industry allows inclusion of time-varying industry and state-year controls to absorb concurrent shocks [s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Exogenous shock identification:** BC laws applied uniformly to all firms incorporated in a state regardless of industry, and lobbying was an exclusive political process unlikely driven by broad coalitions, making the laws plausibly exogenous [s:005][s:013][s:017].
2. **Difference-in-differences specification:** The regression includes firm and year fixed effects, a BC dummy, a Herfindahl index, and their interaction, with the total BC effect computed as β₁ + β₃ × Herfindahl [s:011].
3. **Competition heterogeneity revealed:** The BC dummy alone is close to zero and insignificant (limit effect as Herfindahl → 0), while the interaction BC × Herfindahl is negative and highly significant, meaning performance drops only in concentrated industries [s:015][s:016].
4. **Quantitative magnitude:** In the lowest Herfindahl quintile (mean 0.067), ROA drops only 0.1 percentage points; in the highest quintile (mean 0.479), ROA drops 1.5 percentage points [s:016].
5. **Robustness across measures:** Results hold with 2-digit and 4-digit SIC Herfindahl indices, lagged and historic Herfindahl indices, Census Bureau Herfindahl, import penetration, and industry net profit margin [s:006][s:021][s:022].
6. **Dynamic placebo test:** Pre-treatment interaction terms (Before(−2) × Herfindahl, Before(−1) × Herfindahl) are insignificant, ruling out reverse causation from anticipated performance declines [s:013][s:017].
7. **Event study confirmation:** Cumulative abnormal returns around first newspaper reports of BC laws are −0.32% on average, but −0.54% for high-Herfindahl portfolios versus insignificant returns for low-Herfindahl portfolios [s:007].

## 5. Concrete Walkthrough / Core Equation

Consider two firms: Firm A operates in a competitive industry (Herfindahl = 0.05) and Firm B in a concentrated industry (Herfindahl = 0.50). Both are incorporated in states that pass BC laws. The total effect of BC law passage on ROA is computed as β₁ + β₃ × Herfindahl, where β₁ captures the limit effect in perfectly competitive industries and β₃ captures how the effect scales with concentration [s:011]. Using the paper's estimates from column [4] of Table III: β₁ ≈ 0.001 and β₃ ≈ −0.033 [s:016]. For Firm A: effect = 0.001 + (−0.033 × 0.05) = −0.00065 ≈ −0.07 percentage points (negligible). For Firm B: effect = 0.001 + (−0.033 × 0.50) = −0.0155 ≈ −1.55 percentage points (substantial decline) [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Paper's estimated coefficients from Table III, column [4]
beta_1 = 0.001   # limit effect as Herfindahl -> 0
beta_3 = -0.033  # interaction coefficient BC x Herfindahl

# Toy firms
herfindahl_competitive = 0.05   # lowest quintile ~0.067, using 0.05 for simplicity
herfindahl_concentrated = 0.50  # highest quintile ~0.479, using 0.50 for simplicity

# Compute total BC law effect on ROA for each firm
effect_competitive = beta_1 + beta_3 * herfindahl_competitive
effect_concentrated = beta_1 + beta_3 * herfindahl_concentrated

# Verify: competitive firm effect is near zero, concentrated firm drops ~1.5pp
assert abs(effect_competitive - (-0.00065)) < 1e-4, "Competitive effect mismatch"
assert abs(effect_concentrated - (-0.0155)) < 1e-4, "Concentrated effect mismatch"
assert effect_concentrated < effect_competitive, "Concentrated should drop more"
print(f"Competitive firm ROA effect: {effect_competitive:.5f}")
print(f"Concentrated firm ROA effect: {effect_concentrated:.5f}")
```

## 6. Verification & Where It Breaks

The identification rests on several checks that strengthen confidence: (1) dynamic placebo tests show no pre-treatment effects, ruling out broad-based lobbying or reverse causation [s:013][s:017]; (2) "horse race" regressions including G-Index, E-Index, Poison Pills, Size, Leverage, and Tobin's Q leave the BC × Herfindahl coefficient remarkably stable at −0.026 to −0.032 [s:018]; (3) results survive dropping Delaware firms and firms in states that never passed BC laws [s:006]; (4) heterogeneous time trends and state effects do not explain the results [s:020]. However, the design cannot rule out that unobserved firm-level factors correlated with both incorporation state and industry concentration drive results, though the authors argue this is unlikely given the legal nature of incorporation [s:012]. The mechanism—whether competition prevents "quiet life" slack or some other agency problem—remains partially open, though evidence supports the quiet-life hypothesis through input cost and overhead expenditure channels [s:003][s:007].
