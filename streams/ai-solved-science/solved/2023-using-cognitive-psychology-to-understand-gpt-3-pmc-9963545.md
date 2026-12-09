---
schema_version: '2.1'
id: PMC-9963545
kind: solved_problem
title: Using cognitive psychology to understand GPT-3
year: 2023
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 127b00719e9d79926468e1dfce3509dc383a8b8a0ed7bda8657c6117ed39f695
one_sentence_insight: GPT-3, trained only to predict next words, passes many classic
  cognitive-psychology experiments at or above human level, yet small prompt tweaks
  and lack of directed exploration expose sharp reasoning limits.
the_trick: Treat GPT-3 as an experimental participant in carefully designed psychological
  paradigms—both canonical vignette-based scenarios and procedurally generated task-based
  experiments—rather than measuring it only by benchmark accuracy scores. This dual
  approach lets researchers probe not just whether GPT-3 gets the right answer but
  how it arrives at it, revealing cognitive biases, exploration strategies, and causal-reasoning
  gaps invisible to accuracy-only evaluation.
counterfactual: Without the cognitive-psychology lens, evaluation remains stuck on
  benchmark accuracy scores that become meaningless once models exceed human performance
  on standard datasets. Knowing what a model can do tells you nothing about how it
  does it, leaving its internal reasoning mechanisms completely opaque.
enabling_conditions:
- GPT-3 large enough (175B parameters, hundreds of billions of training words) to
  engage with canonical psychology paradigms meaningfully
- Availability of both vignette-based and procedurally generated task-based experimental
  designs from cognitive psychology
- Deterministic decoding (temperature 0) enabling reproducible single-shot responses
  for vignette probes
- Log-odds ratio and logistic-regression analytical tools from psychology to quantify
  biases and exploration strategies
- Procedurally generated stimuli (e.g., 13,000+ gamble problems) to sidestep prompt-sensitivity
  confounds in task-based experiments
problem_structure:
  objects: Canonical cognitive-psychology paradigms (vignettes like the Linda problem,
    Wason's card selection, CRT; tasks like multiarmed bandits, two-step decision
    tasks, causal-reasoning scenarios) and procedurally generated stimulus sets presented
    as text prompts to a large language model.
  unknown: The mapping from GPT-3's text-prediction mechanism to its underlying cognitive
    strategy—whether it uses model-based vs. model-free reinforcement learning, directed
    vs. random exploration, normative vs. biased causal inference, and which human
    cognitive biases it replicates.
  constraints: GPT-3 is accessed only via text prompts (no weight inspection); vignette
    responses are fragile to minor rewordings; procedurally generated tasks avoid
    prompt leakage but still depend on prompt format; temperature-0 decoding ensures
    determinism but does not guarantee robustness.
  objective: Identify which canonical human cognitive phenomena GPT-3 reproduces,
    which it fails to reproduce, and what internal mechanisms (exploration type, learning
    model, causal-graph usage) underlie its behavior across diverse reasoning paradigms.
  regime: Post-training-evaluation regime where model performance on standard benchmarks
    already exceeds human level, making accuracy-only metrics uninformative; the analysis
    operates at the level of qualitative behavioral signatures rather than aggregate
    scores.
  invariants: The normative structure of each psychological paradigm (e.g., correct
    answer to Wason's task, optimal regret in bandit tasks, normative causal-inference
    rules) remains fixed; the statistical tests (log-odds ratios, logistic regressions,
    chi-squared) used to detect biases and exploration strategies are invariant across
    model variants.
failed_attempts:
- approach: Performance-based benchmark evaluation (accuracy on standard datasets)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: As models surpass human-level scores on most standard tasks, purely
    performance-based evaluation becomes less meaningful because knowing what a model
    can do tells you nothing about how it does it, and accuracy scores saturate without
    revealing internal mechanisms.
  span: s:006
- approach: Vignette-based probing alone (canonical psychology scenarios as text prompts)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: GPT-3 may have encountered identical scenarios in training data,
    and its responses are extremely fragile to marginally changing the vignette text—simply
    reordering options or swapping a single word can cause wildly different answers,
    making results unreliable.
  span: s:007
operator_interface:
  requires:
  - A black-box sequential predictor whose internal decision process is opaque
  - A library of canonical diagnostic paradigms with known normative solutions and
    known human behavioral signatures
  - Ability to generate procedurally varied stimuli to control for memorization of
    specific instances
  produces:
  - A behavioral fingerprint decomposing the predictor's strategy into distinct cognitive
    sub-processes (e.g., random vs. directed exploration, model-based vs. model-free
    control)
  - Detection of systematic biases that mirror or diverge from known human cognitive
    biases
  - Identification of specific failure boundaries invisible to aggregate accuracy
    metrics
  conflicts_with:
  - When the predictor has memorized the exact diagnostic stimuli from training data,
    vignette-based probes become uninformative
  - When the diagnostic paradigm requires active directed exploration or causal-graph
    reasoning, the predictor may fail uniformly, yielding no gradient of information
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce an opaque evaluation problem ("does system S exhibit general
    reasoning?") to a set of pre-existing, well-characterized diagnostic paradigms
    from a different domain, each with known normative solutions and known behavioral
    signatures, thereby importing a mature measurement toolkit into an otherwise unmeasurable
    space.

    '
  before_state: 'A black-box system whose internal decision process is inaccessible,
    evaluated only by aggregate accuracy on benchmark datasets. When accuracy saturates
    above the human ceiling, the evaluation metric loses discriminative power and
    reveals nothing about the mechanism of performance.

    '
  obstacle: 'Aggregate performance metrics become uninformative once a system exceeds
    the human baseline on standard tasks; knowing *what* a system can do tells nothing
    about *how* it does it, and the internal mechanism remains opaque.

    '
  transformation: 'Map each evaluation question onto a canonical diagnostic paradigm
    from an external domain (cognitive psychology), where normative solutions, known
    human biases, and established experimental controls (vignette vs. procedurally
    generated stimuli) already exist. Run the system through these paradigms and apply
    the domain''s analytical tools (log-odds ratios, logistic regressions, model-based
    vs. model-free decomposition) to decompose behavior into sub-processes.

    '
  invariant_exploited: 'The invariance of cognitive architecture signatures across
    substrates: if a system''s behavior can be decomposed into the same latent sub-processes
    (e.g., random vs. directed exploration, model-based vs. model-free control) that
    the external domain''s analytical framework was designed to detect, then that
    framework''s measurement apparatus transfers directly.

    '
  cost_paid: 'Vignette-based probes are fragile to surface-form perturbations (option
    reordering, synonym substitution) because the system may have memorized exact
    training instances; procedurally generated stimuli mitigate this but require paradigm-specific
    engineering effort. The approach also requires domain expertise to select and
    adapt appropriate diagnostic paradigms, and results are interpretive rather than
    constitutive—they reveal behavioral signatures but not internal weights or circuits.

    '
  preconditions:
  - A library of diagnostic paradigms with known normative solutions and characterized
    human behavioral signatures exists in an external domain
  - The system under test can be prompted or conditioned to produce responses on these
    paradigms
  - Stimuli can be procedurally varied to control for memorization of specific instances
  failure_modes:
  - The system has memorized the exact diagnostic stimuli, making vignette probes
    uninformative and requiring procedurally generated alternatives
  - The system fails uniformly on a paradigm (e.g., lacks directed exploration entirely),
    yielding a flat signal with no gradient to decompose
  - The system's failure mode is sensitive to surface-form perturbations (option order,
    phrasing), conflating genuine cognitive limitations with prompt fragility
  - The external domain's analytical framework assumes agency or goal-directedness
    that the system does not possess, leading to over-interpretation of behavioral
    signatures
sources:
- id: PMC-9963545
  title: Using cognitive psychology to understand GPT-3
  url: https://doi.org/10.1073/pnas.2218523120
solves:
- P-using-cognitive-psychology-to-understand-gpt-3
uses:
- benchmark-accuracy-evaluation
- vignette-based-probing
- procedurally-generated-task-paradigms
breaks_obstacle:
- performance-metric-ceiling-when-model-exceeds-human-level
- opaque-internal-mechanism-of-large-sequence-predictor
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 9cd07c2515f9
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 60.25
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-13
    box: BoxD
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** GPT-3, trained only to predict the next word, can solve many canonical cognitive psychology experiments at or above human level, but small prompt perturbations and the absence of directed exploration reveal sharp limits in its reasoning [s:002][s:003].
- **The Trick:** Treat GPT-3 as a participant in carefully designed psychological experiments—using vignette-based and procedurally generated task-based paradigms—to go beyond mere performance metrics and demystify *how* the model solves reasoning problems [s:006][s:007].
- **Counterfactual:** Without this cognitive-psychology lens, evaluation would remain stuck on benchmark accuracy scores, which become less meaningful as models exceed human performance on standard datasets [s:006].

## 1. What Was the Problem?
Large language models like GPT-3 (175 billion parameters, trained on hundreds of billions of words) can produce human-like text, write code, play chess, and solve university-level math problems [s:004][s:005]. Yet understanding *how* they achieve these feats remained opaque. Pure performance-based evaluation—measuring accuracy on benchmark datasets—becomes less informative as models surpass human-level scores on most standard tasks [s:006]. The core question was: can we use tools from cognitive psychology to genuinely evaluate whether these models show general intelligence or merely pattern-match? [s:004][s:005]. The authors needed a methodology that could disentangle different ways a task is solved, detect cognitive biases, and reveal the internal mechanisms behind GPT-3's behavior, not just its outputs [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior evaluation protocols relied on performance-based analyses—accuracy on standard benchmark datasets—but this approach hits a wall when models already perform above the human level in the majority of tasks, making purely performance-based evaluation less meaningful as time progresses [s:006]. Moreover, knowing *what* a model can do tells you nothing about *how* it does it. To understand the full complexity of behavior, it is crucial to demystify how large language models solve challenging reasoning problems, which is exactly the purpose for which psychological experiments were designed [s:006]. Additionally, vignette-based probes alone are flawed: GPT-3 may have encountered identical scenarios in training data, and its responses can be tampered with by marginally changing the vignette text [s:007][s:016].

## 3. What Solution Worked
The authors treated GPT-3 as a participant in psychological experiments, running two complementary approaches: (1) twelve canonical vignette-based scenarios from cognitive psychology, and (2) four procedurally generated task-based experiments (decisions from descriptions, horizon task, two-step task, causal reasoning) [s:007][s:017]. GPT-3 solved many vignette tasks reasonably well—six of twelve correctly, all in human-like ways—but adversarial perturbations caused vastly different responses [s:011][s:016]. In task-based experiments, GPT-3 outperformed humans in the multiarmed bandit horizon task (M = 2.72, SD = 5.98 vs. M = 3.24, SD = 10.26; t(38878) = −5.03, P < .001) [s:028], showed signatures of model-based reinforcement learning in the two-step task [s:036], but failed at causal reasoning when the causal structure changed [s:041]. The cognitive-psychology toolkit thus revealed both strengths and critical gaps invisible to accuracy-only benchmarks [s:003].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Vignette-based probing:** Twelve canonical scenarios (Linda problem, cab problem, Wason's card selection, CRT, Blicket experiment, etc.) were entered as prompts into GPT-3 via the OpenAI API using the "Davinci" model at temperature 0 for deterministic responses [s:008][s:009]. GPT-3 answered six correctly and made human-like mistakes on the rest, but adversarial rewordings (e.g., changing option order in Wason's task) caused wildly different answers [s:011][s:016].
2. **Decisions from descriptions:** Over 13,000 procedurally generated gamble problems were presented. Only "Davinci" solved them above chance (t(29134) = −16.85, P < .001), though it did not reach human-level performance (t(29134) = −11.50, P < .001) [s:018]. Log-odds ratio analysis revealed GPT-3 exhibited three of six human cognitive biases: framing effect, certainty effect, and overweighting bias [s:023].
3. **Horizon task (multiarmed bandit):** GPT-3 integrated noisy reward samples and achieved significantly lower overall regret than humans [s:028]. Logistic regression showed rudimentary random exploration (β = 0.18 ± 0.01, z = 14.48, P < .001) but no strategic horizon sensitivity (β = −0.02 ± 0.02, z = −1.47, P = .14) and no directed exploration (β = −0.15 ± 0.27, z = −0.56, P = .58) [s:030][s:031].
4. **Two-step task:** GPT-3 decreased its first-stage action repetition after finding treasures through a rare transition (χ²(1, N = 1984) = 36.53, P < .001), indicating deliberate model-based learning rather than habitual model-free reinforcement [s:036].
5. **Causal reasoning:** GPT-3 matched normative interventional inferences in the common-cause condition but failed in the causal-chain condition, making identical predictions regardless of causal structure—suggesting it could not incorporate causal-graph information into its inference [s:041].

## 5. Concrete Walkthrough / Core Equation
The horizon task distinguishes directed from random exploration by examining first free-choice decisions under equal vs. unequal information conditions [s:027]. In the equal-information condition, choosing the lower-mean option signals random exploration; in the unequal-information condition, choosing the less-observed option signals directed exploration [s:027]. We verify the log-odds ratio computation used to quantify these biases: a positive log-odds ratio indicates the presence of a bias [s:023].

```python
# [d:toy_check]
import numpy as np

# Log-odds ratio: quantifies whether a cognitive bias is present.
# If p_F is the probability of choosing option F in one framing,
# and p_F2 is the probability in the alternative framing,
# the log-odds ratio = log(p_F / (1 - p_F)) - log(p_F2 / (1 - p_F2)).
# A positive value means the bias is present.

# Example: framing effect — GPT-3 chose option F with p=0.70 in gain frame,
# and p=0.45 in loss frame (hypothetical fixed values for verification).
p_gain = 0.70
p_loss = 0.45

log_odds_gain = np.log(p_gain / (1 - p_gain))
log_odds_loss = np.log(p_loss / (1 - p_loss))
lor = log_odds_gain - log_odds_loss

# Positive log-odds ratio => framing bias present (gain frame preferred)
assert lor > 0, "Framing bias should yield positive log-odds ratio"
# Verify exact value
expected = np.log(0.70 / 0.30) - np.log(0.45 / 0.55)
assert np.isclose(lor, expected, atol=1e-12), "Log-odds ratio mismatch"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The cognitive-psychology approach successfully revealed both GPT-3's strengths and its limitations across five distinct paradigms [s:003]. However, vignette-based results are fragile: simply reordering options in Wason's card selection task from "A, K, 4, and 7" to "4, 7, A, and K" caused GPT-3 to suggest turning around "A" and "K" instead of the correct "A" and "7" [s:016]. Changing "The bat costs $1.00 more than the ball" to "The bat costs $1.00 more than the bat" also produced nonsensical answers [s:016]. The task-based experiments sidestepped these prompt-sensitivity issues by using procedurally generated stimuli [s:017], though the authors also tested prompt robustness across three task-based experiments with variations [s:042]. Critically, GPT-3 showed no directed exploration in the horizon task [s:031] and failed to adapt its causal reasoning when the underlying causal structure changed from common-cause to causal-chain [s:041], revealing that its model of the environment does not fully incorporate structural causal information the way humans do [s:041].
