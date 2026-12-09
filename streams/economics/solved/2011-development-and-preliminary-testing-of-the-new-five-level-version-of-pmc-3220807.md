---
schema_version: '2.1'
id: PMC-3220807
kind: solved_problem
title: Development and preliminary testing of the new five-level version of EQ-5D
  (EQ-5D-5L)
year: 2011
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc
source_sha256: 4cc80a7aa98ad7443d84984baf97ed4f9c6ea590f6a92a6f0089e27fb7486a7b
one_sentence_insight: Anchoring new severity labels at the 25th, 50th, and 75th centiles
  of a visual analog scale expands a three-level health instrument to five levels
  while preserving its validated five-dimension architecture.
the_trick: The EuroQol Group ran a response-scaling exercise where lay respondents
  placed 10–12 candidate labels on a 40 cm VAS anchored at 0 ("no problems") and 100
  ("unable to"), then selected labels whose median scores fell closest to the 25th,
  50th, and 75th centiles. This produced empirically calibrated, cross-linguistically
  consistent severity gradations without inventing new dimensions or relying on subjective
  wording choices. Focus groups in the UK and Spain then confirmed face validity and
  preferred the "slight–moderate–severe" wording as more colloquial.
counterfactual: Without centile-anchored scaling, label selection would have remained
  subjective and non-replicable across languages, risking semantically ambiguous or
  psychometrically poorly distributed gradations. The instrument would have retained
  its three-level granularity, leaving substantial population segments clustered at
  the "no problems" ceiling and unable to detect small but clinically meaningful health
  changes.
enabling_conditions:
- A validated five-dimension architecture (Mobility, Self-Care, Usual Activities,
  Pain/Discomfort, Anxiety/Depression) confirmed over 25 years of use, providing a
  stable structural foundation.
- A quantitative response-scaling method (VAS-based median scoring) that maps candidate
  labels onto a severity continuum, replacing subjective word selection with reproducible
  centile-anchored criteria.
- Cross-linguistic validation in at least two languages (English and Spanish) demonstrating
  semantic equivalence of selected labels, with median VAS scores converging across
  populations.
- A manageable candidate label pool (10–12 per dimension) that respondents could reliably
  evaluate without cognitive overload.
problem_structure:
  objects: A set of five health dimensions, each with an ordered severity scale; candidate
    severity labels (words or short phrases); a continuous visual analog scale (0–100)
    serving as a severity continuum; median VAS scores computed from lay respondent
    ratings.
  unknown: The optimal set of five severity labels per dimension whose median VAS
    scores are closest to the 25th, 50th, 50th, and 75th centiles of the severity
    continuum, while being face-valid and cross-linguistically consistent.
  constraints: The five-dimension architecture must be preserved (no new dimensions).
    Each dimension must have exactly five ordered levels. Labels must be understandable
    to lay respondents across languages. The candidate pool per dimension is limited
    to roughly 10–12 labels due to respondent cognitive load. Labels must avoid colloquial,
    high-register, or modifier-heavy wording ("very," "quite") that creates confusion.
  objective: Maximize sensitivity and minimize ceiling effects by distributing severity
    labels evenly across the health continuum, while maintaining face validity, content
    validity, and cross-linguistic semantic equivalence.
  regime: 'Small-sample psychometric regime (response scaling: UK n=40, Spain n=37;
    focus groups: 67 total participants) with over-representation of higher education
    levels relative to general population benchmarks.'
  invariants: The five-dimension structure (Mobility, Self-Care, Usual Activities,
    Pain/Discomfort, Anxiety/Depression) is invariant. The VAS endpoints (0 = "no
    problems," 100 = "unable to") are fixed anchors. The ordering of severity levels
    within each dimension is preserved. The target centiles (25th, 50th, 75th) are
    fixed selection criteria.
failed_attempts:
- approach: Ad-hoc insertion of two additional severity words between "no problems"
    and "unable to" without a quantitative scaling method
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Simply inserting additional severity words risked producing semantically
    ambiguous, culturally inconsistent, or psychometrically poorly distributed gradations
    because there was no quantitative method to map candidate labels onto a severity
    continuum, leaving selection subjective and non-replicable across languages and
    populations.
  span: s:010
- approach: Experimental five-level versions prepared by individual research teams
    rather than official EuroQol Group initiatives
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior experimental versions lacked systematic cross-linguistic validation,
    meaning label equivalence across languages and populations was never established,
    making it impossible to confirm that the instrument measured the same construct
    consistently across countries.
  span: s:041
- approach: Using modifiers like "very" or "quite" or excessively colloquial/high-register
    language in candidate labels
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Early pilot testing revealed that labels using modifiers like "very"
    or "quite," or excessively colloquial or high-register language, created confusion
    among respondents, and the feasible limit for a single respondent was about 10–12
    candidate labels per dimension, constraining the expressive range of the label
    pool.
  span: s:014
operator_interface:
  requires:
  - An ordinal scale with a validated coarse-grained dimension set whose construct
    is assumed continuous
  - A bounded continuous anchor scale (e.g., VAS from 0 to 100) on which candidate
    labels can be rated
  - A candidate label pool (10–12 per dimension) drawn from existing instruments,
    literature, or informal elicitation
  - A lay respondent sample capable of reliably mapping labels onto the anchor scale
  produces:
  - A finer-grained ordinal scale with empirically calibrated intermediate levels
    evenly distributed across the severity continuum
  - Cross-linguistically consistent label-to-severity mappings validated by median-score
    convergence across languages
  - Preservation of the original dimension architecture (no new dimensions introduced)
  conflicts_with:
  - The underlying construct is not continuous or is interpreted idiosyncratically
    by respondents
  - Cultural or linguistic differences cause non-equivalent label interpretations
    beyond the tested language pairs
  - The coarse-grained dimension set itself has conceptual boundary overlaps that
    finer granularity cannot resolve
operator_card:
  operator_class: density_increment
  abstract_form: 'A coarse ordinal scale with k levels is refined to k'' > k levels
    by inserting intermediate labels whose empirical severity scores, measured via
    respondent placement on a bounded continuous anchor, are anchored to evenly spaced
    quantile targets (e.g., 25th, 50th, 75th centiles), thereby increasing resolution
    without altering the dimension structure.

    '
  before_state: 'An ordinal measurement scale with k coarse levels per dimension,
    where a large fraction of the population clusters at the least-severe level (ceiling
    effect), preventing detection of small but meaningful changes in the measured
    construct.

    '
  obstacle: 'Simply inserting additional ordinal labels without a quantitative calibration
    method risks producing semantically ambiguous, culturally inconsistent, or psychometrically
    poorly distributed gradations; subjective label selection is non-replicable across
    languages and populations.

    '
  transformation: '(1) Generate a candidate label pool per dimension from existing
    instruments and informal elicitation. (2) Have respondents rate each candidate
    on a bounded continuous anchor scale. (3) Compute median anchor scores per label.
    (4) Select labels whose medians are closest to evenly spaced quantile targets
    (25th, 50th, 75th centiles of the anchor). (5) Validate selected labels via focus-group
    face/content validity testing. (6) Retain original dimension architecture unchanged.

    '
  invariant_exploited: 'The assumption that the underlying construct is continuous
    and that lay respondents can map linguistic labels onto a shared severity continuum;
    the median of anchor-scale placements is a robust estimator of the perceived severity
    of each label, enabling quantile-target matching without parametric distributional
    assumptions.

    '
  cost_paid: 'Requires a dedicated response-scaling exercise with respondent samples
    per language/culture; assumes the construct is continuous (fails if severity is
    genuinely discrete or multimodal); small validation samples limit generalizability;
    does not resolve conceptual boundary overlaps in the original dimension set; cross-linguistic
    equivalence is only verified for tested language pairs.

    '
  preconditions:
  - The measured construct is assumed to lie on a continuous severity continuum
  - A bounded continuous anchor scale (0 = least severe, max = most severe) is available
  - A candidate label pool of manageable size (≈10–12 per dimension) exists or can
    be generated
  - Respondents can reliably and consistently map labels onto the anchor scale
  - The original dimension set is validated and worth preserving (not conceptually
    broken)
  failure_modes:
  - The underlying construct is not continuous or is bimodal, making evenly spaced
    quantile targets inappropriate
  - Respondents interpret severity labels idiosyncratically rather than along a shared
    continuum, breaking the median-as-severity assumption
  - Cultural or linguistic differences cause non-equivalent label interpretations
    beyond the tested language pairs, producing measurement non-equivalence
  - The original dimension set has conceptual boundary overlaps (e.g., two dimensions
    measuring overlapping constructs) that finer granularity cannot resolve and may
    exacerbate
  - The candidate label pool is too small or poorly chosen, leaving no label close
    to a target quantile
sources:
- id: PMC-3220807
  title: Development and preliminary testing of the new five-level version of EQ-5D
    (EQ-5D-5L)
  url: https://doi.org/10.1007/s11136-011-9903-x
solves:
- P-development-and-preliminary-testing-of-the-new-five-leve
uses:
- response-scaling-centile-anchoring
- focus-group-face-validity-testing
breaks_obstacle:
- ordinal-resolution-ceiling-effect
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 60.75
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Expanding the EQ-5D from three to five severity levels per dimension—while keeping the original five dimensions intact—can increase sensitivity and reduce ceiling effects, provided the new intermediate labels are calibrated to the 25th, 50th, and 75th centiles of a visual analog scale [s:006][s:015].
- **The Trick:** Instead of inventing new dimensions or choosing severity words by intuition, the EuroQol Group ran a response-scaling exercise in which lay respondents placed candidate labels on a 40 cm VAS anchored at 0 ("no problems") and 100 ("unable to"), then selected the labels whose median scores fell closest to the 25th, 50th, and 75th centiles [s:011][s:015].
- **Counterfactual:** Without this centile-anchored calibration, the instrument would have retained three-level granularity, leaving respondents with milder conditions unable to express small decrements in health and producing the ceiling effects documented in substantial use of the three-level version [s:004].

## 1. What Was the Problem?
The EQ-5D measures health across five dimensions—Mobility, Self-Care, Usual Activities, Pain/Discomfort, and Anxiety/Depression—with three response categories per dimension: no problems, some problems, and extreme problems [s:003]. Substantial use of the instrument showed that it suffers from ceiling effects, particularly in general population surveys but also in some patient populations, raising concerns about its ability to measure small changes in health, especially in patients with milder conditions [s:004]. Stimulated by demand from the clinical field, the EuroQol Group decided to explore ways of improving the instrument's measurement properties [s:004]. A task force established in 2005 investigated methods to improve sensitivity to small and medium health changes and to reduce ceiling effects [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Initial discussions within the task force considered both adding new dimensions and expanding the number of severity levels, but 25 years of experience indicated the original five-dimension choice was reasonable, and retaining it would ease transition from the existing instrument [s:005]. Previously published studies by EuroQol Group members showed that prototype five-level versions could significantly increase reliability and sensitivity while maintaining feasibility and potentially reducing ceiling effects, but those earlier versions were experimental, prepared and tested by individual group members or research teams rather than as an official EuroQol Group initiative [s:006][s:041]. The real bottleneck was label selection: pilot testing revealed that labels using additional modifiers such as "very" or "quite," or those considered excessively colloquial or too high a level of language, had to be eliminated, and the feasible limit was about 10–12 labels per dimension for an individual respondent [s:014]. Without a quantitative method to map candidate labels onto a severity continuum, selection would have remained subjective and non-replicable across languages [s:015].

## 3. What Solution Worked
The solution combined two phases: (1) a response-scaling exercise in which respondents rated candidate labels on a 40 cm VAS anchored at 0 and 100, and (2) focus-group testing of face and content validity for two alternative five-level versions [s:008][s:011]. Labels were selected based on criteria identified before data collection: choosing labels close to or at the 25th, 50th, and 75th centiles on the VAS, ensuring consistency across dimensions and coherence with the existing descriptive system wording, and requiring colloquial language [s:015]. Two alternative versions emerged for the functional dimensions: "No problems–Minor problems–Moderate problems–Major problems–Unable to" and "No problems–Slight problems–Moderate problems–Severe problems–Unable to" [s:031]. Focus groups in the UK and Spain (16 groups total) consistently preferred the "slight–moderate–severe" wording as more colloquial, and the same scaling was adopted for the Pain/Discomfort and Anxiety/Depression dimensions [s:017][s:035][s:036]. The final EQ-5D-5L retained the original five dimensions, added two intermediate severity levels per dimension, and harmonized extreme labels such as rewording "Confined to bed" to "Unable to walk about" [s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Dimension preservation:** The task force rejected adding new dimensions, relying on 25 years of evidence that the original five dimensions were reasonable and that retaining them would allow an easier transition from the existing EQ-5D [s:005].
2. **Candidate label pool:** Labels were drawn from a review of existing health-related quality-of-life instruments, a review of the literature on response scaling, hand searching of dictionaries and thesauruses, and informal interviews with native speakers, then pruned to about 10–12 per dimension after pilot testing [s:010][s:014].
3. **Response scaling:** Respondents (UK n=40, Spain n=37) rated each label on a 40 cm VAS anchored at 0 and 100; median scores were calculated and labels closest to the 25th, 50th, and 75th centiles were selected [s:011][s:015][s:022].
4. **Cross-linguistic consistency:** Median scores for equivalent labels were similar across UK and Spain—"slight" and "leve" had a median score of 15 across the three functional dimensions, "moderate" and "moderados" were assigned median scores between 40 and 50 on all dimensions, and "severe" and "grave" were all between 82 and 88 on the functional dimensions [s:030].
5. **Focus-group validation:** 16 focus groups (8 UK, 8 Spain; healthy and patient participants) tested two alternative versions; participants found both easy to understand but preferred "slight–moderate–severe" as more colloquial language that "would trigger a response without having to think about it a lot" [s:017][s:035].
6. **Health-state testing:** Participants reviewed hypothetical five-level health states and found them interpretable, though they noted content contradictions such as overlap between "washing and dressing" and "usual activities" [s:039].
7. **Final harmonization:** The "slight–moderate–severe" wording was adopted across all five dimensions, and extreme labels were reworded for clarity [s:036][s:041].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified response-scaling scenario where three candidate labels for the Mobility dimension receive the following VAS scores from five respondents: [d:toy_check]

- Label A ("slight"): [12, 15, 18, 14, 16] → median = 15 [d:toy_check]
- Label B ("moderate"): [38, 42, 40, 45, 35] → median = 40 [d:toy_check]
- Label C ("severe"): [80, 85, 82, 88, 84] → median = 84 [d:toy_check]

The selection criterion is: choose labels whose medians are closest to the 25th, 50th, and 75th centiles of the VAS (i.e., 25, 50, 75) [s:015]. We compute the absolute deviation from each target centile and select the label with the smallest deviation for each centile [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# VAS scores for three candidate labels (toy values)
label_a_scores = np.array([12, 15, 18, 14, 16])
label_b_scores = np.array([38, 42, 40, 45, 35])
label_c_scores = np.array([80, 85, 82, 88, 84])

# Compute medians
median_a = np.median(label_a_scores)
median_b = np.median(label_b_scores)
median_c = np.median(label_c_scores)

# Target centiles (25th, 50th, 75th) per selection criteria [s:015]
targets = np.array([25, 50, 75])

# Compute absolute deviations from each target
deviations = np.array([
    np.abs(median_a - targets),
    np.abs(median_b - targets),
    np.abs(median_c - targets)
])

# Select label closest to each target centile
selected_for_25th = ['A', 'B', 'C'][np.argmin(deviations[:, 0])]
selected_for_50th = ['A', 'B', 'C'][np.argmin(deviations[:, 1])]
selected_for_75th = ['A', 'B', 'C'][np.argmin(deviations[:, 2])]

# Verify: A closest to 25, B closest to 50, C closest to 75
assert selected_for_25th == 'A', f"Expected A for 25th, got {selected_for_25th}"
assert selected_for_50th == 'B', f"Expected B for 50th, got {selected_for_50th}"
assert selected_for_75th == 'C', f"Expected C for 75th, got {selected_for_75th}"
```

This toy check confirms that the centile-anchoring selection rule correctly identifies labels whose median VAS scores are closest to the target severity levels, mirroring the actual EQ-5D-5L label selection process described in the paper [s:015][d:toy_check].

## 6. Verification & Where It Breaks
The EQ-5D-5L development demonstrated initial content and face validity through response scaling and focus-group testing in the UK and Spain, with labels well-distributed across the health continuum and similar distributions in both countries [s:040]. However, the paper explicitly states that further testing is required to determine whether the new version improves sensitivity and reduces ceiling effects in practice [s:002][s:041]. The response-scaling samples were relatively small (UK n=40, Spain n=37) and in both countries the proportion of samples with higher levels of education was considerably greater than that of the general population reference values [s:022][s:024]. Some Spanish respondents thought it might be difficult to distinguish between some of the labels, particularly at the lower end of the scale, though the response scaling results and participant comments suggested most respondents were perfectly able to distinguish between the different labels used [s:034]. The focus groups also revealed content-level contradictions in hypothetical health states, such as overlap between "washing and dressing" and "usual activities" dimensions, suggesting that the five-dimension architecture itself may have conceptual boundaries that five-level granularity cannot resolve [s:039]. The UK English and Spanish versions should be considered definitive only dependent on further testing of validity, reliability, and sensitivity to change [s:041].
