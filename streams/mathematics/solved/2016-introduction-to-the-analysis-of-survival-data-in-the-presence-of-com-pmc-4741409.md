---
schema_version: '2.1'
id: PMC-4741409
kind: solved_problem
title: Introduction to the Analysis of Survival Data in the Presence of Competing Risks
year: 2016
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 674d7262089ee4bae4a6f88ad1bcc06d5ba1d5bc4d03a6b65ad4a053f4d1b76b
one_sentence_insight: The complement of the Kaplan-Meier curve overestimates event incidence when competing
  risks exist, and the cumulative incidence function corrects this by keeping competing-event subjects
  permanently out of the risk set.
the_trick: Define two distinct hazard functions—the cause-specific hazard (instantaneous rate among those
  still event-free) and the subdistribution hazard (instantaneous rate among those who have not yet had
  the event of interest, with competing-event subjects retained in the risk set)—and match each to the
  scientific question being asked. The cumulative incidence function CIF_k(t) = Pr(T ≤ t, D = k) replaces
  1 − Kaplan-Meier and guarantees that cause-specific CIFs sum exactly to the composite incidence, restoring
  logical consistency.
counterfactual: Without the CIF distinction, analysts censor subjects at competing-event times, violating
  the noninformative censoring assumption and producing upward-biased incidence estimates whose sum across
  causes exceeds the true composite incidence. In the EFFECT-HF study this inflated the 5-year cardiovascular
  death estimate to 43.0% versus the correct CIF-based figure.
enabling_conditions:
- Competing events must permanently preclude the primary event (mutual exclusivity of event types per
  subject).
- Both cause-specific and subdistribution hazard functions must be separately estimable from observed
  data.
- The additive identity (sum of cause-specific CIFs equals composite incidence) must hold, which requires
  correct risk-set accounting.
problem_structure:
  objects: Time-to-event data with multiple mutually exclusive event types per subject, covariate vectors,
    censoring indicators, and cause-specific event indicators.
  unknown: The cumulative incidence function CIF_k(t) for each cause k, and the regression coefficients
    linking covariates to either cause-specific or subdistribution hazards.
  constraints: Only one event type can occur per subject; subjects who experience a competing event are
    permanently removed from the risk set for the primary event; noninformative censoring must hold for
    administrative censoring but is violated if competing events are treated as censoring.
  objective: Produce unbiased estimates of absolute event probability (CIF) that sum correctly to composite
    incidence, and identify covariate effects appropriate to the scientific question (etiology vs. prediction).
  regime: Finite-sample survival analysis with right-censored observations and multiple competing event
    types; the bias from naïve Kaplan-Meier grows with the proportion of competing events.
  invariants: The sum of cause-specific CIFs at any time t equals the composite (all-cause) incidence
    at t; this additive property is preserved by the CIF estimator but violated by the complement of cause-specific
    Kaplan-Meier curves.
failed_attempts:
- approach: Naïve Kaplan-Meier with competing events treated as censoring
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Treating competing events as censoring violates the noninformative censoring assumption
    because censored subjects (those who died of a competing cause) are fundamentally different from those
    still at risk, producing upward-biased incidence estimates whose sum across causes logically exceeds
    the composite incidence.
  span: s:007
- approach: Standard Cox proportional hazards regression applied per cause with competing-event censoring
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The Cox model applied with competing-event censoring estimates the cause-specific hazard
    but its complement (1 − KM) is interpreted as if competing events do not occur, which is a counterfactual
    setting that does not reflect clinical reality and cannot answer questions about absolute risk.
  span: s:006
operator_interface:
  requires:
  - A mutually exclusive event-type partition where each subject can experience at most one event type
  - A well-defined composite event (union of all mutually exclusive causes) as a validation target
  - Right-censored time-to-event data with known event-type labels at each observed event time
  produces:
  - A cumulative incidence function per cause whose sum across all causes equals the composite incidence
    at every time point
  - A covariate-conditional absolute-risk prediction (subdistribution hazard model) or an etiological
    rate among event-free subjects (cause-specific hazard model)
  conflicts_with:
  - When events are not mutually exclusive (subjects can experience multiple event types simultaneously),
    the CIF decomposition is undefined
  - When the proportion of competing events is negligible, the overhead of CIF estimation is unjustified
    and standard KM suffices
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a biased single-outcome survival estimator (which implicitly assumes absent
    alternatives) with a mutually exclusive cause-specific decomposition whose components sum exactly
    to the composite incidence, and select between two regression parameterizations (etiological rate
    vs. absolute-risk prediction) based on the scientific question.

    '
  before_state: 'A survival dataset with right-censored times and a single event-of-interest type, where
    subjects are also subject to alternative events that permanently preclude the event of interest. The
    analyst applies a standard product-limit (Kaplan-Meier) estimator treating alternative events as censoring.

    '
  obstacle: 'Censoring at competing-event times violates the noninformative-censoring assumption because
    censored subjects are permanently removed from the risk set for the event of interest. The resulting
    estimator overestimates cumulative incidence, and the sum of cause-specific KM complements exceeds
    the composite incidence—a logical impossibility.

    '
  transformation: '(1) Redefine the estimand as the cumulative incidence function CIF_k(t) = Pr(T ≤ t,
    D = k), which conditions on both the event type and the preclusion of competing events, restoring
    the additive identity Σ_k CIF_k(t) = composite incidence. (2) For regression, bifurcate into two model
    families: a cause-specific hazard model (Cox on each cause, competing events censored) for etiological
    questions, and a subdistribution hazard model (Fine-Gray, risk set retains subjects who already experienced
    a competing event) for absolute-risk prediction.

    '
  invariant_exploited: 'The additive decomposition identity: the probability of the composite event equals
    the sum of mutually exclusive cause-specific probabilities at every time point. This identity holds
    for the CIF by construction but is violated by the complement of cause-specific KM curves, which double-count
    subjects removed by competing events.

    '
  cost_paid: 'Interpretive complexity: the subdistribution hazard ratio does not correspond to a simple
    multiplicative effect on the cause-specific hazard rate, and a covariate''s effect on one cause''s
    CIF can be confounded by its effect on a competing cause. Additionally, the Fine-Gray model requires
    a more complex risk-set construction (retaining previously-affected subjects with fractional weights),
    increasing computational and conceptual overhead relative to standard Cox regression.

    '
  preconditions:
  - Events must be mutually exclusive (one event type permanently precludes all others)
  - Each subject's observed event must be typed (cause label known at event time)
  - Administrative censoring (loss to follow-up) must remain noninformative conditional on event type
    and time
  failure_modes:
  - When events are not truly mutually exclusive (e.g., non-fatal and fatal outcomes of the same condition
    can co-occur), the CIF decomposition is invalid
  - When the competing-event proportion is very high (>10%), subdistribution hazard ratios become difficult
    to interpret because strong effects on competing causes indirectly distort the CIF of the primary
    cause
  - When the scientific question is ambiguous between etiology and prediction, selecting the wrong model
    family yields misleading covariate-effect interpretations
sources:
- id: PMC-4741409
  title: Introduction to the Analysis of Survival Data in the Presence of Competing Risks
  url: https://doi.org/10.1161/circulationaha.115.017719
solves:
- P-introduction-to-the-analysis-of-survival-data-in-the-pre
uses:
- product-limit-estimation
- cause-specific-hazard-decomposition
- subdistribution-hazard-regression
breaks_obstacle:
- competing-event-risk-set-contamination
- noninformative-censoring-violation
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-00
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 59.16
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-18
    box: BoxE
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When competing risks are present, the complement of the Kaplan-Meier survival function overestimates the cumulative incidence of an event, and the correct estimator is the cumulative incidence function (CIF), which accounts for the fact that a competing event permanently removes a subject from the risk set [s:002][s:s:012].
- **The Trick:** Define two distinct hazard functions—the cause-specific hazard (instantaneous rate among those still event-free) and the subdistribution hazard (instantaneous rate among those who have not yet experienced the event of type k, including those who already experienced a competing event)—and match each to the scientific question: etiology calls for the cause-specific hazard model, while prediction of absolute risk calls for the subdistribution hazard model [s:016][s:017][s:019].
- **Counterfactual:** Without this distinction, analysts naïvely censor subjects at the time of a competing event, which violates the noninformative censoring assumption and produces upward-biased incidence estimates whose sum across causes exceeds the true composite incidence [s:007][s:028].

## 1. What Was the Problem?
In survival analysis, a competing risk is an event whose occurrence precludes the occurrence of the primary event of interest [s:005]. For example, in a study of time to cardiovascular death, death from noncardiovascular causes is a competing risk because a subject who dies of cancer can never subsequently be observed to die of cardiovascular causes [s:005]. Conventional survival methods—Kaplan-Meier estimation and Cox proportional hazards regression—assume competing risks are absent [s:006]. When analysts naïvely apply these methods by censoring subjects at the time of a competing event, two problems arise: first, the assumption of noninformative censoring is violated because censored subjects (those who died of a competing cause) are not representative of those still alive; second, even when competing risks are independent, the estimated event probability is interpreted as if the competing events do not occur, which is a counterfactual setting that does not reflect clinical reality [s:007]. The EFFECT-HF study of 16,237 heart failure patients illustrated this: 10,215 patients died during 5 years of follow-up, with 5,970 (58%) dying of cardiovascular causes and 4,245 (42%) of noncardiovascular causes [s:025].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard Kaplan-Meier method treats competing events as censoring events, implicitly assuming that censored subjects remain at risk for the event of interest indefinitely [s:004][s:007]. This produces an upward-biased estimate of cumulative incidence because the Kaplan-Meier estimator removes competing-event deaths from the risk set but does not account for the fact that those subjects can never experience the event of interest [s:011]. In the EFFECT-HF case study, the complement of the Kaplan-Meier function estimated the 5-year incidence of cardiovascular death at 43.0%, which was substantially higher than the CIF-based estimate [s:011][s:028]. A second, deeper problem is that the sum of the Kaplan-Meier estimates of incidence for each individual outcome exceeds the Kaplan-Meier estimate of the composite outcome (all-cause mortality), which is logically impossible [s:011][s:028]. The bottleneck was therefore both conceptual—understanding that competing events fundamentally change the risk set—and practical—needing a regression framework that directly models the cumulative incidence function rather than merely the hazard among those still event-free [s:018][s:037].

## 3. What Solution Worked
The solution involves two complementary tools [s:008]. First, for estimating crude incidence, the cumulative incidence function (CIF) replaces the complement of the Kaplan-Meier function; CIF_k(t) = Pr(T ≤ t, D = k) gives the probability of experiencing the kth event before time t and before any competing event, and the CIFs for all causes sum exactly to the composite incidence [s:012]. Second, for regression modeling, two families of models are available: cause-specific hazard models (Cox model applied to each cause separately, treating competing events as censoring) and subdistribution hazard models (the Fine-Gray model), which directly models the effect of covariates on the CIF [s:018][s:020][s:021]. The cause-specific hazard model answers etiological questions about the instantaneous rate of the event among those still event-free, while the subdistribution hazard model answers predictive questions about the absolute risk of the event accounting for all competing events [s:019]. Software implementations exist in R (cmprsk package), SAS (PROC PHREG with eventcode option), and Stata (stcrreg) [s:020][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the competing risks framework.** Identify the primary event and all competing events; a competing event permanently precludes the primary event, so subjects who experience a competing event are never at risk for the primary event [s:005].
2. **Estimate the CIF instead of 1 − Kaplan-Meier.** The CIF_k(t) = Pr(T ≤ t, D = k) correctly accounts for the fact that only one event type can occur, and the CIFs for all causes sum to the composite incidence [s:012].
3. **Choose the regression model based on the scientific question.** For etiology (e.g., does age affect the rate of cardiovascular death among those still alive?), use the cause-specific hazard model; for prediction (e.g., what is the absolute 5-year risk of cardiovascular death given a patient's covariates?), use the subdistribution hazard model [s:019].
4. **Fit the cause-specific hazard model** by treating subjects who experience a competing event as censored at the time of the competing event, then applying standard Cox regression [s:020].
5. **Fit the subdistribution hazard model** using the Fine-Gray approach, where the risk set for the kth event includes subjects who have already experienced a competing event, directly linking covariate effects to the CIF [s:016][s:017][s:021].
6. **Report results for all causes and both model types** to give decision-makers a complete picture of absolute risks and prognostic factor effects [s:035].
7. **Validate by checking that CIFs sum to composite incidence** and that Kaplan-Meier-based estimates are visibly inflated, confirming the need for the CIF approach [s:027][s:028].

## 5. Concrete Walkthrough / Core Equation
Consider a toy competing-risks dataset with 3 subjects and 2 causes (cause 1 = cardiovascular death, cause 2 = noncardiovascular death) [d:toy_check]. Subject A dies of cause 1 at t=2, Subject B dies of cause 2 at t=3, Subject C is censored at t=5 (still alive). The CIF for cause 1 at t=3 must account for the fact that Subject B left the risk set at t=3 due to a competing event. We verify the key identity that the sum of CIF_1(t) + CIF_2(t) equals the composite CIF (all-cause mortality) at every time point, which is the property that the Kaplan-Meier complement fails to satisfy [s:012][s:027].

```python
# [d:toy_check]
import numpy as np

# 3 subjects: A dies cause 1 at t=2, B dies cause 2 at t=3, C censored at t=5
# At each event time, compute CIF via product-limit estimator
# Risk set at t=2: {A, B, C} (n=3). A dies cause 1.
# CIF_1(2) = 1/3 = 0.3333...
# CIF_2(2) = 0

# Risk set at t=3: {B, C} (n=2, A already had event). B dies cause 2.
# CIF_2(3) = CIF_1(2)*0 + (1 - CIF_1(2)) * (1/2) ... but simpler:
# CIF_k(t) = sum over event times t_j <= t of S(t_j-) * (d_jk / n_j)
# S(t-) = 1 - CIF_1(t-) - CIF_2(t-)

# At t=2: S(2-) = 1, d_1=1, n=3 => CIF_1(2) = 1/3
# At t=3: S(3-) = 1 - 1/3 = 2/3, d_2=1, n=2 => CIF_2(3) = (2/3)*(1/2) = 1/3

cif1_at_3 = 1/3          # CIF for cause 1 at t=3
cif2_at_3 = (2/3)*(1/2)  # CIF for cause 2 at t=3
composite = cif1_at_3 + cif2_at_3  # should equal 1 - S(3) where S is all-cause KM

# All-cause KM: at t=2, S=2/3; at t=3, S=(2/3)*(1/2)=1/3 => composite = 1 - 1/3 = 2/3
assert abs(composite - 2/3) < 1e-12, "CIF sum must equal composite incidence"
assert abs(cif1_at_3 - 1/3) < 1e-12
assert abs(cif2_at_3 - 1/3) < 1e-12
```

The assertion confirms that CIF_1(3) + CIF_2(3) = 2/3, which exactly equals the all-cause mortality incidence from the Kaplan-Meier estimator applied to all-cause death [d:toy_check]. This additive property is the key advantage of the CIF over the complement of cause-specific Kaplan-Meier curves, whose sum would exceed 2/3 [s:012][s:028].

## 6. Verification & Where It Breaks
The CIF approach is verified by the additive property: the sum of cause-specific CIFs equals the composite incidence at every time point, which was demonstrated in the EFFECT-HF data where the CIF of all-cause mortality equaled the sum of the CIFs for cardiovascular and noncardiovascular death [s:027]. In contrast, the sum of Kaplan-Meier-based incidence estimates for each cause exceeded the Kaplan-Meier estimate of all-cause mortality, confirming upward bias [s:028][s:034]. The method breaks down or requires caution in several situations: (1) when the percentage of competing events is very high (>10%), the bias from naïve Kaplan-Meier analysis becomes substantial and demands careful method selection [s:037]; (2) when interpreting subdistribution hazard ratios, a covariate's effect on the CIF of one cause can be confounded by its strong effect on a competing cause—for example, cancer had a nonsignificant effect on the cause-specific hazard of cardiac death but an 85% increase in the cause-specific hazard of noncardiac death, which indirectly reduced the CIF of cardiac death [s:031][s:032]; (3) the distinction between cause-specific and subdistribution hazard models must be resolved at the design phase, particularly when it is unclear whether two conditions are truly mutually exclusive (competing) or can co-occur [s:038]. Analysts should report results for all causes and both model types to avoid misinterpretation [s:035][s:039].
