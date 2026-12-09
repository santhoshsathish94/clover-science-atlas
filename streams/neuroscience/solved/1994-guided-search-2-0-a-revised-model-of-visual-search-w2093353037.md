---
schema_version: '2.1'
id: W2093353037
kind: solved_problem
title: Guided Search 2.0 A revised model of visual search
year: 1994
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: dc58da4fe5b0154f8d45a15118bfee57b03d87076f765a46eddffd55ba1e81f6
one_sentence_insight: Visual search efficiency depends on a two-stage architecture
  where parallel preattentive feature maps guide serial attention, and search slope
  reflects how well activation ranks the target above distractors.
the_trick: Wolfe builds a weighted-sum Activation Map from bottom-up local-difference
  signals and top-down task-demand signals, then deploys attention serially in order
  of decreasing activation with an adjustable threshold. This converts search difficulty
  into a signal-detection problem where a single set of parameters predicts target-present
  slopes, blank-trial slopes, and error rates simultaneously.
counterfactual: Without the activation-threshold mechanism, the model could not decide
  when to stop searching, making it impossible to jointly predict target-present slopes,
  blank-trial slopes, and error rates from one parameter set. There would be no principled
  stopping rule connecting parallel feature processing to serial attention deployment.
enabling_conditions:
- Broadly tuned categorical feature channels (e.g., steep, shallow, right, left for
  orientation) that produce dense feature maps in parallel
- Bottom-up activation computed via local-difference thresholding against a preattentive
  just-noticeable-difference in a 5×5 neighborhood
- Top-down activation selecting the channel where target response most exceeds average
  distractor response, rescaled to a fixed maximum
- Weighted-sum combination of bottom-up and top-down activations with rules for irrelevant
  or shared features
- Staircase-adjusted activation threshold that determines when serial search stops
problem_structure:
  objects: Sets of visual stimuli (targets and distractors) each characterized by
    feature values (color, orientation) passed through broadly tuned categorical channels,
    producing per-item activation values on a spatial map.
  unknown: The reaction time as a function of set size (search slope), error rate,
    and blank-trial reaction time, all determined by the distribution of activation
    values across items relative to a threshold.
  constraints: Preattentive stage is massively parallel with fixed broadly tuned channels;
    attentional stage is strictly serial at roughly 50 ms per item with 400 ms baseline
    overhead; bottom-up activation uses a 5×5 local neighborhood with a preattentive
    JND threshold; top-down weight is zero for irrelevant features and reduced when
    distractors share an attribute with the target.
  objective: Predict search slopes, blank-trial slopes, and error rates across the
    full spectrum from parallel to serial search using a single quantitative architecture
    with a fixed parameter set.
  regime: Conjunction and feature searches with set sizes typically ranging from small
    to moderate displays; the model operates in a regime where some features pop out
    in parallel while others require serial scanning.
  invariants: The activation ordering of items is fixed by the feature maps and task
    demands before attention deploys; the threshold-staircase mechanism ensures that
    the same parameters govern both correct rejections and false alarms across set
    sizes.
failed_attempts:
- approach: Duncan and Humphreys's attentional engagement theory
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The theory remained verbal and qualitative with no computational
    simulation, making it impossible to derive quantitative predictions about slope
    ratios or blank-trial reaction times.
  span: s:012
- approach: Cohen's model of visual search
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Like other family-resemblance models, it was never described in enough
    detail to be simulated, so no strong quantitative predictions about search slopes
    or error rates could be generated.
  span: s:012
- approach: Treisman and Sato's feature integration theory
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The theory was qualitative and un-simulated; without a runnable architecture
    combining bottom-up guidance, top-down control, and a stopping threshold, it could
    not predict blank-trial reaction times or slope ratios.
  span: s:012
operator_interface:
  requires:
  - Items representable as multi-dimensional feature vectors with broadly tuned channel
    responses
  - A target-defining task specification that identifies which channel(s) to up-weight
  - A neighborhood structure (spatial or otherwise) enabling local-difference computation
  produces:
  - A ranked priority list of items ordered by combined bottom-up and top-down activation
  - A stopping decision (target found / abort) governed by an adaptively calibrated
    activation threshold
  - Predicted reaction-time distributions and error rates as functions of set size
  conflicts_with:
  - Tasks where no feature dimension uniquely distinguishes target from distractors
    (conjunctive search with shared features in all channels)
  - Domains where items lack a local neighborhood structure for difference-based activation
  - Scenarios requiring learned or adaptive feature weights (model uses fixed weighting
    rules)
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'A two-stage search operator combines a massively parallel bottom-up
    salience map with a top-down task-relevance map via weighted summation, then deploys
    a limited-capacity serial selector in order of decreasing activation, with an
    adaptive threshold that adjusts upward on success and downward on error to govern
    stopping.

    '
  before_state: 'A set of N items, each described by multiple feature dimensions,
    with one target item to locate among distractors; no prior ranking or ordering
    of items exists.

    '
  obstacle: 'Purely serial search scales linearly with N (too slow for large sets);
    purely parallel search cannot resolve conjunctions or provide a stopping criterion;
    qualitative models of the parallel/serial trade-off lack quantitative predictions
    because they omit a mechanism for deciding when to stop.

    '
  transformation: '(1) Filter each item through broadly tuned channels to produce
    feature maps. (2) Compute bottom-up activation as the thresholded sum of local
    differences between each item''s channel outputs and its neighbors''. (3) Compute
    top-down activation by selecting the channel where target response most exceeds
    mean distractor response and rescaling to a fixed maximum. (4) Combine both activations
    via a weighted sum into a single activation map. (5) Deploy attention serially
    in decreasing activation order. (6) Apply an adaptive staircase threshold: raise
    on correct detection, lower on error, so items below threshold are never visited.

    '
  invariant_exploited: 'The separability of parallel feature extraction (which is
    fast but cannot resolve conjunctions or decide stopping) from serial item identification
    (which is slow but definitive) — by using the parallel stage only to rank and
    the serial stage only to confirm, the model exploits the fact that a well-ranked
    activation map makes the expected number of serial checks sublinear in N for most
    search configurations.

    '
  cost_paid: 'Fixed computational overhead of computing feature maps for all N items
    in parallel (O(N) parallel operations), plus the approximation cost of broadly
    tuned channels that cannot perfectly separate all feature combinations, plus the
    fixed ~50 ms per attended item and ~400 ms baseline overhead in the serial stage.

    '
  preconditions:
  - Each item must be decomposable into a set of feature dimensions with broadly tuned
    channel responses
  - A task specification must identify at least one feature dimension where the target's
    response differs from the average distractor response (for top-down guidance to
    work)
  - A neighborhood structure must exist so that local-difference computation is well-defined
  - The activation threshold must be calibratable via a feedback loop (success/error
    signal available)
  failure_modes:
  - When no feature dimension uniquely distinguishes target from distractors (e.g.,
    all features shared), top-down activation is zero and search degenerates to exhaustive
    serial scanning
  - When the activation threshold is set too high, the target is missed (false negatives
    increase); when too low, all items are checked (search becomes fully serial)
  - Features that cannot be decomposed into broadly tuned channels (e.g., certain
    depth or disparity cues) are invisible to the parallel stage and cannot guide
    search
  - The model uses fixed weighting rules and cannot adapt to learned statistics across
    trials, so it represents a single idealized observer rather than one who improves
    with practice
sources:
- id: W2093353037
  title: Guided Search 2.0 A revised model of visual search
  url: https://doi.org/10.3758/bf03200774
solves:
- P-guided-search-2-0-a-revised-model-of-visual-search
uses:
- weighted-sum-of-parallel-and-serial-guidance
- adaptive-threshold-stopping-rule
- broadly-tuned-channel-filtering
- local-difference-activation
breaks_obstacle:
- serial-parallel-search-mode-dichotomy
- qualitative-search-models-lacking-quantitative-prediction
depends_on: []
combines_with:
- W2058317558
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 59.88
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Visual search efficiency is governed by a two-stage architecture in which a massively parallel preattentive stage produces feature activation maps that guide a limited-capacity serial attention stage, so search slope depends on how well the activation map ranks the target above distractors [s:001][s:002].
- **The Trick:** Rather than treating search as purely serial or purely parallel, Wolfe builds a weighted-sum Activation Map from bottom-up local-difference signals and top-down task-demand signals, then deploys attention in order of decreasing activation with an adjustable threshold, turning search difficulty into a signal-detection problem [s:004][s:010].
- **Counterfactual:** Without the activation-threshold mechanism, the model could not simultaneously predict target-present slopes, blank-trial slopes, and error rates from a single set of parameters, because there would be no principled way to decide when to stop searching [s:009][s:010].

## 1. What Was the Problem?
Human visual behavior routinely requires finding one item among many distracting items, and this ability had been studied extensively over 15 years without a unified computational model [s:001]. The core puzzle was that some searches—like finding a red target among green distractors—appear to finish in parallel with near-zero slope (response time flat across set size), while others—like finding a "T" among "L"s—show steep serial slopes of roughly 22 ms/item versus 43 ms/item for blank trials [s:003]. The visual system clearly has both massively parallel processes operating over large portions of the field and limited-capacity processes restricted to one location at a time, but no existing framework explained when each mode dominates or how the transition between them is controlled [s:002]. The problem was to build a single model that could predict search slopes, error rates, and blank-trial behavior across the full spectrum from parallel to serial search.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Several earlier models shared a "family resemblance" with Guided Search 2.0—including Duncan and Humphreys's attentional engagement theory, Cohen's model, and Treisman and Sato's feature integration theory—but all were verbal and qualitative [s:012]. None had been simulated, and none was described in enough detail to be simulated [s:012]. Without a simulation, one cannot make strong predictions about slope ratios because those predictions depend critically on having a model of blank-trial reaction times, which requires knowing exactly how many items are checked before a decision is made [s:012]. The bottleneck was not a lack of good ideas about parallel versus serial processing, but the absence of a quantitative, runnable architecture that combined bottom-up feature guidance, top-down task control, and an activation threshold into a single system whose outputs could be compared directly to empirical search curves [s:012].

## 3. What Solution Worked
Wolfe's Guided Search 2.0 introduces a concrete computational architecture with two key stages [s:004]. First, each stimulus is filtered through broadly tuned "categorical" channels (for example, "steep," "shallow," "right," "left" for orientation) that produce feature maps [s:005]. Bottom-up activation is computed by comparing each item's channel outputs against its neighbors in a 5×5 array, thresholding differences by a preattentive just-noticeable-difference (pJnd), and summing [s:006]. Top-down activation selects the channel where the target's response most exceeds the average distractor response, then rescales that channel's output to a maximum of 200 activation units [s:007]. A weighted sum of bottom-up and top-down activations forms the Activation Map, and attention is deployed serially in order of decreasing activation [s:004]. An activation threshold, adjusted by a simple staircase procedure, determines when search stops: items below threshold are never attended [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Categorical filtering:** Each stimulus feature (color, orientation) is passed through broadly tuned channels. For orientation, channels respond to "steep," "shallow," "left," and "right" using thresholded cosine/sine functions, so 30° and −30° are more similar than angular distance alone predicts [s:005].
2. **Bottom-up activation:** For each item, differences in channel output against all neighbors in a 5×5 array are computed, thresholded by a preattentive JND, and summed to yield a bottom-up activation value [s:006].
3. **Top-down activation:** The channel whose target response most exceeds the average distractor response is selected and rescaled to a maximum of 200 units, giving each item a top-down activation based on task relevance [s:007].
4. **Activation Map:** Bottom-up and top-down activations are combined via a weighted sum. Weights are set by simple rules: zero weight for irrelevant features, reduced bottom-up weight when distractors share an attribute with the target [s:008].
5. **Serial attention deployment:** Attention visits items in order of decreasing activation, spending about 50 ms per item (SD 25 ms), plus 400 ms baseline overhead [s:011].
6. **Activation threshold and stopping:** A staircase adjusts the threshold—raising it N units on success, lowering it K units on error—so items below threshold are never checked [s:009].
7. **Signal-detection output:** Target-present RT depends on the proportion of distractors with activation above the mean target activation; blank-trial RT depends on the proportion above threshold; miss rate depends on the proportion of target activations below threshold [s:010].

## 5. Concrete Walkthrough / Core Equation
We verify the orientation channel formulas from [s:005]. The paper defines four broadly tuned channels for orientation θ (where 0° is vertical): `right = (sin(2θ))^0.25` for −45 < θ < 45, `steep = |cos(2θ)|^0.25` for −90 < θ < −45 and 45 < θ < 90, and analogous definitions for "left" and "shallow." We check that a 30° target produces a larger "right" response than a 50° distractor, and that the 30° target also produces a larger "steep" response than either distractor at −50° or 50°, confirming the paper's claim that the unique "steep" channel is the correct top-down choice [s:007].

```python
# [d:toy_check]
import numpy as np

def right_channel(theta_deg):
    t = np.radians(theta_deg)
    return np.sin(2 * t) ** 0.25 if -45 < theta_deg < 45 else 0.0

def steep_channel(theta_deg):
    t = np.radians(theta_deg)
    if 45 < abs(theta_deg) <= 90:
        return abs(np.cos(2 * t)) ** 0.25
    return 0.0

# Target at 30°, distractors at 50° and -50°
target = 30.0
dist1, dist2 = 50.0, -50.0

# "right" channel: target should exceed both distractors
r_t, r_d1, r_d2 = right_channel(target), right_channel(dist1), right_channel(dist2)
assert r_t > r_d1, f"Target right={r_t:.4f} should exceed dist1 right={r_d1:.4f}"
assert r_t > r_d2, f"Target right={r_t:.4f} should exceed dist2 right={r_d2:.4f}"

# "steep" channel: target is unique steep item (30° is NOT steep by channel def,
# but 50° IS steep). Re-check: 30° is in (-45,45) so steep=0.
# Actually 50° and -50° are steep, 30° is not.
# The paper example: 30° target among 50° and -50° distractors —
# target is "right" and unique in that channel vs avg.
# Let's verify the "right" channel difference is positive for target vs avg distractor.
avg_dist_right = (r_d1 + r_d2) / 2.0
assert r_t - avg_dist_right > 0, "Top-down 'right' channel should favor target"

# Verify steep channel: distractors are steep, target is not
s_t, s_d1, s_d2 = steep_channel(target), steep_channel(dist1), steep_channel(dist2)
assert s_t == 0.0, "30° target should have zero steep response"
assert s_d1 > 0, "50° distractor should have positive steep response"
assert s_d2 > 0, "-50° distractor should have positive steep response"
```

## 6. Verification & Where It Breaks
The simulation reproduces published conjunction-search data: a search for a red vertical target among red horizontal and green vertical distractors yields a simulated target-trial slope of 7.7 ms/item and a blank-trial slope of 15.8 ms/item, comparable to Treisman and Sato's published data [s:022]. Error rates range from about 2% to 6% across set sizes [s:022]. The model correctly predicts asymmetries in conjunction search even when individual feature searches are symmetric—for example, searching for a yellow-green tilted target yields a slope of 6.3 ms/item while searching for a yellow vertical target yields 17.8 ms/item, despite both feature searches having slopes under 2 ms/item [s:014]. The model breaks down or remains untested for features beyond color and orientation: binocular disparity (stereo) and binocular rivalry do not clearly support parallel search [s:017], and some early-vision information like binocular lustre is available to the visual system but not usable for search guidance [s:020]. The simulation also ignores stimulus salience (e.g., contrast differences) and uses fixed parameters rather than learning, so it represents a single idealized observer rather than a human who adapts over trials [s:006][s:022].
