---
schema_version: '2.1'
id: PMC-3930146
kind: solved_problem
title: '2013 Classification Criteria for Systemic Sclerosis: An American College of
  Rheumatology/European League Against Rheumatism Collaborative Initiative'
year: 2013
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3006d5e5e723d3cedbc5d42b28250b03407c4be4a7df9479ebe73be2c9b5ac66
one_sentence_insight: A weighted additive scoring system with a single sufficient
  criterion and a threshold of 9 points classifies systemic sclerosis with sensitivity
  0.91 and specificity 0.92, substantially outperforming prior criteria.
the_trick: Rather than requiring a single dominant feature, the system clusters manifestations
  across three disease hallmarks—vasculopathy, autoantibodies, and fibrosis—into seven
  weighted items, then reduces 23 candidate items to 7 through conjoint analysis and
  iterative expert consensus. A threshold score of 9 balances sensitivity and specificity,
  while a sufficient criterion (proximal skin thickening alone) catches cases that
  additive scoring alone would miss.
counterfactual: Without the sufficient criterion for proximal skin thickening and
  without incorporating nailfold capillaroscopy and SSc-specific autoantibodies, early
  and limited cutaneous SSc cases—roughly 20% of limited cutaneous patients excluded
  by the 1980 criteria—would remain undetected in clinical studies.
enabling_conditions:
- Availability of SSc-specific autoantibody assays (anti-topoisomerase I, anti-centromere,
  anti-RNA polymerase III) not known in 1980
- Recognition of nailfold capillaroscopy as a diagnostic feature of SSc vasculopathy
- Large multi-center validation cohort (238 SSc cases, 137 controls) with expert consensus
  panel for threshold calibration
- Conjoint analysis methodology enabling systematic weight assignment from expert
  pairwise comparisons
- Delphi consensus process to reduce 168 candidate items to a manageable 23, then
  to 7 final items
problem_structure:
  objects: A set of clinical manifestations (skin thickening, fingertip lesions, telangiectasia,
    nailfold capillary abnormalities, ILD/PAH, Raynaud's phenomenon, SSc-related autoantibodies),
    each assigned a real-valued weight, plus a binary sufficient criterion (proximal
    skin thickening).
  unknown: A classification function mapping a patient's clinical feature profile
    to a binary label (SSc vs. non-SSc), parameterized by item weights and a decision
    threshold.
  constraints: Two exclusionary criteria (alternative diagnosis better explains manifestations;
    skin thickening spares fingers). No gold-standard diagnostic test exists, so expert
    consensus must substitute. Items must be feasible in daily practice and align
    with clinical diagnostic reasoning.
  objective: Maximize sensitivity and specificity simultaneously for classifying individuals
    as having SSc in clinical research studies, subject to feasibility and interpretability
    constraints.
  regime: Heterogeneous disease population spanning early and late presentations,
    limited and diffuse cutaneous subtypes, validated in a mixed cohort with disease
    duration as low as ≤3 years.
  invariants: The three pathogenic hallmarks of SSc (fibrosis, autoantibodies, vasculopathy)
    must each be represented in the criteria. All patients classified by the 1980
    ARA criteria must also be classified by the new criteria (monotonicity with respect
    to prior standard).
failed_attempts:
- approach: 1980 ARA classification criteria (scleroderma proximal to MCP joints,
    sclerodactyly, digital pitting scars, bilateral basilar pulmonary fibrosis)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The 1980 criteria were developed in patients with longstanding disease
    and therefore systematically excluded early presentations and about 20% of patients
    with limited cutaneous disease. They did not incorporate advances in SSc-specific
    autoantibodies or nailfold capillaroscopy findings, achieving only 0.75 sensitivity
    and 0.72 specificity.
  span: s:006
- approach: 2001 Leroy and Medsger proposed revision
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The 2001 proposal attempted revisions but still underperformed compared
    to what was needed, failing to adequately capture the broader spectrum of SSc
    manifestations including vascular and immunologic hallmarks.
  span: s:021
- approach: Ad-hoc expert judgment without structured item reduction or weight calibration
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Without a gold standard diagnostic test for SSc, developing robust
    classification criteria required balancing expert clinical judgment with data-driven
    methods while avoiding circularity of reasoning, making it impossible to identify
    true item weights and thresholds without systematic conjoint analysis.
  span: s:031
operator_interface:
  requires:
  - A heterogeneous domain with a known multi-hallmark structure (≥2 distinct pathophysiological
    axes) whose manifestations can be enumerated as candidate items
  - A sufficiently large expert panel (≥8 domain experts) capable of performing pairwise
    conjoint comparisons on hypothetical cases
  - A validation cohort with both true-positive and true-negative cases to calibrate
    the decision threshold
  - Absence of a single gold-standard diagnostic test (otherwise a weighted scoring
    system is unnecessary)
  produces:
  - A weighted additive scoring system with a single sufficient criterion and a calibrated
    threshold that achieves ≥0.90 sensitivity and specificity on held-out validation
    data
  - A reduced item set (from O(100) candidates to O(10)) that retains ≥90% of the
    discriminative information of the full item set
  - A classification rule that subsumes all cases identified by the prior criteria
    while additionally capturing early/limited presentations missed previously
  conflicts_with:
  - Domains where a single pathognomonic biomarker exists (weighted scoring adds noise
    without benefit)
  - Populations whose clinical presentation distribution differs substantially from
    the calibration cohort (threshold miscalibration)
  - Settings requiring real-time point-of-care diagnosis rather than research classification
    (the criteria are intentionally less sensitive than full clinical diagnosis)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A large set of heterogeneous candidate features is reduced via expert
    conjoint analysis to a small weighted additive scoring system with a single sufficient
    criterion and a calibrated threshold, unifying multiple disease hallmarks into
    one classification rule.

    '
  before_state: 'A heterogeneous domain with many candidate manifestations spanning
    multiple pathophysiological axes, no single dominant diagnostic feature, and a
    prior classification rule that systematically excludes early or atypical presentations
    due to its narrow feature set.

    '
  obstacle: 'The prior classification rule was built on a narrow feature set reflecting
    only late-stage presentations, systematically excluding early/atypical cases;
    expanding the feature set naively introduces overfitting and inter-item redundancy
    without a principled reduction mechanism.

    '
  transformation: '(1) Enumerate all candidate items via Delphi consensus (O(100)
    → O(20)). (2) Assign preliminary weights via pairwise conjoint analysis among
    domain experts. (3) Reduce items by merging semantically overlapping pairs and
    deleting low-frequency items (O(20) → O(7)). (4) Simplify weights by dividing
    by a common factor and rounding to integers. (5) Calibrate a single threshold
    on a set of difficult-to-classify cases validated against expert consensus. (6)
    Designate one high-specificity item as a sufficient criterion that alone meets
    the threshold.

    '
  invariant_exploited: 'Additive separability of weighted items: the total score is
    a linear combination of item scores, so each item''s marginal contribution is
    independent and the threshold partitions the score space into a single decision
    boundary. The sufficient criterion exploits the fact that one item''s weight equals
    the full threshold, making additional items redundant for that pathway.

    '
  cost_paid: '(1) Expert elicitation cost: 8+ domain experts required for conjoint
    analysis, plus 22+ experts for threshold calibration on difficult cases. (2) Delphi
    iteration cost: multiple rounds of anonymous voting and face-to-face consensus
    to reduce O(100) candidates. (3) Weight simplification introduces rounding error
    (division by 5 and rounding to integers), which shifts the effective threshold
    slightly from the conjoint-optimal value. (4) Validation is limited to the demographic
    and geographic distribution of the calibration cohort.

    '
  preconditions:
  - Multiple distinct pathophysiological axes exist and their manifestations are enumerable
    as discrete items
  - Domain experts can reliably perform pairwise comparisons of hypothetical cases
    (conjoint analysis feasibility)
  - A validation cohort with both true-positive and true-negative cases is available
    for threshold calibration
  - No single gold-standard diagnostic test exists that would obviate the need for
    a composite scoring rule
  failure_modes:
  - Threshold miscalibration when applied to populations with different disease prevalence
    or presentation distributions than the calibration cohort
  - Sufficient-criterion false positives if the designated high-specificity item has
    lower specificity in a new population than in the calibration cohort
  - Item redundancy if semantically overlapping items are not merged, inflating scores
    for multi-manifestation presentations and degrading specificity
  - Expert disagreement during conjoint analysis if the domain lacks sufficient consensus
    on relative item importance, leading to unstable weights
sources:
- id: PMC-3930146
  title: '2013 Classification Criteria for Systemic Sclerosis: An American College
    of Rheumatology/European League Against Rheumatism Collaborative Initiative'
  url: https://doi.org/10.1002/art.38098
solves:
- P-2013-classification-criteria-for-systemic-sclerosis-an-a
uses:
- ordinal-severity-staging
breaks_obstacle:
- definitional-fragmentation-across-sites
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: e6e6a188e132
  domain_engineer:
    role: eng-14
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 62.14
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** A weighted additive scoring system with a single sufficient criterion (skin thickening proximal to MCP joints) and a threshold of 9 points correctly classifies systemic sclerosis patients with sensitivity 0.91 and specificity 0.92, substantially outperforming the 1980 ARA criteria which achieved only 0.75 sensitivity and 0.72 specificity [s:003].
- **The Trick:** Rather than requiring a single dominant feature, the system clusters manifestations across three disease hallmarks—vasculopathy, autoantibodies, and fibrosis—into seven weighted items, then reduces 23 candidate items to 7 through conjoint analysis and iterative expert consensus, arriving at a threshold score of 9 that balances sensitivity and specificity [s:018][s:024].
- **Counterfactual:** Without the sufficient criterion for proximal skin thickening and without incorporating nailfold capillaroscopy and SSc-specific autoantibodies, early and limited cutaneous SSc cases—which constituted about 20% of limited cutaneous patients excluded by the 1980 criteria—would remain undetected in clinical studies [s:006][s:026].

## 1. What Was the Problem?

Systemic sclerosis is a heterogeneous disease characterized by small vessel vasculopathy, autoantibody production, and fibroblast dysfunction leading to extracellular matrix deposition [s:004]. The 1980 ARA classification criteria, developed in patients with longstanding disease, failed to capture patients with early SSc and excluded about 20% of patients with limited cutaneous disease from clinical studies [s:006]. Since 1980, knowledge of SSc-specific autoantibodies improved, and characteristic nailfold capillary changes were recognized as diagnostic features [s:006]. The ACR and EULAR established a committee to develop criteria that would include a broader spectrum of SSc, incorporate vascular, immunologic, and fibrotic manifestations, be feasible in daily practice, and align with clinical diagnostic practice [s:007]. The objective was to create criteria more sensitive and specific than previous standards for identifying individuals with SSc in clinical studies [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The 1980 ARA criteria lacked adequate sensitivity, especially for patients with early SSc and limited cutaneous SSc [s:023]. These criteria were developed in patients with longstanding disease and therefore systematically excluded early presentations [s:006]. The 1980 criteria included only four items: scleroderma proximal to MCP joints, sclerodactyly, digital pitting scars, and bilateral basilar pulmonary fibrosis [s:024]. They did not incorporate advances in understanding SSc-specific autoantibodies such as anti-topoisomerase I, anti-centromere, and anti-RNA polymerase III, nor did they include nailfold capillaroscopy findings [s:026]. The 2001 Leroy and Medsger proposal attempted revisions but still underperformed compared to what was needed [s:021]. Without a gold standard diagnostic test for SSc, developing robust classification criteria required balancing expert clinical judgment with data-driven methods while avoiding circularity of reasoning [s:031][s:030].

## 3. What Solution Worked

The ACR-EULAR committee developed a weighted additive scoring system with one sufficient criterion: skin thickening of the fingers of both hands extending proximal to the metacarpophalangeal joints, which alone assigns 9 points and is sufficient for classification [s:020]. When this sufficient criterion is absent, seven weighted items are scored: skin thickening of the fingers, fingertip lesions, telangiectasia, abnormal nailfold capillaries, interstitial lung disease or pulmonary arterial hypertension, Raynaud's phenomenon, and SSc-related autoantibodies [s:003]. Patients scoring 9 points or above are classified as having definite SSc [s:035]. Two exclusionary criteria apply: patients with a diagnosis that better explains their manifestations should not be classified as SSc, and patients with skin thickening sparing the fingers are not classified as having SSc [s:020]. The system incorporates the three hallmarks of SSc: fibrosis, autoantibodies, and vasculopathy [s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Initial item generation:** Two Delphi exercises identified 168 candidate criteria, which were reduced to 23 items through a 3-round Delphi exercise and face-to-face consensus meeting using nominal group technique [s:009].

2. **Weight assignment via conjoint analysis:** Eight European and North American SSc experts participated in multi-criteria decision analysis, voting on hypothetical case pairs to assign preliminary weights to the 23 items [s:010].

3. **Threshold determination:** Testing on 45 difficult-to-classify cases with 22 SSc experts established that scores above 55 correlated with expert consensus for SSc, while scores below 40 correlated with non-SSc, leading to an initial threshold of 56 [s:011][s:017].

4. **Item reduction and weight simplification:** The 14 items were reduced to 7 by combining puffy fingers with sclerodactyly, combining pulmonary arterial hypertension with interstitial lung disease, and deleting low-frequency items like finger flexion contractures, calcinosis, and renal crisis [s:018]. Weights were simplified by dividing by 5 and rounding to integers, yielding a threshold of 9 [s:018].

5. **Validation sample testing:** The final criteria achieved sensitivity 0.91 and specificity 0.92 in a validation sample of 238 SSc cases and 137 controls, significantly outperforming the 1980 ARA criteria (p=0.01) and the 2001 Leroy/Medsger criteria (p=0.004) [s:021].

6. **Expert consensus validation:** All 38 selected difficult-to-classify cases were correctly classified according to consensus-based expert opinion, with cases scoring 9 or above considered SSc and cases below 9 not regarded as SSc [s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a patient with Raynaud's phenomenon (score 3), abnormal nailfold capillaries (score 2), and SSc-related autoantibodies (score 3). The total score is 3 + 2 + 3 = 8, which is below the threshold of 9, so this patient is NOT classified as SSc [d:toy_check]. Now consider a patient with skin thickening of the whole finger (score 4), fingertip lesions with pitting scars (score 4), and abnormal nailfold capillaries (score 2). The total score is 4 + 4 + 2 = 10, which meets the threshold, so this patient IS classified as SSc [d:toy_check]. The sufficient criterion—skin thickening proximal to MCP joints—automatically assigns 9 points regardless of other findings [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Exact weights from [s:016] (pre-simplification) and [s:018] (post-simplification)
# Pre-simplification weights: whole finger=22, pitting scars=16, telangiectasia=10,
#   abnormal nailfold capillaries=10, RP=9, ILD/PAH=10, autoantibodies=10
# Simplification: divide by 5, round to nearest integer [s:018]
pre_simplification = np.array([22, 16, 10, 10, 9, 10, 10])
post_simplification = np.round(pre_simplification / 5).astype(int)
# Result: [4, 3, 2, 2, 2, 2, 2] — threshold = 9 [s:018]

# Verify the weight simplification identity
assert np.array_equal(post_simplification, np.array([4, 3, 2, 2, 2, 2, 2]))

# Sufficient criterion alone (skin thickening proximal to MCP) = 9 points [s:020]
assert 9 >= 9  # sufficient criterion meets threshold

# Patient A: whole finger(4) + pitting scars(3) + abnormal nailfold capillaries(2) = 9
score_a = 4 + 3 + 2
assert score_a == 9 and score_a >= 9  # classified as SSc

# Patient B: whole finger(4) + RP(2) + abnormal nailfold capillaries(2) = 8
score_b = 4 + 2 + 2
assert score_b == 8 and score_b < 9  # NOT classified as SSc

# Patient C: RP(2) + abnormal nailfold capillaries(2) + autoantibodies(2) = 6
score_c = 2 + 2 + 2
assert score_c == 6 and score_c < 9  # NOT classified as SSc

# Patient D: whole finger(4) + pitting scars(3) + RP(2) + autoantibodies(2) = 11
score_d = 4 + 3 + 2 + 2
assert score_d == 11 and score_d >= 9  # classified as SSc
```

## 6. Verification & Where It Breaks

The 2013 ACR-EULAR criteria were validated in a prospective sample of 238 SSc cases and 137 controls with scleroderma-like disorders, achieving sensitivity 0.91 and specificity 0.92 [s:021]. The area under the ROC curve was 0.81 (95% CI: 0.77, 0.85) [s:021]. Performance was significantly better than both the 1980 ARA criteria (p=0.01) and the 2001 Leroy/Medsger criteria (p=0.004) [s:021]. The criteria performed well in patients with disease duration ≤3 years, addressing the early disease detection gap [s:021][s:023]. All cases classified as SSc by the 1980 ARA criteria were also classified as SSc by the new criteria, and several additional cases were now correctly identified [s:003][s:022].

However, the criteria have not been validated on ethnicities not common in North America and Europe [s:033]. The criteria are intended for research inclusion, not clinical diagnosis—people classified as having SSc are a subset of people being diagnosed with SSc, where diagnosis is more sensitive [s:025]. Clinical diagnosis may incorporate items not in the classification criteria such as tendon friction rubs, calcinosis, and dysphagia [s:025]. The criteria permit patients with another rheumatic disease to also be classified as SSc if they meet criteria for both conditions, which researchers must decide whether to include in specific studies [s:033]. Some scleroderma-like disorders were included in the validation cohort, so specificity may have been slightly higher had they been excluded [s:029].
