---
schema_version: '2.1'
id: W2145277461
kind: solved_problem
title: Are Choice Experiments Incentive Compatible? A Test with Quality Differentiated Beef Steaks
year: 2004
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b59f2dbacabfafc3013a654c43db4951086b0ee93e0611f23b63d09b3a5b82e2
one_sentence_insight: Hypothetical choice experiments overstate total willingness-to-pay by roughly 1.2×
  but preserve marginal valuations for quality attributes, making them reliable for relative comparisons.
the_trick: The authors ran a between-subject experiment with identical 17-scenario choice sets, randomly
  assigning one group to real binding payment and the other to hypothetical instructions, then estimated
  scale-adjusted discrete choice models (HEV, MNP, RPL) that permit alternative-specific and treatment-specific
  error variances. This design cleanly separates genuine taste differences from differential noise levels
  across treatments, enabling a direct statistical test of whether marginal WTP parameters are invariant
  to payment realism.
counterfactual: Without the between-subject real-payment arm, there is no empirical benchmark to test
  whether hypothetical CE responses reflect true preferences or cheap-talk inflation, leaving stated-preference
  valuations entirely uncalibrated. Within-subject designs would contaminate the comparison because participation
  in one treatment alters behavior in the other.
enabling_conditions:
- Between-subject randomization with demographic equivalence confirmed across treatments
- Identical 17-scenario choice instrument presented to both real-payment and hypothetical groups
- Scale-adjusted discrete choice models (HEV, MNP, RPL) that relax IIA and permit alternative-specific
  error variances
- Private good with real market substitutes and a credible "None" outside option
- Sufficient sample size to estimate alternative-specific scale parameters and test marginal WTP equality
problem_structure:
  objects: Discrete choice sets with five quality-differentiated steak alternatives plus a "None" outside
    option, each characterized by alternative-specific constants and own-price coefficients; treatment
    indicator (real vs. hypothetical payment); error-variance (scale) parameters per alternative per treatment.
  unknown: Whether marginal WTP for quality attribute changes (ratios of attribute constants to price
    coefficients) differs statistically across real-payment and hypothetical treatments, after controlling
    for differential error variance.
  constraints: Scale parameters must differ across treatments and alternatives (confirmed by HEV ratios
    ranging 0.47–1.26); IIA assumption of standard MNL may mask treatment differences if error variances
    are unequal; within-subject contamination is structurally ruled out by design.
  objective: Identify whether hypothetical bias inflates marginal WTP or only total WTP, by testing equality
    of taste parameters across treatments while absorbing scale differences into alternative-specific
    variance terms.
  regime: Finite-sample regime (67 real-payment, 37 hypothetical subjects) with a single private good
    category; statistical power is limited for detecting small marginal WTP differences.
  invariants: Demographic distributions (gender, age, education, income, student status) are invariant
    across treatments; WARP violation rates are negligible in both groups (<0.06%); the choice architecture
    and scenario set are identical across treatments by construction.
failed_attempts:
- approach: Within-subject design comparing real and hypothetical choices by the same individuals
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Participation in one treatment alters behavior in the other, contaminating the comparison
    and making it impossible to cleanly attribute parameter differences to hypothetical bias versus learning
    or fatigue effects.
  span: s:003
- approach: Standard multinomial logit (MNL) model without scale adjustment
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The IIA assumption forces equal error variances across alternatives and treatments, so
    any treatment difference in parameter estimates could reflect either genuine preference shifts or
    differential noise levels, making the two indistinguishable.
  span: s:005
- approach: Random Parameters Logit (RPL) as sole test for treatment equality
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The RPL jointly tests equality of taste parameters and scale, so a rejection cannot isolate
    whether the difference stems from a genuine preference shift or from different error-variance structures
    across treatments.
  span: s:007
operator_interface:
  requires:
  - A between-subject design with two treatment arms sharing an identical choice/task architecture but
    differing in one binding constraint (e.g., real vs. hypothetical stakes)
  - A discrete-choice or similar structural model that admits alternative-specific and treatment-specific
    scale (error-variance) parameters
  - Demographic or covariate equivalence tests confirming non-rejection of mean equality across treatment
    arms
  produces:
  - A decomposition of treatment effects into total-level bias (scale-driven) versus marginal/relative
    validity (taste-driven), with statistical tests isolating which component differs
  - Scale-adjusted parameter estimates that are invariant to differential error variance across treatments
  conflicts_with:
  - Within-subject designs where participation in one treatment arm contaminates behavior in the other
  - Settings where the outside option carries no real opportunity cost (e.g., pure public-goods contexts),
    making the scale-separation identification strategy invalid
  - Contexts with insufficient sample size to power detection of small marginal differences between treatments
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A between-subject calibration design with scale-adjusted structural models separates
    systematic bias from genuine signal by jointly estimating treatment-specific error variances and taste
    parameters, then testing whether relative (marginal) quantities remain invariant across treatments
    while absolute (total) quantities may shift.

    '
  before_state: 'Two treatment arms (one with a binding constraint, one without) produce parameter estimates
    from a structural model, but the source of any observed parameter differences—genuine preference/taste
    shifts versus differential noise/error variance—is unidentified.

    '
  obstacle: 'Without a model that explicitly estimates treatment-specific scale (error-variance) parameters,
    differences in estimated coefficients across treatments conflate true signal changes with changes
    in noise magnitude, making it impossible to determine whether the unconstrained treatment''s estimates
    are systematically biased or merely noisier.

    '
  transformation: '(1) Randomly assign subjects to two arms sharing identical task architecture but differing
    in binding-constraint status. (2) Estimate a structural model with alternative-specific and treatment-specific
    scale parameters (e.g., HEV, MNP, or RPL). (3) Decompose estimated quantities into total-level (scale-sensitive)
    and marginal/relative (scale-invariant) components. (4) Test statistical equality of marginal components
    across treatments while allowing total-level components to differ.

    '
  invariant_exploited: 'The ratio of marginal willingness-to-pay (or marginal trade-off rates) between
    two alternatives is a function of parameter differences divided by parameter differences, which cancels
    any common scale factor; thus marginal quantities are invariant to uniform rescaling of error variance,
    while total quantities are not.

    '
  cost_paid: 'Requires a larger sample than a single-arm design (two independent arms must each reach
    sufficient size for power); requires a more complex model class (HEV/MNP/RPL) than standard MNL, increasing
    estimation complexity; the RPL test jointly tests taste and scale equality, so a rejection cannot
    isolate which component differs without additional decomposition.

    '
  preconditions:
  - Two treatment arms must share an identical choice/task architecture so that only the binding-constraint
    dimension varies
  - The structural model must permit alternative-specific and treatment-specific scale parameters (relaxing
    IIA or equivalent)
  - Demographic/covariate equivalence across arms must be confirmed (non-rejection of mean-equality tests)
  - The outside option (e.g., "None") must carry a meaningful opportunity cost in the binding-constraint
    arm for scale separation to be identified
  failure_modes:
  - Within-subject contamination where exposure to one treatment arm alters behavior in the other, destroying
    the independence assumption
  - Public-goods or no-real-substitute contexts where the outside option has no real cost in the hypothetical
    arm, collapsing the scale-separation identification
  - Insufficient sample size in either arm leading to low power for detecting small but meaningful marginal
    differences
  - RPL model rejection that cannot be decomposed into taste versus scale components without supplementary
    HEV/MNP estimation
sources:
- id: W2145277461
  title: Are Choice Experiments Incentive Compatible? A Test with Quality Differentiated Beef Steaks
  url: https://doi.org/10.1111/j.0092-5853.2004.00592.x
solves:
- P-are-choice-experiments-incentive-compatible-a-test-with-
uses:
- nested-likelihood-ratio-model-selection
breaks_obstacle:
- localized-study-blindness-to-global-distribution
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 67416b11467d
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 64.21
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Hypothetical choice experiments systematically overestimate total willingness-to-pay (by roughly 1.2×) but yield statistically indistinguishable *marginal* willingness-to-pay for quality attribute changes compared to real-payment settings, meaning CEs are incentive-compatible for relative valuations even when they overstate absolute valuations [s:014].
- **The Trick:** The authors ran a between-subject experiment with identical choice sets—randomly assigning one group to real binding payment and the other to hypothetical instructions—then estimated scale-adjusted discrete choice models (HEV, MNP, RPL) to separate taste differences from error-variance differences across treatments [s:003][s:005].
- **Counterfactual:** Without the between-subject real-payment arm, there would be no empirical benchmark against which to test whether hypothetical CE responses reflect true preferences or merely cheap-talk inflation, leaving the entire stated-preference valuation literature uncalibrated [s:002].

## 1. What Was the Problem?

Choice experiments (CEs) and conjoint analysis are widely used by economists to estimate values for nonmarket goods, food quality trade-offs, and novel product demand, yet their incentive compatibility had never been rigorously tested [s:001]. The core concern is **hypothetical bias**: when subjects face no real financial consequences, they may behave inconsistently, overstate willingness-to-pay, or exhibit fatigue and learning effects that distort preference estimates [s:002]. Prior work flagged issues like subject fatigue, CE complexity affecting consistency, and the possibility that respondents behave differently when they don't have to "back up their choices with real commitments" [s:002]. The specific gap was whether marginal WTP for quality attributes—precisely the kind of relative valuation CEs are designed to measure—remains valid under hypothetical conditions, or whether the entire method is unreliable without real stakes [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was **identification**: cleanly separating hypothetical bias from genuine preference differences requires comparing the same choice architecture under real versus hypothetical payment, but within-subject designs contaminate results because participation in one treatment alters behavior in the other [s:003]. Between-subject designs avoid contamination but introduce the challenge of ensuring sample equivalence and accounting for scale (error-variance) differences between treatments [s:003][s:005]. Furthermore, the standard multinomial logit (MNL) model's independence-of-irrelevant-alternatives (IIA) assumption could mask treatment differences if error variances differ across alternatives and treatments [s:005]. Without models that permit alternative-specific and treatment-specific scale parameters—like the Heteroscedastic Extreme Value (HEV), Multinomial Probit (MNP), or Random Parameters Logit (RPL)—researchers could not distinguish whether parameter differences across treatments reflect true preference shifts or merely different noise levels [s:005][s:006].

## 3. What Solution Worked

The authors designed a between-subject experiment: 67 nonhypothetical and 37 hypothetical participants each faced 17 choice scenarios involving quality-differentiated beef ribeye steaks (Generic, Guaranteed Tender, Natural, USDA Choice, Certified Angus Beef, plus "None") at varying prices [s:003][s:008]. Nonhypothetical subjects actually purchased their chosen steak; hypothetical subjects were instructed to behave as if choices were binding [s:004]. They estimated MNL, HEV, MNP, and RPL models, using scale parameters to control for variance differences across treatments [s:005][s:006]. The HEV model permitted alternative-specific scale estimation, relaxing IIA; the MNP allowed full error covariance estimation; and the RPL captured taste heterogeneity [s:006]. The key finding: total WTP was about 1.2× higher in the hypothetical setting, but marginal WTP for quality changes was generally not statistically different across treatments [s:013][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Between-subject design with demographic validation:** Random digit dialing recruited subjects; null hypothesis of demographic equality across treatments could not be rejected for any variable (gender, age, education, student status, income) [s:008].
2. **Identical 17-scenario CE instrument:** Each scenario presented five quality-differentiated steak alternatives plus "None" at specific prices; nonhypothetical subjects actually paid and received their chosen steak [s:003][s:004].
3. **Scale-adjusted model estimation:** The HEV model estimated alternative-specific scale parameters; the ratio of nonhypothetical to hypothetical scale parameters ranged from 0.47 (for "None") to 1.26 (for Natural), confirming differential error variance across treatments [s:012].
4. **WTP decomposition:** Total WTP (alternative-specific constant divided by price coefficient) was higher in hypothetical settings, but marginal WTP for attribute changes—calculated as price differences invoking indifference between two steak alternatives—was generally not statistically different [s:007][s:013].
5. **Consistency check via WARP:** Only 0.05% of nonhypothetical and 0.06% of hypothetical responses violated the Weak Axiom of Revealed Preference, confirming both groups behaved consistently with utility maximization [s:014].

## 5. Concrete Walkthrough / Core Equation

The core WTP identity from the paper is: **Total WTP for alternative *j* versus "None" = −α_j / β_price**, where α_j is the alternative-specific constant and β_price is the own-price coefficient [s:007]. Marginal WTP for exchanging steak *k* for steak *j* equals (α_j − α_k) / (β_j − β_k) [s:007]. Below is a deterministic check using the MNL joint-model estimates from Table 3 [s:010].

```python
# [d:toy_check]
import numpy as np

# Joint MNL estimates from Table 3 [s:010]
# Alternative-specific constants (relative to "None" = 0)
asc = {"GEN": 4.27, "GT": 9.29, "NAT": 7.39, "CHO": 10.81, "CAB": 10.69}

# Own-price coefficients (all negative by economic theory)
price = {"GEN": -1.06, "GT": -1.46, "NAT": -1.28, "CHO": -1.59, "CAB": -1.56}

# Total WTP for alternative j vs "None" = -alpha_j / beta_j  [s:007]
wtp_choice_total = -asc["CHO"] / price["CHO"]
assert abs(wtp_choice_total - 10.81 / 1.59) < 1e-10, "Total WTP formula failed"

# Marginal WTP: price difference to exchange Generic for USDA Choice
# Indifference: alpha_CHO + beta_CHO * P_CHO = alpha_GEN + beta_GEN * P_GEN
# => P_CHO - P_GEN = (alpha_GEN - alpha_CHO) / (beta_CHO - beta_GEN)
# This is the extra amount consumers pay for CHO over GEN
marg_wtp_gen_to_choice = (asc["GEN"] - asc["CHO"]) / (price["CHO"] - price["GEN"])
# = (4.27 - 10.81) / (-1.59 - (-1.06)) = (-6.54) / (-0.53) = 12.34
assert abs(marg_wtp_gen_to_choice - 6.54 / 0.53) < 1e-10, "Marginal WTP formula failed"

# Higher-quality steak should command a higher marginal WTP (positive)
assert marg_wtp_gen_to_choice > 0, "Marginal WTP for higher quality should be positive"

# Verify total WTP ordering: higher quality → higher total WTP
wtp_gen_total = -asc["GEN"] / price["GEN"]
assert wtp_choice_total > wtp_gen_total, "Higher quality should have higher total WTP"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The study's internal validity rests on demographic equivalence (confirmed by non-rejection of mean equality tests) and behavioral consistency (WARP violations below 0.06% in both treatments) [s:008][s:014]. The scale-adjustment approach works because the HEV model explicitly estimates alternative-specific error variances, preventing spurious parameter differences from being attributed to taste shifts [s:006][s:012]. However, the RPL test is weaker: it jointly tests equality of taste parameters *and* scale, so a rejection cannot isolate which component differs [s:007]. The finding that marginal WTP is incentive-compatible may not generalize beyond private goods with real market substitutes—public goods with no purchase alternative face stronger hypothetical bias because the "None" option carries no real opportunity cost in hypothetical settings [s:002]. Additionally, the sample size (67 nonhypothetical, 37 hypothetical) limits statistical power for detecting small marginal WTP differences, and the single-product context (beef steaks) may not extend to complex multi-attribute environmental goods [s:008].
