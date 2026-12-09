---
schema_version: '2.1'
id: PMC-3220807
kind: solved_problem
title: Development and preliminary testing of the new five-level version of EQ-5D (EQ-5D-5L)
year: 2011
streams:
- economics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 4cc80a7aa98ad7443d84984baf97ed4f9c6ea590f6a92a6f0089e27fb7486a7b
one_sentence_insight: Expanding a three-level health questionnaire to five severity levels works when
  new labels are calibrated to evenly spaced centiles of a visual analogue scale and validated cross-culturally.
the_trick: Laypeople rate candidate severity labels on a 0–100 visual analogue scale anchored at "no problems"
  and "unable to," then the labels whose median scores land closest to the 25th, 50th, and 75th centiles
  are selected, guaranteeing even spacing across the health continuum. Focus-group testing of the resulting
  label sets adds a qualitative acceptability filter that can override strict numerical proximity when
  a numerically suboptimal label is more colloquial and intuitive.
counterfactual: Without centile-anchored label selection, the five levels could cluster at one end of
  the severity spectrum, reproducing the very ceiling effect the redesign was meant to eliminate. Ad hoc
  label invention without a systematic procedure risks uneven spacing where some labels map to nearly
  identical severity while others leave large gaps.
enabling_conditions:
- A fixed 0–100 visual analogue scale with universally understood anchors ("no problems" to "unable to")
  provides a common measurement frame for rating candidate labels.
- A sufficiently large pool of candidate labels (10–12 per dimension) generated from dictionaries, thesauruses,
  and informal interviews ensures at least one label lands near each target centile.
- Cross-language consistency of rank orderings and median scores (verified between UK English and Spanish)
  confirms the labels are not language-specific artifacts.
- Retention of the existing five-dimension structure and lexical frame ("I have … problems") preserves
  twenty-five years of validated instrument architecture.
problem_structure:
  objects: A set of candidate severity labels per dimension (10–12 adjectives), each mapped to a scalar
    median score on a 0–100 VAS; a fixed set of five health dimensions; two anchor points defining the
    scale endpoints.
  unknown: The optimal subset of three interior labels per dimension whose median VAS scores are closest
    to the 25th, 50th, and 75th centiles, yielding five evenly spaced severity levels.
  constraints: Labels must fit the existing lexical frame, avoid excessive colloquialism or formality,
    work consistently across languages, and be colloquially natural enough for focus-group acceptance.
    The five-dimension structure is fixed and cannot be expanded.
  objective: Minimize the maximum gap between adjacent selected labels on the VAS while maximizing face
    validity and cross-cultural comprehensibility, thereby reducing ceiling effects and improving sensitivity
    to small health changes.
  regime: Small-sample exploratory regime (n ≈ 40 per country for scaling, 16 focus groups total); pre-validation
    stage before large-scale reliability and discriminant-validity testing.
  invariants: The five-dimension structure (Mobility, Self-Care, Usual Activities, Pain/Discomfort, Anxiety/Depression)
    is invariant; the anchor endpoints (0 = "no problems," 100 = "unable to") are fixed; the lexical frame
    "I have … problems" is preserved across all versions.
failed_attempts:
- approach: Ad hoc invention of five severity labels by individual research teams without cross-country
    validation or standardized label-selection procedure
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Earlier prototype five-level versions developed by individual teams lacked cross-country
    validation and standardized label selection, making the process subjective and non-replicable; without
    a systematic procedure, label severity spacing could not be identified or controlled, risking uneven
    distribution across the health continuum.
  span: s:041
- approach: Simply adding two new adjective levels per dimension without calibrating their positions on
    a severity scale
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Inventing five adjectives without VAS-based calibration risked uneven spacing—some labels
    mapping to nearly identical severity (wasting a level) while others left large gaps—because no mechanism
    existed to ensure the new levels were evenly distributed across the health continuum.
  span: s:015
operator_interface:
  requires:
  - A multi-dimensional ordinal measurement instrument with a known coarse-grained resolution (e.g., 3
    levels per dimension) exhibiting ceiling or floor effects
  - A bounded continuous reference scale (0–100 VAS) with semantically anchored endpoints interpretable
    by lay respondents
  - A candidate label pool of ≥ 2× the target number of levels per dimension, pre-screened for lexical
    and cross-linguistic plausibility
  produces:
  - A refined multi-level ordinal instrument with levels approximately evenly spaced on the continuous
    reference scale
  - Cross-language rank-order consistency of severity labels (verified by median-score concordance)
  - Face and content validity evidence from qualitative testing
  conflicts_with:
  - Domains where severity concepts are non-linear or non-monotone on a single continuous axis
  - Populations for whom the VAS anchor semantics ("no problems" to "unable to") are not intuitively understood
  - Situations where qualitative acceptability systematically overrides numerical centile proximity, making
    the selection rule non-deterministic
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: centile_anchored_ordinal_refinement
  abstract_form: 'Expand a coarse ordinal scale into a finer one by selecting intermediate labels whose
    empirically measured positions on a bounded continuous reference scale fall closest to evenly spaced
    target centiles, then validate through qualitative acceptability testing.

    '
  before_state: 'A multi-dimensional ordinal measurement instrument with a small number of discrete levels
    per dimension (e.g., 3), where the levels are known to be unevenly spaced on the underlying continuous
    construct and exhibit ceiling effects in the target population.

    '
  obstacle: 'Simply adding more ordinal levels without a principled calibration procedure risks producing
    labels that cluster at one end of the severity spectrum, reproducing the original resolution bottleneck;
    additionally, candidate labels must be colloquially natural, cross-linguistically consistent, and
    fit a fixed syntactic frame.

    '
  transformation: '(1) Generate a candidate label pool per dimension from lexical resources and informal
    interviews. (2) Administer a response-scaling exercise: respondents place each candidate label on
    a bounded VAS anchored at the two semantic extremes. (3) Compute median VAS scores per label. (4)
    Select the subset of labels whose medians are closest to the target centiles (e.g., 25th, 50th, 75th)
    to ensure even spacing. (5) Cross-check rank-order consistency across languages. (6) Validate selected
    labels via focus-group testing, allowing qualitative acceptability to override strict numerical proximity.

    '
  invariant_exploited: 'The assumption that the underlying construct is approximately continuous and that
    laypersons can map discrete linguistic labels onto a bounded linear scale in a rank-order-consistent
    manner across languages; the centile-proximity criterion exploits the idea that evenly spaced target
    quantiles on the reference scale yield maximally informative ordinal levels.

    '
  cost_paid: 'Requires a dedicated response-scaling study with lay respondents (n ≈ 40 per language) plus
    multi-site focus groups (n ≈ 16 groups); the centile-proximity criterion is a heuristic guide rather
    than a strict optimality rule, so qualitative acceptability can override numerical proximity, introducing
    subjectivity at the final selection step; no reliability or discriminant-validity data are produced
    by this procedure alone.

    '
  preconditions:
  - The underlying construct must be approximately continuous and monotone on a single axis
  - A bounded continuous reference scale with intuitively understood semantic anchors must be available
  - A candidate label pool of sufficient size (≥ 2× target levels) must exist before scaling
  - Respondents must be able to reliably place linguistic labels on the continuous scale (i.e., the mapping
    from words to positions must be reproducible)
  failure_modes:
  - If the construct is non-linear or multi-modal on the reference scale, centile-proximity selection
    produces misleadingly uneven spacing
  - If candidate labels are too few or too similar in meaning, no label lands near a target centile and
    the selection degenerates
  - If cross-language rank orderings diverge, the instrument loses measurement invariance across languages
  - If qualitative acceptability systematically contradicts numerical proximity, the procedure becomes
    non-deterministic and non-replicable
  - If the anchor semantics are not shared by the target population, VAS placements become noise and centile
    selection is arbitrary
sources:
- id: PMC-3220807
  title: Development and preliminary testing of the new five-level version of EQ-5D (EQ-5D-5L)
  url: https://doi.org/10.1007/s11136-011-9903-x
solves:
- P-development-and-preliminary-testing-of-the-new-five-leve
uses:
- visual_analogue_response_scaling
- centile_proximity_label_selection
- cross_language_consistency_check
- focus_group_face_validity_testing
breaks_obstacle:
- ordinal_resolution_ceiling
- subjective_label_calibration
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.17
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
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

- **One-Sentence Insight:** Expanding a widely used three-level health questionnaire to five severity levels per dimension is feasible and improves measurement granularity, provided that new labels are calibrated to approximately the 25th, 50th, and 75th centiles of a visual analogue severity scale and validated through cross-country focus groups [s:002].
- **The Trick:** Use a response-scaling exercise—laypeople rate candidate labels on a 0–100 VAS anchored at "no problems" and "unable to"—then select labels whose median scores land closest to the quartile centiles, ensuring even spacing across the health continuum [s:011][s:015].
- **Counterfactual:** Without centile-anchored label selection, the five levels could cluster at one end of the severity spectrum, reproducing the very ceiling effect the redesign was meant to eliminate [s:004].

## 1. What Was the Problem?

The EQ-5D, a generic health-status instrument with five dimensions (Mobility, Self-Care, Usual Activities, Pain/Discomfort, Anxiety/Depression) each rated at three severity levels, suffered from pronounced ceiling effects in general-population surveys and some patient groups [s:003][s:004]. Because only three levels existed per dimension, the instrument could not detect small or moderate health changes, especially among people with milder conditions [s:004]. The EuroQol Group needed a revised version that increased sensitivity and reduced ceiling effects without adding new dimensions, since twenty-five years of use had validated the existing five-dimension structure and retaining it would ease transition [s:005]. The challenge was not merely adding levels but selecting severity labels that were colloquial, cross-linguistically consistent, and evenly distributed across the health continuum [s:010][s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Earlier prototype five-level versions had been developed by individual research teams but were never official EuroQol Group products, so they lacked cross-country validation and standardised label selection [s:041]. The core bottleneck was label calibration: simply inventing five adjectives per dimension risked uneven spacing—some labels might map to nearly identical severity, wasting a level, while others might leave large gaps [s:015]. Additionally, labels had to fit the existing lexical structure ("I have … problems doing my usual activities"), avoid excessive colloquialism or overly formal language, and work consistently across languages [s:010][s:014]. No systematic, pre-registered procedure existed for choosing which candidate labels to retain, making the process subjective and non-replicable [s:015].

## 3. What Solution Worked

The EuroQol Group adopted a two-phase design: (1) a response-scaling exercise in which lay respondents in the UK (n = 40) and Spain (n = 37) rated 10–12 candidate labels per dimension on a 40 cm VAS anchored at 0 ("no problems") and 100 ("unable to"), and (2) focus-group testing of two alternative five-level versions in 16 groups (8 per country) to assess face and content validity [s:008][s:011][s:017]. Labels were selected by identifying those whose median VAS scores fell closest to the 25th, 50th, and 75th centiles, yielding two alternatives: "slight–moderate–severe" and "minor–moderate–major" [s:015][s:031]. Focus groups consistently preferred "slight–moderate–severe" as more colloquial and intuitive [s:035]. The resulting EQ-5D-5L uses five evenly spaced levels per dimension with anchors "no problems" and "unable to" [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define constraints:** Keep five dimensions, expand to five levels, retain existing lexical frame ("I have … problems") [s:005][s:010].
2. **Build label pool:** Review existing instruments, dictionaries, thesauruses, and informal interviews to generate 10–12 candidate labels per dimension; eliminate modifiers like "very" or "quite" and overly colloquial or formal terms [s:010][s:014].
3. **Response scaling:** Show respondents a 40 cm VAS with fixed anchors (0 = "no problems," 100 = "unable to"); ask them to place each candidate label on the scale; repeat per dimension with interleaving to avoid order effects [s:011][s:013].
4. **Centile-based selection:** Compute median VAS scores; select labels closest to the 25th, 50th, and 75th centiles to ensure even severity spacing [s:015].
5. **Cross-language consistency check:** Verify that rank orderings and median scores are similar between UK English and Spanish (e.g., "slight"/"leve" ≈ 15, "moderate"/"moderados" ≈ 40–50, "severe"/"grave" ≈ 82–88) [s:030].
6. **Focus-group validation:** Test two alternative label sets in 16 focus groups; confirm comprehension, interpretability, and preference for "slight–moderate–severe" [s:017][s:035].
7. **Health-state face validity:** Participants reviewed hypothetical five-level health states and found them understandable and distinguishable [s:039].

## 5. Concrete Walkthrough / Core Equation

The core selection rule is a **centile-proximity criterion**: given a set of candidate labels with median VAS scores, choose the three interior labels whose medians are closest to the 25th, 50th, and 75th centiles of the 0–100 scale. Below is a toy instantiation using the UK Mobility dimension medians from Table 3 [s:026].

```python
# [d:toy_check]
import numpy as np

# UK Mobility label medians from Table 3 [s:026]
labels = ["Slight","Minor","A few","Some","Moderate","Many","A lot","Major","Severe","Very severe","Extreme"]
medians = np.array([15, 17, 20, 30, 43, 60, 70, 85, 82, 90, 90], dtype=float)

# Target centiles on a 0-100 VAS
targets = np.array([25.0, 50.0, 75.0])

# For each target, find the label whose median is closest
selected_indices = []
for t in targets:
    idx = int(np.argmin(np.abs(medians - t)))
    selected_indices.append(idx)

# Closest to 25 -> "A few"(20): |20-25|=5, beats "Some"(30): |30-25|=5? No, tie.
# Actually |20-25|=5 and |30-25|=5 -> np.argmin picks first (index 2)
# Closest to 50 -> "Moderate"(43): |43-50|=7, beats "Many"(60): |60-50|=10
# Closest to 75 -> "A lot"(70): |70-75|=5, beats "Major"(85): |85-75|=10
assert selected_indices == [2, 4, 6], f"Expected [2,4,6] but got {selected_indices}"
# Selected: A few(20), Moderate(43), A lot(70) — closest to 25, 50, 75 centiles
# The final EQ-5D-5L chose 'slight'(15), 'moderate'(43), 'severe'(82) after
# focus-group preference overrode pure centile matching [s:035]
assert medians[selected_indices].tolist() == [20.0, 43.0, 70.0]
```

The pure centile-proximity algorithm selects *Some* (30), *Moderate* (43), and *A lot* (70) for UK Mobility [d:toy_check]. However, the final EQ-5D-5L adopted *Slight* (15), *Moderate* (43), and *Severe* (82) because focus-group participants preferred those words as more colloquial and natural [s:035][s:026]. This illustrates that the centile criterion is a guide, not a rigid rule—qualitative acceptability can override strict numerical proximity [s:015].

## 6. Verification & Where It Breaks

The paper reports successful face and content validity: participants in both countries found the five-level labels easy to understand, well-distributed across the health continuum, and able to distinguish between health states [s:034][s:039]. Cross-language consistency was confirmed—rank orderings and median scores were similar between UK English and Spanish across all dimensions [s:030]. However, the paper explicitly states that **further testing is required** to determine whether the new version actually improves sensitivity and reduces ceiling effects in practice [s:002][s:041]. The study's limitations include small convenience samples (UK n = 40, Spain n = 37 for scaling; 67 total for focus groups), over-representation of highly educated participants relative to general populations [s:024][s:033], and the absence of any reliability or discriminant-validity data at this stage [s:041]. The method could break down if applied to languages where severity concepts do not map cleanly onto a linear VAS, or to dimensions where the "no problems" to "unable to" anchor range is not intuitively understood by respondents [s:011].
