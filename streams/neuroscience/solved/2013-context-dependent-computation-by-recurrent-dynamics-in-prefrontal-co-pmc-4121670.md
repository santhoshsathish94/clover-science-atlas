---
schema_version: '2.1'
id: PMC-4121670
kind: solved_problem
title: Context-dependent computation by recurrent dynamics in prefrontal cortex
year: 2013
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f0c1538c98749488c082c8b9d29b9b120a400127a080bfe04ebf196eaf0a5642
one_sentence_insight: Prefrontal cortex selects task-relevant inputs through context-dependent
  relaxation dynamics along a line attractor, not by early filtering.
the_trick: A trained recurrent network reveals that selection occurs via a context-dependent
  selection vector orthogonal to irrelevant inputs, causing relaxation dynamics that
  reverse movement along the line attractor caused by irrelevant pulses while preserving
  relevant ones. The same sensory input produces opposite effects depending on which
  context-defined selection vector governs the relaxation geometry.
counterfactual: Without the line attractor and selection vector mechanism, PFC would
  need to gate irrelevant sensory inputs before they reach the integration stage,
  but recordings show irrelevant inputs produce comparable neural deflections regardless
  of context, directly contradicting early gating.
enabling_conditions:
- Recurrent network with nonlinear neurons capable of forming approximate line attractors
- Contextual input signal that reorients the selection vector between contexts
- Low-dimensional population readout via linear weighted sum over neuron responses
- Fixed points approximately arranged along two lines separated along a context axis
problem_structure:
  objects: Population neural activity patterns represented as trajectories in a high-dimensional
    state space, projected onto a low-dimensional subspace spanned by choice, motion-evidence,
    color-evidence, and context axes.
  unknown: The dynamical mechanism by which identical sensory stimuli produce different
    behavioral responses depending on task context, specifically how relevant inputs
    are selected for integration while irrelevant ones are suppressed.
  constraints: Context switches must occur rapidly; axis directions for choice, motion,
    and color are context-invariant; trajectories must separate along a distinct context
    axis; irrelevant inputs cannot be fully gated before reaching PFC.
  objective: Identify the population-level dynamical mechanism that explains context-dependent
    integration of sensory evidence in prefrontal cortex.
  regime: Perceptual decision-making with two simultaneous evidence streams (motion
    and color) under two instructed contexts, analyzed via population recordings and
    trained recurrent network models.
  invariants: Choice, motion, and color axis directions remain fixed across contexts;
    only the context axis and selection vector orientation change between contexts.
failed_attempts:
- approach: Early selection model — filtering irrelevant inputs before they reach
    PFC
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Recorded PFC responses showed that irrelevant motion of high coherence
    elicited a larger deflection along the motion axis than relevant motion of intermediate
    coherence, yet the former had almost no behavioral effect while the latter had
    a large effect, making it impossible to attribute context-dependence to pre-PFC
    gating.
  span: s:017
- approach: Direct activation model — relevant input directly elicits a choice-like
    activation pattern in PFC
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The actual momentary motion input was represented along a direction
    with little overlap with the choice axis, producing curved trajectories that differed
    markedly from the straight trajectories predicted by this model.
  span: s:017
- approach: Variable choice axes that change direction across contexts
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Data lent little support for variable choice axes; context had no
    substantial effect on the direction of choice, motion, and color axes, contradicting
    the assumption that axes themselves reorient across contexts.
  span: s:018
operator_interface:
  requires:
  - A recurrent dynamical system whose fixed points are approximately arranged along
    a continuous low-dimensional manifold (line attractor)
  - A context signal that reorients a selection vector orthogonal to the relevant
    input subspace
  - Input signals that can be decomposed into components parallel and orthogonal to
    the selection vector in the ambient state space
  - Relaxation dynamics that contract toward the line attractor along directions orthogonal
    to the selection vector
  produces:
  - Context-gated integration where identical inputs produce persistent accumulation
    along the attractor in one context and transient reversal in another
  - A selection vector whose orientation is context-dependent and orthogonal to the
    irrelevant input direction
  - Trajectories in state space that separate by context along a dedicated context
    axis while sharing a common choice axis
  conflicts_with:
  - Contexts requiring a rotation of the choice axis itself (the operator assumes
    a fixed choice axis across contexts)
  - Systems where irrelevant inputs are fully gated before reaching the integrator
    (the operator requires irrelevant inputs to arrive and be reversed by relaxation)
  - Tasks demanding exact (not approximate) line attractors, where drift along the
    manifold would accumulate error
operator_card:
  operator_class: spectral_or_eigen_relaxation
  abstract_form: 'A recurrent dynamical system with a continuous line-attractor fixed-point
    manifold and a context-dependent selection vector exploits orthogonal relaxation
    dynamics to selectively integrate relevant inputs along the attractor while reversing
    irrelevant inputs, achieving context-gated accumulation without early filtering.

    '
  before_state: 'A recurrent system receiving multiple simultaneous input streams,
    where identical inputs must produce different integrated outcomes depending on
    a contextual control signal, and where the naive expectation is that irrelevant
    inputs must be filtered before integration.

    '
  obstacle: 'The early-selection hypothesis requires that irrelevant inputs be gated
    before reaching the integrator, but empirical observations show irrelevant inputs
    produce comparable neural deflections regardless of context, and the magnitude
    of any reduction is too small to account for behavioral effects—meaning the system
    cannot rely on pre-integration filtering.

    '
  transformation: 'The system''s fixed points are arranged along an approximate line
    attractor (a continuous manifold of marginally stable states along a choice axis).
    Context reorients a selection vector **s** such that relaxation dynamics contract
    toward the attractor along directions orthogonal to **s**. Relevant inputs, orthogonal
    to **s**, project onto the choice axis and are integrated persistently; irrelevant
    inputs, parallel to **s**, are reversed by relaxation and leave no persistent
    trace.

    '
  invariant_exploited: 'Orthogonality between the selection vector and the relevant
    input direction: the relaxation path is always orthogonal to **s**, so inputs
    parallel to **s** are annihilated by contraction while inputs orthogonal to **s**
    survive and accumulate along the line attractor. The choice axis direction is
    invariant across contexts; only the selection vector orientation changes.

    '
  cost_paid: 'The line attractor is approximate, not exact—responses along the manifold
    drift over time, limiting integration duration. The mechanism requires a dedicated
    context axis in state space, consuming representational capacity. Relaxation is
    not instantaneous: transient arcs away from the choice axis during stimulus presentation
    mean the system does not achieve perfect linear integration of inputs in real
    time.

    '
  preconditions:
  - The recurrent system must possess a continuous or quasi-continuous manifold of
    fixed points (line attractor) along at least one dimension
  - A context signal must exist that can reorient the selection vector between distinct
    input subspaces
  - Input dimensions must be separable into relevant and irrelevant subspaces relative
    to the selection vector
  - Relaxation dynamics must contract toward the line attractor on a timescale compatible
    with the integration window
  failure_modes:
  - If the line attractor is not sufficiently flat (i.e., has significant curvature
    or restoring force along the manifold), accumulated evidence drifts back, corrupting
    integration
  - If the selection vector does not cleanly separate relevant from irrelevant inputs
    (partial overlap), integration leaks—irrelevant inputs produce spurious accumulation
    proportional to their projection onto the choice axis
  - If contexts require a rotation of the choice axis itself rather than just reorientation
    of the selection vector, the fixed-axis assumption breaks and the mechanism cannot
    explain the behavior
  - Scalability to very large numbers of input dimensions may degrade orthogonality
    of the selection vector to all irrelevant subspaces simultaneously
sources:
- id: PMC-4121670
  title: Context-dependent computation by recurrent dynamics in prefrontal cortex
  url: https://doi.org/10.1038/nature12742
solves:
- P-context-dependent-computation-by-recurrent-dynamics-in-p
uses:
- line_attractor_fixed_point_manifold
- context_dependent_selection_vector
- orthogonal_relaxation_dynamics
breaks_obstacle:
- early_selection_gating_hypothesis
- variable_choice_axis_hypothesis
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a36261168362
  domain_engineer:
    role: eng-15
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 61.73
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
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: animal_in_vivo
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Prefrontal cortex selects and integrates task-relevant sensory inputs through a single dynamical process unfolding at the population level, characterized by just two features: an approximate line attractor and a context-dependent selection vector [s:002][s:033].
- **The Trick:** A trained recurrent neural network reveals that selection occurs not by filtering inputs before they reach PFC, but by context-dependent relaxation dynamics that reverse movement along the line attractor caused by irrelevant inputs while enhancing relevant ones [s:028][s:031].
- **Counterfactual:** Without the line attractor and selection vector mechanism, PFC would require early gating of irrelevant sensory inputs before integration—a hypothesis directly contradicted by recordings showing irrelevant inputs produce comparable neural deflections regardless of context [s:017][s:032].

## 1. What Was the Problem?
Prefrontal cortex plays a fundamental role in flexible, context-dependent behavior, but the exact nature of computations underlying this role remained largely mysterious [s:002]. Individual prefrontal neurons generate remarkably complex responses that defy deep understanding of their contribution to behavior [s:002]. The core problem: identical sensory stimuli lead to very different behavioral responses depending on context, including goals, prior expectations, and relevant past experiences [s:003]. Animals switch rapidly between behavioral contexts, implying rapid modulation or gating mechanisms within the brain that select relevant sensory information for decision-making [s:003]. The dominant hypothesis held that early selection—filtering irrelevant inputs before they reach PFC—accounted for context-dependent behavior [s:003][s:016]. This hypothesis predicted that irrelevant sensory inputs would be gated or filtered out prior to the integration stage in PFC [s:005][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The early selection model assumed inputs are selected early, such that a given input drives PFC responses when relevant but is filtered out before reaching PFC when irrelevant [s:016]. It also assumed the relevant input directly elicits a pattern of activation in PFC resembling those corresponding to a choice [s:016]. Both hypotheses proved difficult to reconcile with recorded PFC responses [s:017]. While the strength of each input is somewhat reduced when irrelevant compared to when relevant, the magnitude of the observed reduction seems too small to account for the behavioral effects [s:017]. Irrelevant motion of high coherence elicits a larger deflection along the motion axis than relevant motion of intermediate coherence, yet the former has almost no behavioral effect while the latter has a large behavioral effect [s:017]. The actual momentary motion input is represented along a direction that has little overlap with the choice axis, resulting in curved trajectories that differ markedly from the straight trajectories predicted by the early selection model [s:017]. Alternative models proposing variable axes that change direction across contexts also failed—data lent little support for variable choice axes [s:018].

## 3. What Solution Worked
The solution emerged from training a network of recurrently connected, nonlinear neurons to solve a task analogous to the monkeys' task [s:021]. The network received two independent sensory inputs mimicking momentary evidence for motion and color, plus a contextual input instructing which to discriminate [s:021]. Network activity was read out by a single linear readout corresponding to a weighted sum over responses of all neurons [s:021][s:041]. The trained network qualitatively reproduced the monkeys' behavior and key physiological observations [s:022][s:023]. Reverse engineering the model revealed the mechanism: fixed points approximately arranged to form two lines along the choice axis, separated along the axis of context [s:024]. Integration of relevant evidence is implemented as movement along an approximate line attractor [s:025]. Selection relies on context-dependent relaxation of network dynamics after pulse end, which reverses movement along the line attractor caused by irrelevant pulses and enhances effects of relevant pulses [s:028]. The relaxation always occurs on a path orthogonal to a specific direction called the 'selection vector' [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Monkeys performed two different perceptual discriminations on the same visual stimuli, instructed by contextual cue to discriminate motion direction or color [s:004].
2. Population responses were represented as trajectories in neural state space, with each point corresponding to a unique pattern of neural activations [s:008].
3. Responses were analyzed in a low-dimensional subspace capturing variance due to choice, motion evidence, color evidence, and context, estimated via PCA and linear regression [s:009].
4. Integration of evidence corresponds to gradual movement along the axis of choice, while momentary sensory inputs produce prominent arcs away from this axis [s:011][s:012].
5. Context has no substantial effect on the direction of choice, motion, and color axes, but trajectories occupy different parts of state space separated along the context axis [s:013][s:014].
6. The trained network generates fixed points arranged along two lines (one per context), with responses approximately stable only along a single dimension pointing toward neighboring fixed points [s:024].
7. The selection vector is orthogonal to the irrelevant input and projects strongly onto the relevant input, with its orientation changing with context [s:028][s:029].
8. Relaxation dynamics around the line attractor are context-dependent, explaining how the same input leads to movement along the choice axis in one context but not another [s:028][s:030].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified 3D state space with axes for choice, motion input, and color input [d:toy_check]. The line attractor runs along the choice axis (unit vector **v**_choice = [1, 0, 0]). In the motion context, the selection vector **s**_motion = [0, 1, 0] is orthogonal to motion input and parallel to color input. A motion pulse projects onto the line attractor, but relaxation dynamics orthogonal to **s**_motion reverse this projection [d:toy_check]. In the color context, **s**_color = [0, 0, 1] is orthogonal to color input, allowing color pulses to drive persistent movement along the attractor [d:toy_check]. The key identity: for any input vector **u**, the integrated response is proportional to **u** · **v**_choice, but only persists if **u** is orthogonal to **s**_context [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define axes
v_choice = np.array([1.0, 0.0, 0.0])  # line attractor direction
s_motion = np.array([0.0, 1.0, 0.0])  # selection vector in motion context
s_color = np.array([0.0, 0.0, 1.0])   # selection vector in color context

# Test inputs
u_motion = np.array([0.0, 1.0, 0.0])  # motion input
u_color = np.array([0.0, 0.0, 1.0])   # color input

# Projection onto line attractor (same for both contexts)
proj_motion = np.dot(u_motion, v_choice)
proj_color = np.dot(u_color, v_choice)

# Orthogonality to selection vector determines integration
# Motion context: motion input is parallel to s_motion (not orthogonal)
ortho_motion_in_motion_ctx = np.dot(u_motion, s_motion)
# Color context: motion input is orthogonal to s_color
ortho_motion_in_color_ctx = np.dot(u_motion, s_color)

# Verify: motion input projects to zero on choice axis in both contexts
assert proj_motion == 0.0, "Motion input should have zero projection on choice axis"
assert proj_color == 0.0, "Color input should have zero projection on choice axis"

# Verify orthogonality relationships
assert ortho_motion_in_motion_ctx == 1.0, "Motion input parallel to s_motion"
assert ortho_motion_in_color_ctx == 0.0, "Motion input orthogonal to s_color"
```

## 6. Verification & Where It Breaks
The model mechanism was verified by reproducing four main features of PFC population responses: gradual movement along the choice axis during integration, momentary evidence pushing responses away from the choice axis, context-invariant axis directions, and trajectory separation along the context axis [s:023]. The line attractor and selection vector are sufficient to explain the linearized dynamics around each fixed point and approximate well the responses of the full model [s:029]. Within a context, these locally defined eigenvectors point in a remarkably consistent direction across different fixed points [s:029]. However, model and physiological dynamics differ in one respect: signals along the input axes are transient in the physiology but not in the model, yielding PFC trajectories that curve back to the choice axis before the end of stimulus presentation [s:023]. The mechanism is readily scalable to large numbers of inputs, suggesting a general solution to context-dependent computation [s:005]. The color signal in monkey F was equivocal—the color input closely resembled a choice representation but was also weakly represented along the color axis in both contexts, preventing confident acceptance or rejection of the early selection model for that specific case [s:019].
