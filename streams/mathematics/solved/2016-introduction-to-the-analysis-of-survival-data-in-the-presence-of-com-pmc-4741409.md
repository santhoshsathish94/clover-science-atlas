---
schema_version: '2.1'
id: PMC-4741409
kind: solved_problem
title: Introduction to the Analysis of Survival Data in the Presence of Competing
  Risks
year: 2016
streams:
- mathematics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 674d7262089ee4bae4a6f88ad1bcc06d5ba1d5bc4d03a6b65ad4a053f4d1b76b
one_sentence_insight: The Kaplan-Meier complement overestimates cause-specific incidence
  under competing risks, while the cumulative incidence function correctly accounts
  for mutually exclusive events.
the_trick: Define the cumulative incidence function for cause k as CIF_k(t) = Pr(T
  ≤ t, D = k), which directly measures the probability of failing from cause k by
  time t while accounting for the fact that competing events permanently remove subjects
  from the risk set. This guarantees the additive identity that cause-specific CIFs
  sum exactly to the composite CIF, a property the Kaplan-Meier complement violates.
counterfactual: Without the CIF, analysts using the Kaplan-Meier complement would
  systematically overestimate every cause-specific incidence, and the sum of individual
  estimates would exceed the true composite incidence, leading to clinically misleading
  risk assessments.
enabling_conditions:
- Competing events are mutually exclusive so that occurrence of one precludes the
  others
- Cause-specific hazards are estimable from observed data treating competing events
  as censoring for etiological questions
- The subdistribution hazard (Fine-Gray) model provides a direct regression link to
  the CIF for prediction
problem_structure:
  objects: Time-to-event outcomes with multiple mutually exclusive event types (competing
    risks), covariate vectors, cause-specific hazard functions, and the cumulative
    incidence function mapping time to probability of cause-specific failure.
  unknown: The true cause-specific incidence probabilities (CIF) and the covariate
    effects on either the cause-specific hazard or the subdistribution hazard.
  constraints: Only one event type can occur per subject; subjects who experience
    a competing event are permanently removed from the risk set for the primary event;
    the noninformative censoring assumption is violated when competing events are
    naively treated as censoring.
  objective: Produce unbiased estimates of cause-specific incidence that satisfy the
    additive identity (sum of cause-specific CIFs equals composite CIF) and correctly
    attribute covariate effects for both etiological and predictive questions.
  regime: Finite-sample survival analysis with high competing-event prevalence (e.g.,
    63% mortality in the EFFECT-HF study over 5 years), where competing risks constitute
    a substantial fraction of outcomes.
  invariants: The additive identity CIF_1(t) + CIF_2(t) = 1 - S(t) holds at every
    time point t, where S(t) is the overall survival function; this identity is preserved
    by the CIF but violated by the Kaplan-Meier complement.
failed_attempts:
- approach: Kaplan-Meier estimator treating competing events as censoring
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Censoring subjects at competing events violates the noninformative
    censoring assumption because censored subjects are fundamentally different from
    those still at risk, and the resulting Kaplan-Meier complement overestimates each
    cause-specific incidence such that the sum of individual overestimates exceeds
    the true composite incidence.
  span: s:007
- approach: Cox proportional hazards model applied naively under competing risks
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The standard Cox model assumes that with sufficient follow-up the
    event of interest would eventually be observed for all subjects, which breaks
    down when a competing event permanently precludes the primary event; this led
    to grossly inflated risk classifications, as shown by Wolbers et al. where 18%
    were classified high-risk versus 8% under the Fine-Gray model.
  span: s:004
operator_interface:
  requires:
  - A set of mutually exclusive event types where occurrence of one precludes all
    others
  - A well-defined composite event whose incidence equals the sum of cause-specific
    incidences
  - Right-censored time-to-event data with identified event-type labels
  produces:
  - A cause-specific cumulative incidence function satisfying the additive identity
    sum_k CIF_k(t) = 1 - S(t)
  - Unbiased absolute-risk estimates that account for the preclusion structure of
    competing events
  - A subdistribution hazard regression whose covariate effects map directly to the
    CIF scale
  conflicts_with:
  - When competing events are negligible (<10% of outcomes) the added complexity yields
    negligible correction and may obscure simpler KM estimates
  - When event types are not truly mutually exclusive (co-occurrence possible) the
    CIF additive identity is violated by construction
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Replace a biased complement-of-product-limit estimator (which treats
    mutually exclusive outcomes as independent censoring events) with a cumulative-incidence
    decomposition that respects the preclusion structure, guaranteeing additivity
    of cause-specific quantities to the composite.

    '
  before_state: 'A survival analysis where multiple mutually exclusive event types
    exist but are analyzed by treating non-target events as censoring, yielding an
    estimator whose complement overestimates each cause-specific incidence and whose
    sum of individual complements exceeds the true composite incidence.

    '
  obstacle: 'The noninformative-censoring assumption is violated when a competing
    event permanently removes a subject from the risk set for the target event; naive
    censoring at competing-event times produces upwardly biased incidence estimates
    and a nonadditive decomposition (sum of individual estimates > composite).

    '
  transformation: 'Redefine the target quantity from 1 - S_KM(t) (which implicitly
    assumes the competing risk is removed) to CIF_k(t) = Pr(T <= t, D = k), which
    integrates the cause-specific hazard weighted by the all-cause survival function,
    thereby conditioning on the actual risk set that accounts for preclusion. Provide
    two complementary regression interfaces: cause-specific hazard (etiological) and
    subdistribution hazard (predictive), each answering a distinct question about
    the same data.

    '
  invariant_exploited: 'The additive identity sum_k CIF_k(t) = 1 - S(t) for all t,
    which holds because the events {T <= t, D = k} are mutually exclusive and exhaustive
    over k, making their probabilities sum to Pr(T <= t).

    '
  cost_paid: 'Requires estimation of cause-specific hazards for all competing events
    (not just the target), doubling or multiplying the modeling effort; subdistribution
    hazard models sacrifice a direct multiplicative-hazard interpretation in favor
    of CIF-scale linearity; interpretation of covariate effects differs qualitatively
    between the two model families, requiring careful reporting.

    '
  preconditions:
  - Events must be mutually exclusive (occurrence of one precludes all others)
  - The composite event space must be fully enumerated (all competing causes identified)
  - Censoring must be noninformative conditional on event type and time
  failure_modes:
  - If competing events are not truly mutually exclusive (e.g., comorbid conditions
    that co-occur), the additive identity is violated and CIF estimates are invalid
  - If the proportion of competing events is very small, the bias correction is negligible
    and the added model complexity may introduce estimation variance without meaningful
    improvement
  - Conflating cause-specific hazard ratios with subdistribution hazard ratios leads
    to qualitatively incorrect conclusions about covariate effects on absolute risk
sources:
- id: PMC-4741409
  title: Introduction to the Analysis of Survival Data in the Presence of Competing
    Risks
  url: https://doi.org/10.1161/circulationaha.115.017719
solves:
- P-introduction-to-the-analysis-of-survival-data-in-the-pre
uses:
- kaplan_meier_product_limit_estimator
- cause_specific_hazard_decomposition
breaks_obstacle:
- competing_event_censoring_bias
- nonadditive_complement_overestimation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d3d988e205f1
  domain_engineer:
    role: eng-00
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 61.34
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
experimental_model: mathematical_proof_or_derivation
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** When competing risks are present, the complement of the Kaplan-Meier survival function produces upwardly biased incidence estimates, and the correct estimator is the cumulative incidence function (CIF) which accounts for the fact that only one event type can occur [s:002].
- **The Trick:** Define the CIF for cause $k$ as $\text{CIF}_k(t) = \Pr(T \le t,\, D = k)$, which guarantees that the sum of cause-specific CIFs equals the CIF of the composite outcome, unlike the Kaplan-Meier complement whose sum exceeds the composite incidence [s:012].
- **Counterfactual:** Had analysts continued using the Kaplan-Meier complement, they would have systematically overestimated incidence for every cause-specific outcome and produced a sum of individual incidences exceeding the true composite incidence, leading to incorrect clinical conclusions [s:028].

## 1. What Was the Problem?

Competing risks are events whose occurrence precludes the occurrence of the primary event of interest, such as noncardiovascular death precluding cardiovascular death [s:005]. Conventional survival methods assume competing risks are absent and rely on the Kaplan-Meier estimator, which treats competing events as censoring events [s:007]. This censoring assumption is problematic because it may violate the assumption of noninformative censoring—subjects censored at a competing event cannot be represented by those who remain alive and event-free [s:007]. In the EFFECT-HF study of 16,237 heart failure patients, 10,215 (63%) died during 5 years of follow-up, with 5,970 (58%) dying of cardiovascular causes and 4,245 (42%) of noncardiovascular causes, making competing risks unavoidable [s:025]. The Kaplan-Meier complement estimated cardiovascular death incidence at 43.0% within 5 years, but this estimate was biased upward because it ignored the competing risk of noncardiovascular death [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard Kaplan-Meier method and Cox proportional hazards model assume that if the study were prolonged, eventually the event of interest would be observed for all subjects [s:004]. This assumption breaks down under competing risks because a subject who dies of cancer will never be observed to die of cardiovascular causes, regardless of follow-up duration [s:005]. Naively censoring subjects at the time of a competing event leads to two problems: first, it may violate noninformative censoring because censored subjects are fundamentally different from those still at risk [s:007]; second, even when competing events are independent, the estimated event probability is interpreted as occurring in a setting where the competing events do not occur, which is clinically meaningless [s:007]. The Kaplan-Meier complement overestimates incidence for each individual outcome, and the sum of these overestimates exceeds the true composite incidence [s:011]. Wolbers et al. demonstrated this concretely: the standard Cox model classified 18% of subjects as high risk for coronary heart disease, whereas the Fine-Gray model classified only 8%, a discrepancy attributed to increased competing mortality risk in the elderly population [s:036].

## 3. What Solution Worked

The solution comprises two complementary families of models [s:002]. For estimating crude incidence, the cumulative incidence function (CIF) replaces the Kaplan-Meier complement; CIF$_k(t) = \Pr(T \le t, D = k)$ accounts for competing events and satisfies the additive property that cause-specific CIFs sum to the composite CIF [s:012]. For regression modeling, two approaches are available: cause-specific hazard models and subdistribution hazard (Fine-Gray) models [s:018]. Cause-specific hazard models estimate the effect of covariates on the instantaneous rate of the $k$th event among subjects who are currently event-free, making them suited for etiological questions [s:019]. Subdistribution hazard models estimate the effect of covariates on the CIF directly, making them preferable for clinical prediction and prognosis [s:019]. In R, CIFs are estimated via `cuminc` in the `cmprsk` package, cause-specific hazards via `coxph` in the `survival` package, and subdistribution hazards via `crr` in `cmprsk` [s:020][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the competing risk structure.** Identify all mutually exclusive event types where occurrence of one precludes the others; in the EFFECT-HF study, cardiovascular death and noncardiovascular death are competing events because a subject who dies of one cannot subsequently die of the other [s:005].
2. **Estimate CIFs instead of Kaplan-Meier complements.** Compute $\text{CIF}_k(t) = \Pr(T \le t, D = k)$ for each cause; this guarantees that the sum of cause-specific CIFs equals the composite CIF, unlike the Kaplan-Meier complement whose sum exceeds the composite [s:012][s:027].
3. **Fit cause-specific hazard models for etiology.** Regress the cause-specific hazard on covariates using standard Cox methods, treating subjects experiencing a competing event as censored; this estimates the instantaneous rate of the $k$th event among those still event-free [s:016][s:020].
4. **Fit subdistribution hazard models for prediction.** Use the Fine-Gray model to regress the subdistribution hazard on covariates; this directly links covariate effects to the CIF and allows prediction of absolute risk [s:018][s:021].
5. **Interpret both model families together.** A variable may have qualitatively different effects on incidence versus cause-specific hazard; for example, cancer had a small nonsignificant effect on the cause-specific hazard of cardiac death but increased the cause-specific hazard of noncardiac death by 85%, explaining the apparent reduction in absolute cardiac death risk from cancer [s:031][s:030].
6. **Report all causes and both model types.** Presenting results for all causes and both hazard functions enables complete understanding of prognostic factor effects and absolute risks for clinical decision-making [s:035].

## 5. Concrete Walkthrough / Core Equation

We verify the key additive identity of the CIF framework: for two competing causes, the CIF of the composite outcome equals the sum of the cause-specific CIFs at any time $t$ [s:012]. We construct a small deterministic example with three time points and two causes, computing CIFs from cause-specific hazards and verifying the additive property [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two competing causes, three time points (deterministic discrete hazards)
# lambda_1(t) = cause-specific hazard for cause 1 at each interval
# lambda_2(t) = cause-specific hazard for cause 2 at each interval
lam1 = np.array([0.10, 0.05, 0.03])  # cause 1 hazards per interval
lam2 = np.array([0.08, 0.04, 0.02])  # cause 2 hazards per interval

# Survival from all causes: S(t) = prod_j (1 - lam1_j - lam2_j)
S = np.cumprod(np.array([1.0 - lam1[0] - lam2[0],
                          1.0 - lam1[1] - lam2[1],
                          1.0 - lam1[2] - lam2[2]]))

# CIF_k(t) = sum_{j=1}^{t} S(t_j-) * lam_k(t_j)
S_prev = np.concatenate([[1.0], S[:-1]])  # S at start of each interval
CIF1 = np.cumsum(S_prev * lam1)
CIF2 = np.cumsum(S_prev * lam2)

# Additive identity: CIF1(t) + CIF2(t) = 1 - S(t) for all t
assert np.allclose(CIF1 + CIF2, 1.0 - S), "Additive CIF identity failed"
```

The assertion confirms that at every time point, $\text{CIF}_1(t) + \text{CIF}_2(t) = 1 - S(t)$, which is the fundamental property that the Kaplan-Meier complement fails to satisfy when competing risks are present [s:012][d:toy_check].

## 6. Verification & Where It Breaks

The CIF framework was validated in the EFFECT-HF case study: the cumulative incidence of all-cause mortality equaled the sum of the cumulative incidences of cardiovascular and noncardiovascular death, confirming the additive property [s:027]. In contrast, the sum of the two Kaplan-Meier estimates of incidence exceeded the Kaplan-Meier estimate of the composite outcome, demonstrating the upward bias [s:028]. The overestimates were moderately large for both cardiovascular death and noncardiovascular death [s:028]. The method breaks down or requires caution in several scenarios: when competing events constitute less than 10% of outcomes, the bias from naive Kaplan-Meier use may be small, though absolute percentages of competing events exceeding 10% merit serious consideration [s:037]. The subdistribution hazard model's interpretation differs fundamentally from the cause-specific hazard model, and conflating the two leads to incorrect conclusions about covariate effects [s:029]. Furthermore, the distinction between competing risks and non-competing events must be resolved during study design—for example, whether two forms of heart disease are mutually exclusive or can co-occur [s:038].
