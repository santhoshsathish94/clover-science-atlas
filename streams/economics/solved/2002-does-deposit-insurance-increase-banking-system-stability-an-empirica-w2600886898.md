---
schema_version: '2.1'
id: W2600886898
kind: solved_problem
title: Does deposit insurance increase banking system stability? An empirical investigation
year: 2002
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ac007e528a3559048692247fc9ddd1552eb1235b5aa873ce88d136366ddd76cb
one_sentence_insight: Explicit deposit insurance increases banking system instability because moral hazard
  from risk-taking dominates run-prevention, especially where institutions are weak.
the_trick: The authors decompose the crude binary "has deposit insurance" dummy into a battery of design-feature
  dummies—coverage limits, coinsurance, funding type, management structure, and membership rules—then
  interact each with institutional-quality indexes. This reveals that the moral hazard channel dominates
  the run-prevention channel, but only when prudential regulation and institutional quality are weak,
  resolving the theoretical ambiguity with granular cross-country panel evidence.
counterfactual: Without the design-feature decomposition and institutional interaction tests, the ambiguous
  theoretical prediction (deposit insurance both prevents runs and encourages risk-taking) would have
  remained empirically unresolvable. Policymakers would lack evidence-based guidance on how to structure
  deposit insurance schemes to minimize fragility.
enabling_conditions:
- Cross-country panel data (61 countries, 1980–1997) with identified systemic banking crises
- New World Bank dataset capturing detailed design features of each country's deposit insurance scheme
- Institutional-quality indexes (rule of law, contract enforcement, bureaucracy quality, corruption) available
  for interaction terms
- Two-stage logit and 2SLS estimation to address simultaneity bias between insurance adoption and crisis
  occurrence
problem_structure:
  objects: A panel of 61 countries over 1980–1997, each characterized by a vector of deposit insurance
    design features (coverage limits, coinsurance, funding type, management, membership) and institutional-quality
    indexes (rule of law, contract enforcement, bureaucracy quality, corruption). The outcome is a binary
    systemic banking crisis indicator per country-year.
  unknown: The net causal effect of explicit deposit insurance on the probability of systemic banking
    crises, and how that effect varies as a function of insurance scheme design and institutional quality.
  constraints: Deposit insurance adoption is endogenous (countries may adopt insurance because their systems
    are fragile), creating simultaneity bias. The theoretical sign of the net effect is ambiguous a priori
    because run-prevention and moral hazard channels push in opposite directions. Institutional proxies
    are indirect measures rather than direct assessments of prudential regulation quality.
  objective: Identify the sign and magnitude of the net effect of deposit insurance on banking crisis
    probability, and determine which design features and institutional conditions moderate that effect,
    using multivariate logit estimation with interaction terms and instrumental-variable robustness checks.
  regime: Cross-country panel regime (61 countries, 1980–1997) with a low base rate of systemic crises
    (4.4 percent of observations), requiring logit models that handle rare binary outcomes and endogenous
    treatment adoption.
  invariants: The moral hazard channel (insurance severs the link between funding cost and asset risk)
    operates regardless of institutional quality, but its magnitude is modulated by institutional strength.
    The run-prevention channel (Diamond-Dybvig mechanism) is structurally present in all deposit insurance
    schemes but is empirically dominated by the moral hazard channel in the data.
failed_attempts:
- approach: Pure theoretical prediction of the net effect of deposit insurance on stability
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Economic theory predicted two opposing effects—run prevention and moral hazard—but could
    not resolve which channel dominates because the balance depends on institutional context that theory
    did not quantify, leaving the net sign empirically unidentifiable without data.
  span: s:003
- approach: Simple binary dummy variable for 'has deposit insurance / doesn't' in cross-country regressions
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A crude zero-one dummy conflated enormously different schemes (e.g., Swiss coverage of
    45 percent of deposits vs. Venezuelan unlimited coverage), masking the very design features—coverage
    limits, coinsurance, funding type, management—that theory predicted would determine whether moral
    hazard or run-prevention dominates.
  span: s:004
- approach: Naive regression of banking crises on deposit insurance without addressing endogeneity of
    adoption
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Countries might adopt deposit insurance precisely because their banking systems were
    already fragile, creating simultaneity bias that would make any naive regression coefficient uninformative
    about the causal effect of insurance on stability.
  span: s:017
operator_interface:
  requires:
  - A panel dataset with a binary or multi-level treatment variable whose aggregate effect is theoretically
    ambiguous (opposing channels)
  - Measurable moderator variables (institutional or contextual) that interact with the treatment to determine
    net effect sign
  - At least one valid exclusion-restriction instrument for the treatment to address endogeneity
  produces:
  - Sign-resolved net treatment effect conditional on moderator levels, with interaction coefficients
    quantifying moderation strength
  - Robustness-certified causal estimate free of simultaneity bias via two-stage or IV correction
  conflicts_with:
  - When no valid exclusion-restriction instrument exists, the endogeneity correction fails and the interaction
    decomposition remains correlational
  - When the moderator variable is itself endogenous to the treatment, interaction terms absorb reverse-causality
    bias rather than genuine moderation
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: interaction_moderated_treatment_decomposition
  abstract_form: 'Decompose a single ambiguous binary treatment into a multi-level design-feature vector,
    interact each component with measured moderator variables in a nonlinear probability model, and apply
    a two-stage or IV correction to isolate the conditional net effect sign from endogenous treatment
    assignment.

    '
  before_state: 'A binary treatment variable with a theoretically ambiguous net effect (two opposing causal
    channels of unknown relative magnitude), observed across a heterogeneous panel where treatment design
    varies in multiple dimensions, and where treatment assignment may be endogenous to the outcome.

    '
  obstacle: 'The aggregate treatment effect conflates two opposing causal channels whose relative strength
    depends on unmeasured design features and institutional context; a single dummy cannot resolve the
    sign, and naive regression suffers from simultaneity bias because the treatment is endogenously assigned.

    '
  transformation: '(1) Replace the binary treatment with a multi-level categorical decomposition reflecting
    distinct design dimensions. (2) Interact each decomposed component with moderator variables in a nonlinear
    probability model to obtain conditional marginal effects. (3) Estimate a first-stage model of treatment
    assignment on candidate instruments, then apply a two-stage or 2SLS correction to purge simultaneity
    bias from the interaction estimates.

    '
  invariant_exploited: 'The sign of the conditional marginal effect of treatment on outcome is a function
    of moderator levels through the interaction coefficient; when the interaction term is sufficiently
    large and negative, the net treatment effect crosses zero at a computable moderator threshold, allowing
    the ambiguous aggregate sign to be resolved into a context-dependent conditional sign.

    '
  cost_paid: 'Requires construction of a detailed multi-dimensional treatment-design dataset (high data-collection
    cost), a valid exclusion-restriction instrument for the endogeneity correction (scarce in practice),
    and sufficient cross-sectional and temporal variation to identify all interaction terms without collinearity;
    the two-stage correction amplifies standard errors relative to a naive estimator.

    '
  preconditions:
  - Treatment must be adoptable at the unit level with observable design variation across units
  - At least one moderator variable must be exogenous or pre-determined relative to the treatment
  - A valid instrument for treatment assignment must exist (correlated with treatment, uncorrelated with
    outcome error)
  - Panel or cross-sectional variation must be sufficient to identify all interaction terms
  failure_modes:
  - When no valid instrument exists, the endogeneity correction is infeasible and the interaction estimates
    remain subject to simultaneity bias
  - When the moderator variable is endogenous to the treatment (e.g., institutions degrade because of
    the treatment itself), interaction coefficients absorb reverse-causality bias
  - When design-feature categories are too fine relative to sample size, interaction terms become unidentified
    or imprecisely estimated
  - When the treatment is universally adopted (no variation), the decomposition collapses to the original
    binary case with no design heterogeneity to exploit
sources:
- id: W2600886898
  title: Does deposit insurance increase banking system stability? An empirical investigation
  url: https://doi.org/10.1016/s0304-3932(02)00171-x
solves:
- P-does-deposit-insurance-increase-banking-system-stability
uses:
- interaction-effect-decomposition
- endogeneity-instrumental-variable-correction
breaks_obstacle:
- ambiguous-binary-treatment-confounding
- endogenous-treatment-assignment-simultaneity
depends_on: []
combines_with:
- W3121807858
provenance:
  memory_snapshot_sha: 0b03bc9910a8
  domain_engineer:
    role: eng-03
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 65.9
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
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

- **One-Sentence Insight:** Explicit deposit insurance tends to be detrimental to bank stability, the more so where bank interest rates have been deregulated and where the institutional environment is weak [s:022].
- **The Trick:** The authors decompose the crude binary deposit insurance dummy into a battery of design-feature dummies—coverage limits, coinsurance, funding type, management structure, and membership rules—then interact each with institutional-quality indexes to show that the moral hazard channel dominates the run-prevention channel, but only when prudential regulation is weak [s:015][s:016].
- **Counterfactual:** Without this granular design-feature decomposition and the institutional interaction tests, the ambiguous theoretical prediction (deposit insurance both prevents runs and encourages risk-taking) would have remained empirically unresolvable, leaving policymakers with no evidence-based guidance on how to structure deposit insurance schemes to minimize fragility [s:003][s:005].

## 1. What Was the Problem?

The first formal national deposit insurance system was established in the U.S. in 1934 to prevent the extensive bank runs that contributed to the Great Depression, and by the 1990s most OECD and many developing countries had adopted some form of explicit depositor protection [s:002]. Economic theory predicted two opposing effects: deposit insurance could prevent self-fulfilling depositor runs, but it simultaneously created moral hazard by severing the link between a bank's funding cost and its asset risk, encouraging high-risk lending [s:003]. The U.S. Savings & Loan crisis of the 1980s was widely attributed to exactly this moral hazard combined with financial liberalization and regulatory failure [s:003]. Despite the theoretical ambiguity and the real-world policy stakes, no comprehensive empirical investigation existed to determine whether deposit insurance actually increased or decreased banking system stability across countries [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was twofold. First, theory alone could not resolve the sign of the net effect: deposit insurance reduces run probability but increases risk-taking, and the balance depends on institutional context that theory did not quantify [s:003]. Second, prior empirical work lacked the data granularity to distinguish between deposit insurance schemes that differed substantially in design—coverage limits, coinsurance, funding mechanisms, management structures, and membership rules all varied enormously across the 61 countries in the sample [s:004][s:006]. A simple zero-one dummy for "has deposit insurance" would conflate schemes with very different coverage and funding features, masking the very design features that theory predicted would matter [s:011][s:012]. Additionally, the endogeneity problem—countries might adopt deposit insurance precisely because their banking systems were fragile—threatened to produce simultaneity bias that would make any naive regression uninformative [s:017].

## 3. What Solution Worked

The authors built a panel of 61 countries over 1980–1997 with 40 identified systemic banking crises (4.4 percent of observations) and assembled a new World Bank dataset capturing detailed design features of each country's deposit insurance scheme [s:004][s:007][s:008]. They estimated multivariate logit models of banking crisis probability, replacing the crude binary deposit insurance dummy with refined multi-level dummies for coverage limits, coinsurance, funding type, management, and membership [s:010][s:011][s:013]. They then interacted these design variables with institutional-quality indexes (rule of law, contract enforcement, bureaucracy quality, corruption) to test whether strong institutions curb the moral hazard effect [s:015][s:016]. Finally, they addressed simultaneity bias through a two-stage logit estimation and a 2SLS cross-check, confirming that the baseline results were not driven by endogeneity [s:017][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Panel construction and crisis identification:** The authors assembled a 61-country panel for 1980–1997, identifying 40 systemic banking crises using criteria including non-performing assets reaching at least 10 percent of total assets, rescue costs at least 2 percent of GDP, or large-scale nationalizations and deposit freezes [s:008].

2. **Design-feature decomposition:** Rather than a single binary dummy, they constructed multi-level dummies: a three-way dummy for interest rate controls (no insurance / insurance with controls / insurance with liberalized rates), coverage dummies (no coinsurance, unlimited coverage, actual coverage share), funding type (unfunded / funded / government-financed), management (government / private / joint), and membership (compulsory / voluntary) [s:010][s:011][s:013][s:014].

3. **Baseline result — deposit insurance increases fragility:** The deposit insurance dummy had a positive and significant coefficient, confirming that explicit deposit insurance raises banking crisis probability, and the effect was stronger under liberalized interest rates, consistent with the moral hazard channel [s:010].

4. **Design features matter:** Unlimited coverage, no coinsurance, funded schemes, and government management all amplified fragility, while compulsory membership reduced it by limiting adverse selection [s:012][s:013][s:014].

5. **Institutional interaction curbs the effect:** Interaction terms between deposit insurance and institutional indexes (rule of law, contract enforcement, bureaucracy quality) were negative and mostly significant, meaning good institutions offset the moral hazard [s:016].

6. **Simultaneity bias addressed:** The two-stage logit showed that only GDP per capita significantly predicted deposit insurance adoption, and the 2SLS results closely matched the baseline, confirming robustness [s:018][s:019].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified logit model where the probability of a banking crisis depends on a deposit insurance dummy and an institutional quality index. The key interaction specification from the paper is: logit(P(crisis)) = β₀ + β₁·DI + β₂·Institution + β₃·(DI × Institution) + controls, where DI is the deposit insurance dummy and Institution is an institutional quality index [s:015][s:016]. The paper finds β₁ > 0 (deposit insurance increases fragility) and β₃ < 0 (better institutions reduce that effect) [s:016]. For a country with DI = 1 and a low institutional score, the net effect on log-odds is β₁ + β₃·(low score), which is large and positive. For a country with DI = 1 and a high institutional score, the net effect shrinks to β₁ + β₃·(high score), which can become negligible or insignificant [s:016]. The following toy check verifies this interaction logic with fixed illustrative numbers:

```python
# [d:toy_check]
import numpy as np

# Illustrative coefficients matching the paper's sign pattern
beta_0 = -3.0   # baseline log-odds
beta_1 = 1.5    # deposit insurance main effect (positive = increases fragility)
beta_2 = -0.8   # institutional quality main effect
beta_3 = -1.2   # interaction: DI x Institution (negative = good institutions curb DI effect)

# Two countries with deposit insurance (DI=1) but different institutional quality
inst_low = 0.2   # weak institutions
inst_high = 0.9  # strong institutions

# Log-odds of banking crisis
log_odds_low = beta_0 + beta_1 * 1 + beta_2 * inst_low + beta_3 * (1 * inst_low)
log_odds_high = beta_0 + beta_1 * 1 + beta_2 * inst_high + beta_3 * (1 * inst_high)

# Convert to probabilities
p_low = 1 / (1 + np.exp(-log_odds_low))
p_high = 1 / (1 + np.exp(-log_odds_high))

# Verify: weak institutions + DI => higher crisis probability than strong institutions + DI
assert p_low > p_high, "Weak institutions should yield higher crisis probability"
# Verify: the DI marginal effect at low institutions is larger than at high institutions
marginal_low = beta_1 + beta_3 * inst_low   # net DI effect at low inst
marginal_high = beta_1 + beta_3 * inst_high  # net DI effect at high inst
assert marginal_low > marginal_high, "DI effect should be stronger under weak institutions"
# Verify: at high institutional quality, DI effect is substantially reduced
assert marginal_high < marginal_low * 0.5, "DI effect should be more than halved at high inst"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The authors verified robustness through multiple channels. First, the two-stage logit and 2SLS estimations confirmed that simultaneity bias was not driving the results: the first-stage regression showed that only GDP per capita significantly predicted deposit insurance adoption, meaning the crisis and adoption decisions were driven by different factors [s:018]. Second, a principal components analysis aggregated all design features into a single moral hazard index, and the first principal component explained over 83 percent of total variation and had a positive significant coefficient at the 5 percent confidence level [s:020]. Third, controlling for past crisis experience (a dummy for crises in the prior three years) did not materially change results [s:021]. However, the analysis has limitations: the sample covers 1980–1997 and may not generalize to post-2008 financial systems; the institutional proxies are indirect measures rather than direct assessments of prudential regulation quality [s:015]; and the study focuses on systemic crises rather than individual bank failures, so it cannot speak to whether deposit insurance prevents individual bank runs while increasing systemic risk through a different channel [s:008][s:022].
