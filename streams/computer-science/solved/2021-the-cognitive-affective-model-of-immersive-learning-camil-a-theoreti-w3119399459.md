---
schema_version: '2.1'
id: W3119399459
kind: solved_problem
title: 'The Cognitive Affective Model of Immersive Learning (CAMIL): a Theoretical Research-Based Model
  of Learning in Immersive Virtual Reality'
year: 2021
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6f9ad12f7faa9ff5da208023dec546290960233fcbafeb255fe7907ae680e615
one_sentence_insight: CAMIL unifies scattered VR-learning research into a causal model where presence
  and agency drive six affective-cognitive factors whose signed interactions determine learning outcomes.
the_trick: Instead of asking whether VR helps learning, CAMIL reframes the question around media × method
  interactions—certain instructional methods specifically enable IVR affordances (e.g., generative strategies
  improve retention only in IVR, not desktop). It maps both positive causal paths (presence → interest
  → learning) and negative paths (high agency → extraneous cognitive load → reduced factual knowledge),
  turning a binary debate into a trade-off landscape with actionable design principles.
counterfactual: Without the interactionist model, designers would keep adding immersive bells and whistles
  without controlling extraneous cognitive load, leading to worse factual knowledge acquisition than simpler
  media. The field would remain stuck in a media-determinism versus media-neutrality stalemate with no
  actionable design guidance.
enabling_conditions:
- Sufficient volume of empirical VR-learning studies to synthesize into causal paths
- Evidence of media × method interactions (e.g., Klingenberg et al. 2020 showing generative strategies
  work only in IVR)
- Ability to decompose IVR affordances into measurable sub-constructs (presence, agency, embodiment)
- Cognitive load theory providing a framework for the negative path (extraneous load)
problem_structure:
  objects: Immersive VR system features (immersion level, control factors, representational fidelity),
    two affordance constructs (presence, agency), six affective-cognitive factors (interest, intrinsic
    motivation, self-efficacy, embodiment, cognitive load, self-regulation), and four learning outcome
    types (factual, conceptual, procedural, transfer).
  unknown: The signed causal map from IVR affordances through affective-cognitive factors to specific
    learning outcomes, including which instructional methods modulate which paths positively or negatively.
  constraints: Presence and agency can simultaneously boost motivation and inflate extraneous cognitive
    load; the dual nature of affordances means no single-direction optimization is possible. External
    moderators (prior IVR experience, personality traits) confound measurements. Novelty effects are transient.
  objective: Identify a complete causal framework that predicts when and why IVR improves or harms specific
    learning outcomes, enabling evidence-based instructional design decisions.
  regime: Post-2015 explosion of empirical IVR-for-education studies; the field is in a pre-paradigmatic
    phase with many isolated findings but no unifying theory.
  invariants: The six affective-cognitive factors mediate all affordance-to-outcome paths; instructional
    methods interact multiplicatively with media properties rather than acting additively; extraneous
    cognitive load is an unavoidable cost of high presence and agency.
failed_attempts:
- approach: 'Media determinism (McLuhan tradition): the medium itself shapes cognition regardless of content
    or method.'
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This camp attributed all learning differences to the medium alone, ignoring evidence
    that instructional method interacts with media properties—Klingenberg et al. (2020) showed generative
    strategies improved outcomes only in IVR, not desktop, proving method matters independently of medium.
  span: s:004
- approach: 'Media neutrality (Clark 1994 tradition): media are mere vehicles that cannot influence learning;
    only instructional method matters.'
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: This camp dismissed any medium effect, but empirical evidence showed presence and agency
    from IVR measurably alter motivation, cognitive load, and embodiment—factors that directly influence
    learning outcomes, contradicting pure method-only explanations.
  span: s:004
- approach: Descriptive reviews summarizing VR learning results without causal mechanism models.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing reviews cataloged empirical findings but did not explain the causal mechanisms
    linking IVR affordances to learning outcomes, leaving designers with no actionable framework to decide
    which methods to pair with which media properties.
  span: s:001
operator_interface:
  requires:
  - A multi-factor system where two or more upstream affordances exert both positive and negative signed
    influences on a shared outcome
  - Empirical or theoretical evidence of interaction effects between method and medium (not merely additive
    main effects)
  - At least one measurable mediator that can carry opposing-sign causal paths to the same outcome
  produces:
  - A signed directed graph mapping affordances through mediators to outcomes, with explicit positive
    and negative path annotations
  - Actionable design principles specifying which method-media pairings maximize each outcome type
  - Predicted sign of net effect on each outcome as a function of affordance magnitudes
  conflicts_with:
  - Systems where novelty effects dominate and are indistinguishable from genuine learning gains over
    time
  - Outcome types for which empirical evidence is mixed or absent (e.g., declarative knowledge comparisons)
  - Contexts where personality-trait moderators are unmeasured and could reverse predicted path signs
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce a binary "does medium X help outcome Y?" question into a structured causal graph
    where multiple upstream affordances propagate through identified mediators with signed (positive and
    negative) weights to multiple distinct outcome types, and where instructional methods interact multiplicatively
    with affordances rather than acting additively.

    '
  before_state: 'A field characterized by a binary theoretical debate (medium matters vs. medium is irrelevant)
    with scattered empirical findings that cannot be synthesized into actionable design guidance; no framework
    maps which features of a system help or harm which outcomes.

    '
  obstacle: 'The same upstream affordances simultaneously produce beneficial paths (e.g., engagement →
    deeper processing) and harmful paths (e.g., engagement → extraneous cognitive load → degraded factual
    knowledge), making any single-direction prediction impossible without decomposing the mediation structure.

    '
  transformation: 'Construct a multi-layer signed causal model: (1) identify upstream affordances from
    system features, (2) enumerate all mediators with empirically grounded signed paths to each outcome,
    (3) encode method × medium interaction terms that modulate specific paths, (4) derive net predicted
    sign per outcome as a function of affordance magnitudes, (5) prescribe design principles that suppress
    negative paths while preserving positive ones.

    '
  invariant_exploited: 'The additivity of signed path contributions to each outcome: the net effect on
    any outcome equals the sum over all mediator paths of (affordance magnitude × path sign × mediator-to-outcome
    sign), allowing decomposition of a complex system into independently verifiable causal edges.

    '
  cost_paid: 'Requires extensive empirical evidence for each individual path sign; paths with insufficient
    evidence remain marked as "potential" and cannot yield firm predictions; novelty effects introduce
    a time-varying confound that the static model cannot fully absorb; individual-difference moderators
    (e.g., personality traits) add unmodeled variance.

    '
  preconditions:
  - At least two distinct upstream affordances with measurable magnitudes
  - At least one mediator that carries both a positive and a negative signed path to the same outcome
  - Empirical studies demonstrating interaction effects (not merely additive main effects) between method
    and medium
  - Ability to operationalize each mediator as a measurable quantity
  failure_modes:
  - When novelty effects are transient and indistinguishable from genuine learning gains, the model's
    predicted signs may reflect temporary engagement rather than durable outcomes
  - When a critical mediator's path sign is unconfirmed (marked "potential"), the net predicted sign for
    affected outcomes is indeterminate
  - When unmeasured individual-difference variables reverse the sign of a dominant path, the model's population-level
    prediction fails for specific subgroups
  - When the outcome type has mixed empirical evidence (e.g., declarative knowledge), the model cannot
    discriminate between competing predictions
sources:
- id: W3119399459
  title: 'The Cognitive Affective Model of Immersive Learning (CAMIL): a Theoretical Research-Based Model
    of Learning in Immersive Virtual Reality'
  url: https://doi.org/10.1007/s10648-020-09586-2
solves:
- P-the-cognitive-affective-model-of-immersive-learning-cami
uses:
- multi-path-causal-decomposition
- signed-influence-matrix-encoding
- media-method-interaction-mapping
breaks_obstacle:
- medium-vs-method-binary-stalemate
- uncontrolled-extraneous-load-from-immersive-features
depends_on: []
combines_with:
- PMC-4951085
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-16
    box: BoxE
    port: '19016'
    tok_s: 61.32
  clarity_editor:
    role: eng-08
    exec_on: eng-16
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** CAMIL is a theoretical model that explains *how* immersive VR (IVR) produces learning by tracing two affordances—presence and agency—through six affective and cognitive factors to specific learning outcomes [s:006].
- **The Trick:** Instead of asking "does VR improve learning?", CAMIL asks *which instructional methods unlock IVR's unique affordances*, because evidence shows a significant media × method interaction: generative strategies like teaching a peer improved retention, transfer, and self-efficacy in IVR but not in desktop VR [s:005].
- **Counterfactual:** Without this interactionist framing, designers would add immersive "bells and whistles" without managing extraneous cognitive load, and Makransky et al. (2020a) showed that controlling interaction in IVR actually produced *worse* factual knowledge than simply watching the same content on video [s:014].

## 1. What Was the Problem?
Publications combining VR with learning, education, or training were growing rapidly on Scopus, yet almost no work had synthesized these scattered findings into a coherent theoretical framework [s:002]. Existing reviews summarized empirical results but did not explain the causal chain from IVR system features to learning outcomes [s:001]. The field lacked a model that could tell instructional designers *which* methods to pair with *which* media properties to maximize factual knowledge, conceptual knowledge, or transfer [s:006]. Without such a model, every new IVR study was an island, and practitioners had no principled way to decide when immersion helps versus hurts [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
A theoretical stalemate blocked progress. One camp, following McLuhan, argued the medium itself shapes cognition—"the medium is the message" [s:004]. The opposing camp, following Clark (1994), argued media are "mere vehicles" that cannot influence learning; only instructional method matters [s:004]. Both positions treated media and method as independent, ignoring evidence that they *interact*. Klingenberg et al. (2020) demonstrated a significant interaction: a generative learning strategy (teaching a fellow student) significantly improved retention, transfer, and self-efficacy in IVR but not in desktop VR [s:005]. Prior frameworks also failed to capture the dual-edged nature of IVR affordances—presence and agency boost motivation yet simultaneously inflate extraneous cognitive load, which harms factual knowledge acquisition [s:014]. No existing model mapped these trade-offs into actionable design guidance [s:006].

## 3. What Solution Worked
CAMIL proposes a four-layer causal model. **Layer 1 — Affordances:** System features (immersion level, control factors, representational fidelity) produce two affordances: presence (physical, social, and self-presence) and agency (via body ownership plus control) [s:007]. **Layer 2 — Six affective/cognitive mediators:** Presence and agency influence situational interest, intrinsic motivation, self-efficacy, embodiment, cognitive load, and self-regulation [s:006]. **Layer 3 — Learning outcomes:** These six factors drive factual knowledge, conceptual knowledge, procedural knowledge, and transfer [s:013]. **Layer 4 — Method × media interaction:** Instructional methods modulate the strength of each path, so the same affordance can help or hurt depending on the paired method [s:005]. The model explicitly predicts both positive paths (presence → interest → learning) and negative paths (high agency → extraneous cognitive load → reduced factual knowledge) [s:014]. External moderators such as prior IVR experience and personality traits are also identified [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define affordances from system features:** Immersion (objective vividness and ability to shut out the outside world) produces presence; control factors and body representation produce agency [s:007].
2. **Map presence → motivation:** Social presence from a virtual instructor satisfies learners' need for competence and social relatedness, boosting intrinsic motivation (path 7) [s:009].
3. **Map presence → embodiment:** Self-presence increases the sensation of owning a virtual body, linking sensorimotor experience to cognitive processing (embodied cognition) [s:010].
4. **Map presence/agency → cognitive load risk:** High presence and agency increase extraneous cognitive load from irrelevant "bells and whistles," which harms factual knowledge acquisition (path 21, negative) [s:014].
5. **Map self-regulation (dual path):** Social presence can aid self-regulation through meaningful peer-avatar interactions (path 15, positive), but high engagement without reflection opportunities harms self-regulated learning (path 15, negative) [s:011].
6. **Prescribe method–media interaction:** Generative strategies such as teaching a fellow student specifically enable IVR's engagement for deeper processing, improving retention and transfer only in IVR conditions, not desktop VR [s:005].
7. **Prescribe concrete design principles:** Apply coherence (remove irrelevant material), signaling (direct attention to relevant features), pre-training, segmentation, and modality principles to reduce extraneous load while preserving presence [s:016].

## 5. Concrete Walkthrough / Core Equation
CAMIL's causal paths between affordances and each of the six factors carry signed directions. We encode these signs as a simple vector and compute the net directional effect on factual knowledge. Five of the six factors have a positive predicted path to factual knowledge (interest, intrinsic motivation, self-efficacy, embodiment, self-regulation), while one factor—extraneous cognitive load—has a negative predicted path [s:013][s:014]. The toy check below verifies this sign-count identity.

```python
# [d:toy_check]
# CAMIL sign vector: +1 for positive path to factual knowledge, -1 for negative
# Factors: interest, intrinsic_mot, self_eff, embodiment, cog_load, self_reg
signs_to_factual = [+1, +1, +1, +1, -1, +1]

# Count positive and negative paths
n_positive = sum(1 for s in signs_to_factual if s == +1)
n_negative = sum(1 for s in signs_to_factual if s == -1)

# Net directional sum
net = sum(signs_to_factual)

assert n_positive == 5, "Five factors should have positive paths to factual knowledge"
assert n_negative == 1, "One factor (extraneous cognitive load) should have a negative path"
assert net == 4, "Net signed sum should be +4 (5 positive minus 1 negative)"
```

The net of +4 reflects that five factors help factual knowledge while one (extraneous cognitive load) hurts it [s:013][s:014]. This is why instructional design for IVR must actively reduce extraneous load—otherwise the single negative path can overwhelm the five positive ones, as Makransky et al. (2020a) demonstrated when IVR interaction control produced worse factual knowledge than passive video [s:014].

## 6. Verification & Where It Breaks
The model's predictions are supported by several empirical findings: higher enjoyment and intrinsic motivation in IVR versus less immersive media [s:009], significant media × method interactions for generative learning strategies [s:005], and worse factual knowledge when high-interaction IVR replaced passive video [s:014]. However, the model has clear limits. First, the influence of personality traits such as neuroticism and openness on IVR learning has not been extensively investigated [s:017]. Second, novelty effects are transient and may never translate into lasting learning gains, making prior IVR experience a critical confound [s:015]. Third, the model's predictions about self-regulation are labeled "potential" for both positive and negative paths, indicating insufficient empirical evidence to confirm directionality [s:011]. Fourth, mixed findings exist for declarative knowledge comparisons between immersive and non-immersive systems, and many studies have not differentiated factual from conceptual knowledge [s:012].
