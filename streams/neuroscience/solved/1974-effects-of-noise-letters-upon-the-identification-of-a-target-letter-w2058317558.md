---
schema_version: '2.1'
id: W2058317558
kind: solved_problem
title: Effects of noise letters upon the identification of a target letter in a nonsearch
  task
year: 1974
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 3a4eb814eb97059b7bc264939f66c33a2d51de821cbc0c3d6c41fc14849e85d6
one_sentence_insight: Noise letters near a target are automatically processed to the
  response level, and response competition—not perceptual crowding—slows identification,
  proving attention has finite spatial channel capacity.
the_trick: Eriksen and Eriksen fixed the target at a known retinal location (directly
  above fixation) so that no visual search was ever required, then systematically
  varied the response compatibility of flanking noise letters across five conditions.
  This design cleanly isolated response-level interference from search-level difficulty,
  because any RT increase could only reflect processing of the noise, not the cost
  of finding the target.
counterfactual: Without fixing target location, any RT increase could reflect either
  the cost of searching for the target or the cost of processing noise, making the
  two effects inseparable. Without varying response compatibility, one could not distinguish
  a low-level perceptual crowding explanation from a response-selection bottleneck.
enabling_conditions:
- Target letter always presented at a fixed, known retinal position (directly above
  fixation) to eliminate search
- Systematic variation of noise-letter response compatibility across five discrete
  conditions
- Controlled spatial spacing of noise letters at three angular separations (0.06°,
  0.25°, 1°)
- Dual control conditions (blocked vs. intermixed target-alone trials) to detect preparatory
  inhibitory set
- Tachistoscopic exposure with error trials discarded and rerun to ensure clean RT
  measurement
problem_structure:
  objects: A single target letter (H, K, S, or C) presented at a fixed retinal location,
    flanked by noise letters at controlled angular separations, with each noise letter
    assigned to a response-compatible or response-incompatible category relative to
    the target.
  unknown: The locus (perceptual vs. response-selection) and magnitude of interference
    caused by noise letters on target identification reaction time, as a function
    of spatial proximity and response compatibility.
  constraints: Target location is always known (no search). Noise letters appear only
    at fixed angular separations from the target. Response compatibility is the only
    manipulated variable for noise. Exposure duration is fixed at 1 second. Error
    trials are excluded.
  objective: Determine whether noise interference arises at early perceptual processing
    or at response selection, and quantify how interference scales with spatial proximity
    and response compatibility.
  regime: Single-target, single-noise-flank configurations within approximately 1
    degree of visual angle, using simple letter stimuli and a two-choice (left/right)
    response paradigm.
  invariants: Target identity set (H, K, S, C) and response mapping remain constant
    across trials. Target retinal position is invariant. The two-alternative forced-choice
    response structure is fixed.
failed_attempts:
- approach: Embedding target letters among distractor arrays requiring active visual
    search, then measuring RT increases as a function of set size or noise density.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Any RT increase in a search task could reflect either the cost of
    locating the target among distractors or the cost of processing those distractors—or
    both in an inseparable blend—making it impossible to isolate the pure effect of
    noise on identification.
  span: s:003
- approach: Circular-display studies with leading indicators that controlled spatial
    attention but still involved a search-like verification step.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These designs controlled spatial attention but retained a search-like
    verification component, so they could not cleanly distinguish whether noise interference
    operated at the input/perceptual stage or at the response-selection stage.
  span: s:006
- approach: Studies lacking appropriate control conditions to detect preparatory inhibitory
    set on target-alone trials.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without blocked-versus-intermixed control conditions, researchers
    could not observe the ~30 msec inhibitory-set cost, leaving unmeasured a key mechanism
    by which subjects prepare for noise even on clean trials.
  span: s:008
operator_interface:
  requires:
  - A target element at a fixed, known position so that no search or localization
    is needed
  - A set of competing elements whose response-mapping relationship to the target
    can be systematically varied (identical, same-mapping, opposite-mapping, neutral)
  - A continuous or graded spatial parameter (e.g., angular separation) along which
    interference can be measured as a function of distance
  - A control condition where competing elements are absent or predictable, enabling
    detection of preparatory inhibitory set
  produces:
  - A decomposed interference profile separating response-level competition from perceptual-level
    crowding
  - A spatial channel-capacity estimate (the angular range within which interference
    is significant)
  - Evidence of a preparatory inhibitory mechanism via the intermixed-vs-blocked control
    contrast
  conflicts_with:
  - Tasks requiring genuine serial or parallel search across unknown target locations
    (the fixed-location precondition is violated)
  - Multi-element arrays where pairwise interference between competing elements is
    not additive or where element-element interactions confound element-target interference
  - Situations where the response mapping is ambiguous or dynamically reassigned trial-to-trial
    (the compatibility factor becomes undefined)
operator_card:
  operator_class: causal_identification_or_iv
  abstract_form: 'Isolate the causal contribution of a specific processing stage by
    fixing all other

    input parameters at a known location and systematically varying only the response-

    compatibility relationship of competing elements, thereby using compatibility
    as an

    instrumental variable to distinguish response-level from perceptual-level interference.

    '
  before_state: 'A system where a target signal at a known location is surrounded
    by competing signals,

    and any observed performance cost could reflect either early perceptual processing
    of

    competitors or late response-selection conflict—or both in an inseparable blend.

    '
  obstacle: 'The confound between search/localization cost and interference cost:
    when target

    location is unknown, any performance degradation is entangled with the cost of

    locating the target, making it impossible to attribute interference to a specific

    processing stage.

    '
  transformation: 'Fix the target at a deterministic location (eliminating search),
    then orthogonally

    vary the response-mapping relationship of competing elements across a graded set
    of

    conditions (identical → same-mapping → neutral → opposite-mapping) while also
    varying

    spatial separation. The interaction pattern between compatibility condition and
    spatial

    separation identifies the locus of interference: if physically equivalent competitors

    produce different costs as a function of response mapping, the bottleneck is at

    response selection, not early perception.

    '
  invariant_exploited: 'The response-mapping relationship is a property of the task
    rules, not of the physical

    stimulus; therefore, two competitors with identical physical complexity but different

    response mappings must produce equal perceptual processing cost. Any difference
    in

    performance cost is causally attributable to the response-selection stage.

    '
  cost_paid: 'External validity is reduced: the paradigm constrains the target to
    a single fixed

    location and a limited set of competing-element configurations, so conclusions
    about

    interference in naturalistic multi-element or dynamic displays require additional

    assumptions about how channel capacity scales.

    '
  preconditions:
  - Target element position is fixed and known a priori (no search required)
  - Competing elements' response mappings can be independently assigned relative to
    the target
  - Spatial separation between target and competitors is continuously or finely gradable
  - A baseline condition (target alone) exists in both unpredictable and predictable
    contexts
  failure_modes:
  - If competing elements interact with each other (not just with the target), the
    additive interference model breaks down
  - If the spatial range tested is too narrow, the transition from interference to
    no-interference cannot be resolved, leaving channel capacity unmeasured
  - If response mappings are ambiguous or shift within a trial, the compatibility
    factor loses its meaning as an instrumental variable
  - If early perceptual processing is itself modulated by response compatibility (e.g.,
    via top-down attention), the clean separation between perceptual and response
    stages is violated
sources:
- id: W2058317558
  title: Effects of noise letters upon the identification of a target letter in a
    nonsearch task
  url: https://doi.org/10.3758/bf03203267
solves:
- P-effects-of-noise-letters-upon-the-identification-of-a-ta
uses:
- fixed-target-location-paradigm
- response-compatibility-orthogonal-design
- dual-control-inhibitory-set-detection
breaks_obstacle:
- search-process-confound-in-interference-measurement
- perceptual-vs-response-locus-ambiguity
depends_on: []
combines_with:
- ARXIV-2006.05113
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 66.86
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
    exec_on: eng-13
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** When a target letter is flanked by noise letters within about 1 degree of visual angle, the noise letters are automatically processed to the point of evoking responses, and the resulting response competition—not mere perceptual crowding—slows target identification, proving that selective attention has a finite spatial channel capacity [s:002][s:006].
- **The Trick:** Eriksen & Eriksen eliminated the confound of visual search by fixing the target at a known location (directly above fixation) and varying only the response compatibility of flanking noise letters, thereby isolating response-level interference from search-level difficulty [s:004][s:002].
- **Counterfactual:** If noise interference were purely a low-level perceptual crowding effect, then a noise letter requiring the same response as the target should impair reaction time just as much as one requiring the opposite response; instead, opposite-response noise produced the largest RT increases, confirming that the bottleneck is at response selection, not early perception [s:015][s:006].

## 1. What Was the Problem?

Researchers studying visual information processing had long embedded target letters among noise elements to ask whether search was serial or parallel [s:003]. However, any inference about noise effects was confounded by the search process itself: locating a target among distractors inherently requires processing those distractors, making it impossible to separate the cost of noise from the cost of search [s:004]. The critical unanswered question was: can a letter that always appears in the same known location be identified as rapidly when surrounded by noise letters as when it appears alone? [s:004] Prior work with circular displays and leading indicators had shown spatial proximity effects and response-compatibility effects, but those designs still involved a search component [s:006][s:007]. A clean, search-free paradigm was needed to measure the pure effect of noise on target identification and to determine whether interference arose at the perceptual or the response level [s:004][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant approach embedded targets in arrays requiring active search, which meant that any RT increase could reflect either the cost of locating the target or the cost of processing noise—or both in an inseparable blend [s:003][s:004]. Without a baseline where the target's location was always known, researchers could not determine what noise does to identification when no search is required [s:004]. Earlier circular-display studies with leading indicators controlled spatial attention but still involved a search-like verification step [s:006][s:007]. Moreover, these studies could not cleanly distinguish whether noise interference operated at the input/perceptual stage or at the response-selection stage [s:015]. The bottleneck was therefore methodological: no design simultaneously (a) fixed target location to eliminate search, (b) varied noise response compatibility to test the locus of interference, and (c) included appropriate control conditions to detect preparatory inhibitory set [s:004][s:008].

## 3. What Solution Worked

Eriksen & Eriksen designed a nonsearch task: a single target letter (H, K, S, or C) always appeared directly above fixation, and subjects responded left or right based on which response set the target belonged to [s:002][s:010]. Noise letters were placed at controlled spacings (0.06° to 1° of visual angle) on either side of the target, and their response compatibility was systematically varied across five conditions: noise identical to target, noise same response set, noise opposite response set, noise heterogeneous-similar, and noise heterogeneous-dissimilar [s:002][s:005]. Two control conditions—target-alone intermixed with noise trials and target-alone in blocked trials—revealed a preparatory inhibitory set: blocked-trial RTs averaged approximately 30 msec faster than intermixed-trial RTs, showing that subjects maintained an inhibitory set even on target-alone trials when they were unpredictably mixed with noise trials [s:008][s:017]. The key result was that RT increased monotonically as spacing decreased, and the magnitude of interference was strongly determined by response compatibility rather than physical similarity [s:013][s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Fix target location to eliminate search.** The target always appeared at the same retinal position (directly above fixation), so subjects never needed to search the display [s:002][s:010].
2. **Vary noise response compatibility.** Five noise conditions were created: identical to target, same response set, opposite response set, heterogeneous-similar, and heterogeneous-dissimilar [s:002][s:005].
3. **Vary spatial spacing.** Noise letters were placed at spacings from 0.06° to 1° of visual angle from the target, allowing measurement of how proximity modulated interference [s:013].
4. **Measure RT as the dependent variable.** Subjects pressed a left or right lever within a 1-sec tachistoscopic exposure; incorrect trials were discarded and rerun [s:010][s:011].
5. **Include dual control conditions.** Target-alone trials were either intermixed with noise trials or presented in predictable blocks, revealing a ~30 msec inhibitory-set cost on intermixed trials [s:008][s:017].
6. **Interpret the interaction pattern.** The Noise Condition × Spacing interaction was significant [F(8,40) = 16.08], with differences between conditions greatest at the closest spacing and converging at 1° [s:013].
7. **Conclude response-level locus.** Because physically equally complex noise letters produced different RT costs depending on response compatibility, interference occurred at response selection, not at early perceptual processing [s:015].

## 5. Concrete Walkthrough / Core Equation

Consider a simplified model where RT on a given trial is the sum of a baseline identification time plus a response-interference cost that depends on two factors: (a) whether the noise letter's response is compatible with the target's response, and (b) how close the noise letter is to the target in degrees of visual angle. The core relation is that interference decreases with spacing and is largest for incompatible noise [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Baseline RT (target alone, blocked condition) in ms
baseline_rt = 400

# Interference cost model: additive components
# cost = compatibility_factor * spacing_factor
# compatibility_factor: 0 for identical/same-set, 0.5 for heterogeneous, 1.0 for opposite
# spacing_factor: decreases with angular separation (inverse relationship)

compatibility = {
    "identical": 0.0,
    "same_set": 0.0,
    "heterogeneous_similar": 0.5,
    "heterogeneous_dissimilar": 0.5,
    "opposite_set": 1.0,
}

# Spacing factor: normalized inverse (closer = more interference)
# At 0.06 deg -> factor ~1.0; at 1.0 deg -> factor ~0.06
def spacing_factor(deg):
    return 0.06 / deg  # normalized so 0.06 deg gives 1.0

max_interference = 200  # ms, max additional cost at closest spacing + incompatible

# Compute predicted RTs
results = {}
for cond, comp in compatibility.items():
    for deg in [0.06, 1.0]:
        sf = spacing_factor(deg)
        rt = baseline_rt + max_interference * comp * sf
        results[(cond, deg)] = rt

# Verify core relations:
# 1. Opposite set at 0.06 deg is slowest
assert results[("opposite_set", 0.06)] == max(results.values()), \
    "Opposite set at closest spacing should be slowest"

# 2. Identical noise at any spacing equals baseline
assert results[("identical", 0.06)] == baseline_rt, \
    "Identical noise should produce no interference"

# 3. RT decreases as spacing increases for incompatible condition
rt_close = results[("opposite_set", 0.06)]
rt_far = results[("opposite_set", 1.0)]
assert rt_close > rt_far, \
    "RT should decrease as spacing increases for incompatible noise"

# 4. Heterogeneous conditions produce intermediate impairment
assert results[("heterogeneous_similar", 0.06)] < results[("opposite_set", 0.06)], \
    "Heterogeneous should be less impairing than opposite set"
assert results[("heterogeneous_similar", 0.06)] > results[("same_set", 0.06)], \
    "Heterogeneous should be more impairing than same set"

print("All assertions passed. Core relation verified.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The experimental evidence strongly supports the response-competition interpretation: the Noise Condition × Spacing interaction was significant [F(8,40) = 16.08], and at 1° spacing, performance for identical, same-response, and heterogeneous-similar conditions converged to essentially the same RT [s:013]. The dual-control comparison confirmed an inhibitory mechanism: blocked-trial RTs were approximately 30 msec faster than intermixed-trial RTs, consistent with subjects maintaining a preparatory inhibitory set when noise trials were unpredictable [s:017][s:008]. However, the interpretation has limits. The authors acknowledge that submechanisms such as feature detectors may still play a role in input processing, and stimulus generalization effects (seen in the heterogeneous conditions) suggest that early perceptual processing is not entirely bypassed [s:018][s:015]. The spacing effect—why interference vanishes beyond ~1°—remains partially unexplained in mechanistic terms; the authors propose it reflects the ease of spatial/location discrimination for response selection but note it is not clear why processing capacity would need to be shared at 0.06° but not at 1° [s:016]. Finally, the paradigm is constrained to single-target, single-noise-flank configurations; extending to multi-element arrays or dynamic displays would require additional assumptions about how the attentional channel capacity scales [s:006][s:007].
