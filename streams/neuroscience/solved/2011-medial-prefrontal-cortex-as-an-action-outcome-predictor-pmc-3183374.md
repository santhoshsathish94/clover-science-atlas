---
schema_version: '2.1'
id: PMC-3183374
kind: solved_problem
title: Medial prefrontal cortex as an action-outcome predictor
year: 2011
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: dd967d2d71cbd02291bf2039301f38c31086fe5bd989c4e65b9af924a9ac13d7
raw_observation:
  what_was_getting_in_the_way: Multiple competing theories—conflict detection, error monitoring, reward
    prediction, value prediction—each claimed to explain mPFC function, but no single mechanism could
    account for findings across human ERP/fMRI studies and monkey single-unit neurophysiology simultaneously
    [s:002].
  what_changed: The authors generalized standard scalar reinforcement learning into a vector-valued prediction-error
    framework where each possible outcome gets its own prediction channel, and the key signal is the unexpected
    non-occurrence of a predicted outcome rather than conflict or undesirability per se [s:004][s:006].
  what_moved: A single negative surprise signal ω_N reproduced error effects, conflict effects, ERN amplitude,
    N2 speed-accuracy tradeoffs, monkey reward-prediction neuron firing, and environmental volatility
    tracking—all from one parameter set fit only to behavioral data (r = 0.96, t(1,6) = 27.17, p = 0.00021)
    [s:012][s:024][s:036].
one_sentence_insight: mPFC does not detect conflict or errors as special categories; it computes the gap
  between what outcome was predicted and what actually happened, firing most when a predicted outcome
  fails to appear.
the_trick: Replace scalar reward prediction error with a vector of outcome-specific prediction errors,
  then rectify the negative component (predicted-but-absent) to yield ω_N, which naturally scales with
  prediction strength. This rectification means the signal is larger when errors are less expected, explaining
  why error signals reverse when error rate exceeds 50%.
counterfactual: Without vector-valued predictions, a scalar model cannot distinguish "unexpected error"
  from "expected error" and therefore cannot reproduce the reversal of error effects when error rate exceeds
  50% [s:021]. It also cannot account for monkey single-unit recordings showing precisely timed outcome
  predictions rather than mere conflict [s:016].
enabling_conditions:
- Vector-valued outcome predictions (one V_i per possible outcome, not a single scalar V)
- Rectification of negative prediction error (max(V_i − O_i, 0)) to isolate unexpected non-occurrence
- Tapped delay chains to represent timed outcome predictions, not just scalar values
- Separation of Actor (response generation) from Critic (outcome prediction and surprise computation)
- Learning rate modulation by surprise magnitude (large ω_N reduces learning in stable environments)
problem_structure:
  objects: Discrete response-outcome conjunctions S_i, vector-valued outcome predictions V_i, actual outcome
    indicators O_i, stimulus-response mapping weights W_S, and tapped delay chain states X_jk tracking
    elapsed time since stimulus onset.
  unknown: The single neural computation that simultaneously explains error-related negativity, conflict
    effects, error likelihood scaling, monkey reward-prediction neuron firing, and volatility tracking
    from one parameter set.
  constraints: Predictions must be vector-valued (one per outcome), temporally precise (tapped delay chains),
    and the surprise signal must be rectified to capture only unexpected non-occurrence. The model must
    reproduce both human behavioral data and qualitative neurophysiology predictions from a single fit.
  objective: Identify a prediction-error signal ω_N that, when computed from vector-valued outcome predictions,
    reproduces all known mPFC activity patterns across tasks, species, and recording modalities without
    post-hoc fitting.
  regime: Discrete trial-based tasks with known outcome spaces (two-outcome change signal tasks, flanker
    tasks, two-arm bandits); behavioral data from human ERP/fMRI and monkey single-unit recordings.
  invariants: The rectified negative surprise ω_N = Σ_i max(V_i − O_i, 0) is always non-negative; it scales
    with prediction strength (larger V_i for a failed outcome yields larger ω_N); and it reverses direction
    when outcome probabilities cross 50%, matching empirical reversal of error effects.
failed_attempts:
- approach: Scalar reinforcement learning prediction error (single δ = r_{t+1} + γV_{t+1} − V_t)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard RL collapses all outcomes into one scalar value signal, making it impossible
    to represent multiple simultaneous outcome predictions or distinguish unexpected from expected errors
    [s:005][s:006].
  span: s:005
- approach: Response conflict detection model (mPFC detects competition between incompatible response
    channels)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Monkey data showed ACC neurons encoding specific action-outcome relationships rather
    than response competition, and the conflict model could not account for single-unit recordings showing
    precisely timed outcome predictions [s:016][s:017].
  span: s:017
- approach: Error likelihood prediction (mPFC signals probability of error occurrence)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Scalar models predict error signals proportional to error undesirability, yet human data
    showed error signals proportional to error unexpectedness, with the signal reversing when errors became
    more likely than correct responses [s:013][s:021].
  span: s:013
- approach: Environmental volatility tracking (mPFC tracks how volatile the environment is)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Volatility accounts explained some ACC data but could not simultaneously handle vector-valued
    outcome predictions, temporal precision of expected outcomes, and the distinction between unexpected
    versus merely undesired events [s:022].
  span: s:022
operator_interface:
  requires:
  - A finite enumerable set of mutually exclusive outcome types per decision step
  - A learnable stimulus-to-outcome mapping (actor) with observable feedback per trial
  - Temporal resolution sufficient to track predicted vs actual outcome timing within a trial
  produces:
  - A rectified negative-surprise signal ω_N that scales with prediction confidence, not outcome desirability
  - A unified scalar signal that simultaneously accounts for error monitoring, conflict detection, and
    reward prediction phenomena
  - Environment-volatility-sensitive learning-rate modulation from a single surprise channel
  conflicts_with:
  - Tasks with continuous or hierarchically structured outcome spaces where discrete enumeration is infeasible
  - Environments where rare-event rapid adaptation is required (surprise-suppresses-learning rule becomes
    maladaptive)
  - Systems where outcome predictions must interact with value representations in a different neural/computational
    substrate (e.g., stimulus-value vs action-value dissociation)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: vector_outcome_surprise_rectification
  abstract_form: 'Replace a single scalar prediction-error channel with a vector of outcome-specific prediction
    channels, then compute a rectified negative-surprise signal as the sum of positive parts of (predicted
    − actual) across all outcome channels, yielding a single scalar that fires proportionally to the confidence
    of a failed prediction rather than to the undesirability of the realized outcome.

    '
  before_state: 'A prediction system maintains one scalar expected-value estimate V that collapses all
    possible outcomes into a single number. The resulting scalar prediction error δ = r + γV'' − V conflates
    "unexpected error" with "expected error" and cannot distinguish multiple simultaneous outcome predictions.
    Competing theories (conflict, error monitoring, reward prediction) each explain a subset of observations
    but none accounts for the full pattern.

    '
  obstacle: 'A scalar prediction channel cannot represent the joint probability distribution over multiple
    mutually exclusive outcomes, so it cannot differentiate a strongly predicted outcome that fails to
    occur from a weakly predicted outcome that does occur. This collapse makes it impossible to reproduce
    the empirical fact that signal amplitude scales with outcome unexpectedness rather than outcome undesirability,
    and it forces each phenomenon (error effects, conflict effects, reward prediction, volatility tracking)
    to be explained by a separate mechanism.

    '
  transformation: '(1) Expand the scalar value V into a vector V_i, one entry per discrete outcome i,
    each representing the predicted probability and timing of a specific outcome. (2) On each trial, compute
    the rectified negative surprise ω_N = Σ_i max(V_i − O_i, 0), which is nonzero only for outcomes predicted
    but not realized. (3) Compute the rectified positive surprise ω_P = Σ_i max(O_i − V_i, 0) for outcomes
    realized but not predicted. (4) Use ω_N and ω_P to modulate learning rates: high ω_N suppresses learning
    (stable environment), low ω_N permits learning (volatile environment).

    '
  invariant_exploited: 'The rectification operator max(·, 0) enforces a sign-asymmetry invariant: only
    the gap between a strong prediction and its non-occurrence contributes to the surprise signal. This
    guarantees that the signal amplitude is proportional to prediction confidence (not outcome valence),
    which is the invariant that unifies apparently distinct phenomena—error monitoring, conflict detection,
    reward prediction, and volatility tracking—under a single computation.

    '
  cost_paid: 'The vector-valued representation requires O(|I|) prediction channels and O(|I|) weight updates
    per trial, where |I| is the number of discrete outcome types, replacing a single scalar channel. The
    architecture also requires a tapped delay chain to track temporal predictions, adding temporal-resolution
    parameters. The discrete-outcome assumption limits scalability to continuous or hierarchically structured
    outcome spaces.

    '
  preconditions:
  - Outcomes must be enumerable as a finite set of discrete, mutually exclusive types per decision step
  - The agent must receive outcome feedback on every trial (no delayed or partial feedback)
  - Outcome probabilities must be learnable from stimulus-response mappings (i.e., the task has consistent
    contingency structure)
  - Temporal dynamics of outcomes must be trackable within a trial window (delay chains or equivalent
    temporal basis)
  failure_modes:
  - In continuous or infinite outcome spaces, the discrete vector V_i cannot be maintained without arbitrary
    discretization
  - When rare events must trigger rapid learning, the surprise-suppresses-learning rule (high ω_N reduces
    learning rate) becomes maladaptive
  - The model does not account for interactions with separate value-learning systems (e.g., stimulus-value
    vs action-value dissociation in different brain regions)
  - If outcome predictions are systematically biased (e.g., chronic over-prediction), the rectified ω_N
    saturates and loses discriminative power
sources:
- id: PMC-3183374
  title: Medial prefrontal cortex as an action-outcome predictor
  url: https://doi.org/10.1038/nn.2921
solves:
- P-medial-prefrontal-cortex-as-an-action-outcome-predictor
uses:
- scalar-reinforcement-learning
- temporal-difference-learning
breaks_obstacle:
- single-outcome-category-neglect
- competing-theory-fragmentation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c57f63736739
  domain_engineer:
    role: eng-15
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 56.53
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-15
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Multiple competing theories (conflict detection, error monitoring, reward prediction, value prediction) all claimed to explain mPFC function, but no single mechanism could account for findings across human ERP/fMRI studies and monkey single-unit neurophysiology simultaneously [s:002].
- **What Changed:** The authors generalized standard scalar reinforcement learning into a vector-valued prediction-error framework where each possible outcome gets its own prediction channel, and the key signal is the *unexpected non-occurrence* of a predicted outcome rather than conflict or undesirability per se [s:004][s:006].
- **What Moved:** A single negative surprise signal ω_N reproduced error effects, conflict effects, ERN amplitude, N2 speed-accuracy tradeoffs, monkey reward-prediction neuron firing, and environmental volatility tracking—all from one parameter set fit only to behavioral data [s:012][s:024].
- **One-Sentence Insight:** mPFC does not detect conflict or errors as special categories; it computes the gap between what outcome was predicted and what actually happened, and fires most when a predicted outcome fails to appear [s:004].
- **The Trick:** Replace scalar reward prediction error with a vector of outcome-specific prediction errors, then rectify the negative component (predicted-but-absent) to yield ω_N, which naturally scales with prediction strength and explains why error signals are larger when errors are less expected [s:006][s:013].
- **Counterfactual:** Without vector-valued predictions, a scalar model cannot distinguish "unexpected error" from "expected error" and therefore cannot reproduce the reversal of error effects when error rate exceeds 50% [s:021].

## 1. What Was the Problem?
The medial prefrontal cortex, especially anterior cingulate cortex, showed activity in dozens of cognitive tasks, but no single theory explained all the patterns [s:002]. Early ERP work identified the error-related negativity (ERN)—a scalp negative deflection larger on error trials than correct trials [s:014]. Neuroimaging reinterpreted this as response conflict detection, but monkey neurophysiology found reward and error prediction signals instead of pure conflict [s:002]. Theories proliferated: discrepancy detection, error likelihood prediction, environmental volatility tracking, action-value prediction [s:002]. Each theory explained some data but failed on others. For instance, the conflict model could not account for single-unit recordings in monkey ACC showing precisely timed outcome predictions [s:016], and scalar reinforcement learning models could not explain why mPFC activity scaled with error *likelihood* rather than just error occurrence [s:013]. The core problem was that mPFC appeared to serve multiple functions simultaneously, and competing frameworks treated these as separate phenomena rather than manifestations of one computation [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Standard reinforcement learning computes a single scalar prediction error δ = r_{t+1} + γV_{t+1} − V_t, collapsing all outcomes into one value signal [s:005]. This scalar approach cannot represent multiple simultaneous outcome predictions—say, "I predict a correct response with probability 0.9 and an error with probability 0.1"—because it merges them into one expected value [s:006]. The conflict model assumed mPFC detects competition between incompatible response channels, but monkey data showed ACC neurons encoding specific action-outcome relationships rather than response competition [s:017]. Furthermore, scalar models predict error signals proportional to error *undesirability*, yet human data showed error signals proportional to error *unexpectedness*: when errors became more likely than correct responses, the "error" signal reversed, with correct trials producing larger mPFC activation [s:021]. No prior model could simultaneously handle vector-valued outcome predictions, temporal precision of expected outcomes, and the distinction between unexpected versus merely undesired events [s:006][s:022].

## 3. What Solution Worked
The Predicted Response-Outcome (PRO) model generalizes temporal difference learning by making all prediction variables vector-valued: instead of one scalar V, the model maintains V_i for each possible outcome i [s:006][s:030]. Each V_i represents the predicted probability and timing of a specific response-outcome conjunction (e.g., "go response + correct outcome") [s:028]. The critical innovation is computing two surprise signals per outcome: ω_P (positive surprise = unexpected occurrence) and ω_N (negative surprise = unexpected non-occurrence), calculated as rectified differences between predicted value V_i and actual outcome O_i [s:034]. The negative surprise ω_N = Σ_i ⌊V_i − O_i⌋_+ fires maximally when a strongly predicted outcome fails to appear [s:014]. This signal modulates learning rates: large ω_N reduces learning in stable environments, while small ω_N increases learning during volatility [s:034]. The model architecture separates an Actor (generates responses via stimulus-response mappings) from a Critic (computes outcome predictions and surprise signals), with the Critic indirectly controlling the Actor by modulating which outcome predictions are learned [s:027].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Outcome Representation Module** learns to associate task stimuli D_j with response-outcome conjunctions S_i via weights W_S, updated by prediction error modulated by surprise [s:029].
2. **Critic Module** computes timed predictions V_i using tapped delay chains X_jk that track elapsed time since stimulus onset, with weights U_ijk updated via vector temporal difference error δ_i [s:030][s:031].
3. **Actor Module** generates motor responses C_i through excitatory inputs E_i from task stimuli and inhibitory inputs I_i from outcome predictions S_k that suppress likely-error responses [s:032][s:033].
4. **Negative surprise ω_N** is computed as the rectified positive part of (V_i − O_i), meaning it fires only when predicted outcomes exceed actual outcomes [s:034].
5. In the **change signal task**, the model reproduced error effects (larger ω_N on error trials), conflict effects (larger ω_N on change trials), and error likelihood effects (stronger ω_N when errors were less expected) using a single parameter set fit to human behavioral data [s:013][s:036].
6. The model **simulated the ERN** as the negative surprise signal during a trial, matching both the waveform and the finding that ERN amplitude scales with error unexpectedness [s:014].
7. **Monkey single-unit data** showed reward-prediction neurons with activity rising before expected reward delivery and suppressed when reward occurred as predicted—exactly matching the model's ω_N and ω_P signals [s:016].
8. In the **flanker task with reversed error rates** (errors more frequent than correct responses), the model predicted—and human data confirmed—a reversal of the error effect, with correct trials showing larger mPFC activation than error trials [s:021].
9. The **2-arm bandit task** showed that ω_N increases during environmental volatility (frequent contingency reversals), matching Bayesian volatility accounts of ACC function [s:019][s:020].
10. The model's **N2 ERP component** emerged naturally as a positive correlation with reaction time, because longer RTs mean longer periods where predicted correct outcomes remain unfulfilled [s:015].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified two-outcome scenario: the model predicts a correct response (outcome 1) with V_1 = 0.8 and an error (outcome 2) with V_2 = 0.2 [d:toy_check]. On a trial where a correct response occurs, O_1 = 1 and O_2 = 0. The negative surprise for outcome 1 is ⌊0.8 − 1⌋_+ = ⌊−0.2⌋_+ = 0 (prediction exceeded outcome, no negative surprise). For outcome 2, ⌊0.2 − 0⌋_+ = 0.2 (predicted error did not occur, moderate negative surprise). On an error trial where O_1 = 0 and O_2 = 1, outcome 1 yields ⌊0.8 − 0⌋_+ = 0.8 (strong prediction of correct response failed), while outcome 2 yields ⌊0.2 − 1⌋_+ = 0. This asymmetry explains why error trials produce larger mPFC signals when errors are unexpected [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two-outcome prediction scenario
V = np.array([0.8, 0.2])  # predicted values for correct, error
O_correct = np.array([1.0, 0.0])  # actual outcome: correct response
O_error = np.array([0.0, 1.0])    # actual outcome: error response

# Negative surprise: ω_N = Σ_i max(V_i - O_i, 0)
omega_N_correct_trial = np.sum(np.maximum(V - O_correct, 0))
omega_N_error_trial = np.sum(np.maximum(V - O_error, 0))

# Verify: error trial yields larger negative surprise when correct is more predicted
assert omega_N_error_trial > omega_N_correct_trial, "Error trial should show larger ω_N"
assert np.isclose(omega_N_error_trial, 0.8), "Expected ω_N = 0.8 for error trial"
assert np.isclose(omega_N_correct_trial, 0.2), "Expected ω_N = 0.2 for correct trial"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model was fit to human behavioral data from the change signal task (reaction times and error rates across 8 conditions), achieving a correlation of r = 0.96 between human and model reaction times (t(1,6) = 27.17, p = 0.00021) [s:036]. Error rates matched human performance: 52.03% in high error likelihood and 5.2% in low error likelihood conditions [s:036]. Crucially, all ERP, fMRI, and single-unit neurophysiology predictions were qualitative predictions from this single parameter set, not post-hoc fits [s:012][s:035]. The model successfully predicted the reversal of error effects when error rates exceeded 50%, a finding that directly challenges conflict and error-monitoring accounts [s:021]. However, the model has not yet been tested on the prediction that outcomes occurring at unexpected *times* (even if the outcome itself is predicted) should increase ACC activity [s:022]. The architecture assumes discrete response-outcome conjunctions, which may not scale to tasks with continuous or hierarchical outcome spaces. The learning rate modulation via ω_P and ω_N assumes that surprise should reduce learning in stable environments, but this may not hold for tasks requiring rapid adaptation to rare events [s:034]. Finally, the model treats mPFC as computing outcome predictions, but does not address how these predictions interact with other prefrontal regions like orbitofrontal cortex, which signals stimulus values rather than action values [s:003].
