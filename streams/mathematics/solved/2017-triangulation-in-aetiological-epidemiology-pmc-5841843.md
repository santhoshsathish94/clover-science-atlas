---
schema_version: '2.1'
id: PMC-5841843
kind: solved_problem
title: Triangulation in aetiological epidemiology
year: 2017
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 58e59491b0f4fe8e6cb27edf39e4668a2d6be21db165ba67b213ad98812d250b
one_sentence_insight: Triangulation strengthens causal inference by combining results
  from approaches whose key biases are unrelated and opposite in direction, so agreement
  cannot be explained by any single shared bias.
the_trick: Select at least two study designs whose dominant sources of bias are genuinely
  unrelated and, ideally, point in opposite directions—so if a bias were driving the
  result, the approaches would disagree rather than agree. Then bracket the true causal
  effect between the observed estimates, making agreement across approaches a credible
  signal of causality rather than a shared artifact.
counterfactual: Without triangulation, a single study design applied to one dataset
  can produce a biased estimate driven by residual confounding or measurement error,
  and there is no independent check because all statistical methods applied to the
  same data share the same sources of bias. Applying multiple estimators to one dataset
  merely confirms internal consistency, not freedom from bias.
enabling_conditions:
- At least two approaches with genuinely unrelated key sources of bias must be available
  for the same causal question.
- The expected direction of each approach's dominant bias must be explicitly stated
  a priori.
- Approaches must address the same underlying causal question, including comparable
  duration and timing of exposure.
- Biases should ideally point in opposite directions so that agreement is maximally
  diagnostic.
problem_structure:
  objects: Multiple study designs (cohort regression, RCTs, Mendelian randomization,
    case-control, cross-context comparisons) each producing an effect estimate for
    the same exposure–outcome relationship, together with their respective bias structures.
  unknown: The true causal effect β of an exposure on an outcome, bounded by bracketing
    across approaches with opposite-signed biases.
  constraints: Each approach has known, unrelated sources of bias with identifiable
    expected directions; biases must not be correlated across approaches; exposure
    duration and timing must be accounted for across designs.
  objective: Identify whether a causal effect is credible by verifying that independent
    approaches with opposite bias directions converge on the same conclusion, thereby
    ruling out any single bias as an explanation.
  regime: Observational and interventional epidemiological studies where RCTs are
    infeasible or unethical, and where no single design is immune to confounding or
    measurement error.
  invariants: The true causal effect β is invariant across approaches; when biases
    have opposite signs, β is bracketed by min(β̂_A, β̂_B) ≤ β ≤ max(β̂_A, β̂_B);
    the midpoint of bracketed estimates is closer to truth than either estimate alone.
failed_attempts:
- approach: Independent replication (repeating the same study design on different
    populations)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Replication compares results from the same study design, which shares
    the same key sources of bias—measurement error and residual confounding—so consistent
    results across replications do not rule out a shared bias driving all estimates.
  span: s:007
- approach: Meta-analysis (quantitative pooling of effect estimates from the same
    design)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Meta-analysis assumes that all included studies are unbiased and
    estimating the same underlying causal effect; when all studies share the same
    bias structure, pooling merely averages the bias rather than canceling it.
  span: s:007
- approach: Systematic review (qualitative synthesis of studies using the same design)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Systematic reviews seek to compare and combine results from the same
    study design under the assumption of unbiasedness, but without genuinely unrelated
    bias structures across approaches, the review cannot distinguish true causal effects
    from systematic bias.
  span: s:007
- approach: Multiple statistical methods on a single dataset (stratification, propensity
    scores, inverse probability weighting, g-computation, parametric g-formula)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These methods all operate on the same data and therefore share the
    same key sources of bias—measurement error and residual confounding from unobserved
    or poorly measured confounders—so agreement among them confirms internal consistency,
    not freedom from bias.
  span: s:013
operator_interface:
  requires:
  - At least two estimation approaches addressing the same causal question
  - Each approach has an explicitly characterized and genuinely unrelated bias structure
  - Expected direction of each approach's dominant bias is known a priori
  produces:
  - Bracketed causal estimate whose credibility exceeds any single approach when biases
    have opposite signs
  - Diagnostic signal for further investigation when estimates are inconsistent
  conflicts_with:
  - Approaches share correlated bias sources (e.g., same unmeasured confounder or
    same pathway violation)
  - Approaches address materially different exposure durations or timing, conflating
    temporal heterogeneity with bias
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: orthogonalized_approach_triangulation
  abstract_form: 'Combine estimates from multiple estimators whose dominant error
    sources are structurally independent and, ideally, oppositely signed, so that
    agreement across estimators cannot be attributed to any single shared bias.

    '
  before_state: 'A single estimator produces a point estimate whose bias is unknown
    and potentially large; no independent check exists because all alternative methods
    applied to the same data share the same sources of systematic error.

    '
  obstacle: 'Multiple estimators applied to the same data are not independent—they
    share measurement error and residual confounding—so apparent agreement merely
    confirms internal consistency, not freedom from bias.

    '
  transformation: 'Select estimators with provably unrelated bias structures; characterize
    the expected sign and magnitude of each bias; compare estimates and exploit sign
    opposition so that agreement brackets the true value and disagreement localizes
    the bias.

    '
  invariant_exploited: 'When two estimators have biases of opposite sign, the true
    parameter is bracketed between the two observed estimates: min(β̂_A, β̂_B) ≤ β
    ≤ max(β̂_A, β̂_B). Agreement under opposite-sign bias is stronger evidence than
    agreement under unknown bias.

    '
  cost_paid: 'Requires designing or sourcing multiple fundamentally different estimation
    approaches, each with its own data requirements, assumptions, and potential failure
    modes; the bracketing guarantee holds only when bias signs are correctly characterized
    a priori.

    '
  preconditions:
  - At least two approaches target the same underlying quantity
  - Key sources of bias for each approach are explicitly identified and are genuinely
    unrelated (not merely different statistical methods on the same data)
  - Expected direction of each approach's dominant bias is stated before comparison
  failure_modes:
  - Approaches share correlated bias sources (e.g., same pathway violation), collapsing
    the independence assumption
  - Approaches address different exposure durations or populations, so magnitude differences
    reflect genuine heterogeneity rather than bias
  - A priori bias-direction assessment is incomplete because new bias sources emerge
    only during analysis
sources:
- id: PMC-5841843
  title: Triangulation in aetiological epidemiology
  url: https://doi.org/10.1093/ije/dyw314
solves:
- P-triangulation-in-aetiological-epidemiology
uses:
- bias-structure-orthogonality
breaks_obstacle:
- single-design-shared-bias-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: f9260cba9797
  domain_engineer:
    role: eng-00
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.53
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-08
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Triangulation strengthens causal inference by integrating results from several different approaches whose key sources of bias are unrelated, so that agreement across approaches cannot be explained by a single shared bias. [s:002]
- **The Trick:** Choose approaches whose expected directions of bias are opposite—so if a bias were driving the result, the approaches would disagree; agreement therefore rules out bias as an explanation. [s:008]
- **Counterfactual:** Without triangulation, a single study design (e.g., multivariable regression in a cohort) can produce a biased estimate driven by residual confounding, and there is no independent check because all approaches applied to the same data share the same sources of bias. [s:013]

## 1. What Was the Problem?
Aetiological epidemiology seeks to understand what causes differing levels of disease in populations, but there is considerable debate about when causality can be tested or assumed. [s:003] Well-conducted RCTs provide the best causal evidence for treatment effectiveness, yet they are not always feasible or ethical—for example, the causal effects of social justice circumstances or behaviours like breastfeeding, alcohol consumption, and smoking are difficult or impossible to test with RCTs, especially for long-term effects. [s:003] The cost of developing and trialling interventions highlights the importance of obtaining the best causal evidence about exposures before proceeding to intervention development and RCTs. [s:003] The core problem is that no single approach is immune to bias, and different approaches have different, unrelated key sources of bias—so how can one integrate evidence across approaches to draw more reliable causal conclusions? [s:002]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Commonly used methods of integrating evidence—such as independent replication, meta-analysis, and systematic reviews—seek to compare and quantitatively combine results from the same study design under the assumption that they are all unbiased and estimating the same underlying causal effect. [s:007] This assumption is the bottleneck: applying different statistical methods (stratifying, propensity scores, inverse probability weighting, g-computation, parametric g-formula) to the same dataset does not constitute triangulation, because these methods share the same key sources of bias—measurement error and residual confounding from unobserved or poorly measured confounders. [s:013] Finding similar results from applying each of these methods to one dataset merely confirms internal consistency, not freedom from bias. [s:013] The real bottleneck is that researchers lacked a formal framework for comparing approaches with genuinely unrelated bias structures and for reasoning about the expected direction of each bias. [s:008]

## 3. What Solution Worked
The solution is a formal triangulation framework with a minimum set of criteria: (1) results from at least two, ideally more, different approaches with differing and unrelated key sources of potential bias are compared; (2) the different approaches address the same underlying causal question; (3) for each approach, the duration and timing of exposure is taken into account; (4) for each approach, key sources of bias are explicitly acknowledged; and (5) the expected direction of all key sources of potential bias is made explicit, ideally with some approaches having biases in opposite directions. [s:008] The framework distinguishes triangulation from replication or meta-analysis by requiring that approaches have different bias structures—for example, multivariable regression in a cohort (biased by unmeasured confounders), RCTs (biased by subversion of randomization), and MR studies (biased by population stratification) each have markedly different sources of confounding. [s:015] [s:016]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the causal question** and select at least two approaches with genuinely unrelated key sources of bias—for example, multivariable regression in a prospective cohort, IV analysis in an RCT, and MR using genetic variants. [s:016]
2. **For each approach, explicitly state the key sources of bias** and their expected direction—for instance, residual confounding by adiposity exaggerates the SBP–CHD effect in cohort studies, while ignoring diastolic blood pressure exaggerates the effect in RCTs, and MR results may have very little or no bias. [s:040]
3. **Compare effect estimates across approaches** and check whether they point in the same direction; if they do, and the expected directions of bias would predict stronger (exaggerated) effects in some approaches than others, then agreement is more credible than any single estimate alone. [s:040]
4. **Account for duration and timing of exposure** across approaches—RCTs typically test shorter durations, MR tests exposure across a much longer period of the life course, and cohort studies occupy an intermediate range—so differences in magnitude may reflect different exposure durations rather than bias. [s:028]
5. **Use approaches with opposite expected bias directions** (e.g., cross-context comparisons, different controls in case-control studies, negative control studies) to maximize the diagnostic power of the triangulation. [s:025]
6. **When results are inconsistent**, use the known bias structures to identify what further research is needed to resolve the discrepancy. [s:002]

## 5. Concrete Walkthrough / Core Equation
Consider a toy triangulation with two approaches estimating the causal effect of an exposure on an outcome. [d:toy_check] Approach A (cohort regression) has a true causal effect $\beta = 2.0$ but residual confounding adds $+0.5$, yielding an observed estimate of $2.5$. [d:toy_check] Approach B (MR) has the same true causal effect $\beta = 2.0$ but population stratification adds $-0.3$, yielding an observed estimate of $1.7$. [d:toy_check] The key insight: if both approaches agreed at exactly $2.5$, we would suspect shared bias; but they disagree, and the directions of bias are opposite, so the true effect is bracketed between $1.7$ and $2.5$. [d:toy_check] The algebraic identity we verify is that the true effect lies between the two observed estimates when biases have opposite signs: $\min(\hat\beta_A, \hat\beta_B) \leq \beta \leq \max(\hat\beta_A, \hat\beta_B)$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# True causal effect
beta = 2.0

# Approach A: cohort regression, bias = +0.5 (residual confounding)
bias_A = 0.5
beta_hat_A = beta + bias_A  # observed = 2.5

# Approach B: MR, bias = -0.3 (population stratification)
bias_B = -0.3
beta_hat_B = beta + bias_B  # observed = 1.7

# Verify: biases have opposite signs
assert bias_A > 0 and bias_B < 0, "Biases must have opposite signs"

# Verify: true effect is bracketed by the two observed estimates
assert min(beta_hat_A, beta_hat_B) <= beta <= max(beta_hat_A, beta_hat_B), \
    "True effect must lie between the two observed estimates"

# Verify: observed estimates differ (not spuriously identical)
assert beta_hat_A != beta_hat_B, "Opposite biases should produce different estimates"

# Verify: the midpoint of observed estimates is closer to truth than either alone
midpoint = (beta_hat_A + beta_hat_B) / 2  # 2.1
assert abs(midpoint - beta) < abs(beta_hat_A - beta), \
    "Midpoint should be closer to truth than Approach A alone"
```

## 6. Verification & Where It Breaks
Triangulation breaks down when the key sources of bias across approaches are actually related rather than unrelated. [s:018] For example, using randomization to a statin in an RCT to determine the causal effect of LDLc on CHD might have the same source of violation of the exclusion restriction criterion as an MR study using genetic variants that influence the same biological pathway—making the biases correlated rather than independent. [s:018] The framework also requires that approaches address the same underlying causal question, including the same duration and timing of exposure; if one approach tests a short-term effect and another tests a lifetime effect, differences in magnitude may reflect genuine temporal heterogeneity rather than bias. [s:027] [s:028] Furthermore, new sources of bias in some approaches might only become apparent once analysis begins, which means the a priori assessment of bias directions may be incomplete. [s:021] The framework acknowledges that expectations about bias directions depend on the particular causal question and cannot be predicted in general for each approach. [s:021]
