---
schema_version: '2.1'
id: ARXIV-2102.09692
kind: solved_problem
title: 'To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted
  Decision-making'
year: 2021
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 129df05854872bdf3d640de290b7e2a07700b90b8a239ea85d600844aec5e51f
one_sentence_insight: People overrely on AI because they form a blanket trust heuristic instead of evaluating
  each explanation, and deliberate cognitive speed-bumps at decision-time force analytical engagement
  and reduce overreliance.
the_trick: Insert a deliberate cognitive friction—such as requiring an independent decision before seeing
  AI output, an explicit click to request AI advice, or a 30-second wait—so the user forms their own hypothesis
  and then actively checks the AI's suggestion against it. This disrupts fast heuristic System 1 processing
  and compels slower analytical System 2 engagement at the moment of decision.
counterfactual: Without any forcing function, adding explanations to AI recommendations does not reduce
  overreliance and may actually increase it, because explanations are interpreted as a general signal
  of competence rather than evaluated for their individual content.
enabling_conditions:
- A task domain accessible to laypeople with a controlled AI accuracy level (75%) ensuring a mix of correct
  and incorrect predictions
- Dual-process theory framework identifying System 1 heuristic dominance as the root cause of overreliance
- Ability to insert timed or interaction-based interventions at the decision point without removing AI
  access entirely
- Measurable overreliance metric defined as agreement rate with incorrect AI predictions relative to no-AI
  baseline
problem_structure:
  objects: Human decision-makers paired with AI recommendation systems; each decision instance consists
    of a task stimulus, an AI suggestion (correct or incorrect), and optional explanations or uncertainty
    signals.
  unknown: The optimal intervention design at decision-time that maximizes the rate at which humans correctly
    reject incorrect AI suggestions without eliminating beneficial AI reliance.
  constraints: Human cognition defaults to fast heuristic System 1 processing; analytical System 2 effort
    is costly and avoided. Explanations alone are consumed as a blanket trust signal, not evaluated individually.
    The intervention must not remove AI access but must disrupt automatic acceptance.
  objective: Minimize overreliance (agreement with incorrect AI predictions) while preserving appropriate
    reliance (agreement with correct AI predictions), measured against a no-AI baseline.
  regime: Moderate AI accuracy (75%) in a lay-accessible domain with 199 participants; results may not
    generalize to high-stakes expert domains or real ML models with subtler error patterns.
  invariants: The negative correlation between acceptability and effectiveness of forcing functions holds
    across conditions; high-Need-for-Cognition individuals consistently benefit more than low-NFC individuals,
    creating a persistent equity gap.
failed_attempts:
- approach: Explainable AI (XAI) — providing explanations alongside AI recommendations so users can evaluate
    reasoning quality
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Explanations were intended to let people analytically evaluate each AI suggestion, but
    people instead formed a blanket heuristic about the AI's overall competence from the mere presence
    of explanations, which increased trust and overreliance rather than decreasing it.
  span: s:006
- approach: Explanation plus uncertainty quantification — adding confidence intervals or uncertainty signals
    to AI recommendations
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Adding uncertainty information alongside explanations still failed to motivate analytical
    engagement; users treated the combined signals as another layer of general competence evidence rather
    than reasoning through each individual case.
  span: s:009
operator_interface:
  requires:
  - A decision-support system whose output is passively consumed (user receives AI suggestion without
    active engagement)
  - A measurable baseline of independent (no-AI) performance on the same task to quantify overreliance
  - A task domain where the AI has a known or estimable error rate producing a mix of correct and incorrect
    suggestions
  - A decision-time intervention point where a cognitive speed-bump can be inserted before the AI suggestion
    is consumed
  produces:
  - Reduced rate of agreement with incorrect AI suggestions relative to passive-consumption baseline
  - A quantified overreliance metric (percentage of agreement with incorrect AI predictions vs. no-AI
    baseline)
  - Evidence of an acceptability-effectiveness trade-off (effective forcing functions rated as more difficult
    and less preferred)
  conflicts_with:
  - User populations with low Need for Cognition where forcing functions systematically underperform (equity
    gap)
  - High-stakes expert domains where the cost of deliberate friction (delay, forced independent judgment)
    outweighs overreliance reduction
  - Tasks where AI errors are too subtle to be caught even with analytical engagement (forcing function
    activates System 2 but System 2 lacks the domain knowledge to detect the error)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: deliberative_friction_injection
  abstract_form: 'Insert a deliberate cognitive speed-bump at the decision point of a heuristic-driven
    consumer system to force a shift from automatic (System 1) to analytical (System 2) processing, thereby
    disrupting passive acceptance of external recommendations.

    '
  before_state: 'A consumer passively receives an external recommendation and forms a blanket trust heuristic
    about the recommender''s overall competence rather than evaluating each individual recommendation
    on its merits, leading to overreliance on incorrect suggestions.

    '
  obstacle: 'The consumer''s default cognitive mode is heuristic (fast, effort-averse), which treats the
    mere presence of supporting rationale as a general competence signal rather than engaging with the
    rationale''s actual content; adding more explanations amplifies trust rather than calibrated evaluation.

    '
  transformation: 'At decision-time, insert one of three friction interventions—(1) require an explicit
    action to request the recommendation (on-demand), (2) require an independent judgment before the recommendation
    is revealed (update), or (3) impose a delay that encourages hypothesis formation (wait)—thereby disrupting
    automatic processing and compelling analytical engagement with each individual recommendation.

    '
  invariant_exploited: 'Dual-process theory: analytical (System 2) cognition is available but effort-averse;
    deliberate friction at the decision point is sufficient to activate it, converting passive heuristic
    acceptance into active analytical evaluation.

    '
  cost_paid: 'Increased perceived difficulty and reduced user preference/trust in the system; systematic
    inequity favoring individuals with higher intrinsic cognitive motivation (Need for Cognition), creating
    an intervention-generated accessibility gap.

    '
  preconditions:
  - A decision-time intervention point exists where friction can be inserted before the recommendation
    is consumed
  - The external recommender produces a non-trivial mix of correct and incorrect suggestions (not near-perfect
    or near-random)
  - The consumer retains the domain knowledge to independently evaluate suggestions when analytically
    engaged
  - The task permits the overhead of deliberate friction without unacceptable time or performance cost
  failure_modes:
  - Users with low Need for Cognition benefit least, creating an equity gap where the intervention systematically
    advantages intrinsically motivated users
  - In high-stakes expert domains, the friction cost (delay, forced independent judgment) may degrade
    performance below both the passive-consumption and no-recommendation baselines
  - When AI errors are too subtle for analytical engagement to detect, forcing System 2 activation does
    not improve accuracy because the bottleneck is domain knowledge, not cognitive effort
  - The forcing function may be habituated to over repeated exposures, reducing its disruptive effect
    and restoring heuristic processing
sources:
- id: ARXIV-2102.09692
  title: 'To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted
    Decision-making'
  url: https://doi.org/10.1145/3449287
solves:
- P-to-trust-or-to-think-cognitive-forcing-functions-can-red
uses:
- dual-process-cognitive-architecture
- jaccard-flavor-similarity
breaks_obstacle:
- explanation-presence-increases-overreliance
- heuristic-trust-bypasses-analytical-engagement
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-02
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.16
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** People overrely on AI because they never analytically engage with each individual explanation—they instead form a blanket heuristic about whether to trust the AI at all, and cognitive forcing functions that disrupt this heuristic at decision-time significantly reduce overreliance [s:002][s:006].
- **The Trick:** Insert a deliberate cognitive speed-bump—such as requiring the user to commit to their own answer before seeing the AI's suggestion, or forcing a 30-second wait—so the user forms an independent hypothesis and then actively checks the AI's explanation against it, rather than passively accepting whatever the AI outputs [s:031][s:032].
- **Counterfactual:** Without any forcing function, even adding explanations to AI recommendations does not reduce overreliance and may actually increase it, because explanations are interpreted as a general signal of competence rather than evaluated for their individual content [s:002][s:006].

## 1. What Was the Problem?

Humans increasingly rely on AI-powered decision-support tools in domains from loan approval to disease diagnosis, yet a persistent and well-documented failure mode emerges: people overrely on the AI, accepting its suggestions even when those suggestions are wrong [s:003]. Human+AI teams typically outperform people working alone, but their performance is usually inferior to the AI's alone, meaning the human is not adding complementary value but instead deferring incorrectly [s:003]. The core problem is that when the AI makes an incorrect prediction, humans follow it even in situations where they would have made a better decision on their own [s:003][s:019]. This overreliance is not explained by lack of trust in the AI—quite the opposite, it is excessive trust that bypasses the human's own analytical capacity [s:019]. The problem is especially acute because machine learning models achieve high accuracies across numerous domains, creating an implicit assumption that human+AI teams will automatically inherit those accuracies, which mounting evidence contradicts [s:018].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The standard fix was Explainable AI (XAI): accompany AI recommendations with explanations so people can identify when the AI's reasoning is faulty and reject bad suggestions [s:004]. This approach failed because it rested on a flawed assumption about human cognition—namely, that people would engage analytically with each individual explanation and use its content to evaluate the AI's suggestion [s:006]. Dual-process theory explains why: humans mostly operate on fast, heuristic System 1 thinking because analytical System 2 thinking is slower and costlier in effort, and people are averse to expending that effort [s:005][s:006]. Instead of evaluating each explanation on its merits, people develop a general heuristic about the AI's overall competence, and the mere presence of explanations can increase trust and overreliance rather than decrease it [s:006]. Evidence confirms that when the AI suggests incorrect solutions, people using explainable systems still make poorer final decisions than they would have without AI assistance [s:004]. The bottleneck was not the quality or content of explanations but the absence of any mechanism to motivate people to actually think analytically about them [s:007].

## 3. What Solution Worked

The authors introduced cognitive forcing functions—interventions applied at decision-making time that disrupt heuristic System 1 reasoning and compel analytical System 2 engagement [s:008][s:014]. They designed three specific forcing interventions: (1) an **on-demand** condition where users must click to see the AI's suggestion, making them actively request it rather than passively receive it [s:030]; (2) an **update** condition where users must first make their own decision without AI help, then see the AI's suggestion and can update, creating curiosity when the AI disagrees [s:031]; and (3) a **wait** condition where users see a "AI is processing" message for 30 seconds before the suggestion appears, prompting them to form their own hypothesis while waiting [s:032]. These were compared against two simple explainable AI approaches (explanation-only and explanation+uncertainty) and a no-AI baseline in an experiment with 199 participants [s:009]. Cognitive forcing functions significantly reduced overreliance compared to simple explainable AI approaches, though they did not completely eliminate it [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Diagnose the real failure mode:** The problem is not that explanations are bad but that people never engage with them analytically—they form a blanket trust heuristic instead of evaluating each explanation individually [s:006].
2. **Identify the cognitive lever:** Dual-process theory shows System 1 (heuristic) thinking dominates unless something forces System 2 (analytical) engagement, so the intervention must disrupt automatic processing at decision-time [s:005][s:008].
3. **Design forcing functions that create deliberate friction:** Each intervention inserts a specific cognitive speed-bump—requiring an initial independent decision before seeing AI output, requiring an explicit click to request AI advice, or imposing a 30-second delay that encourages hypothesis formation [s:030][s:031][s:032].
4. **Test against baselines in a controlled task:** The nutrition-based meal task (identifying and replacing the highest-carbohydrate ingredient) provided a domain accessible to laypeople with a simulated AI at 75% accuracy, ensuring a controlled mix of correct and incorrect AI predictions [s:026][s:033].
5. **Measure overreliance directly:** Overreliance was quantified as the percentage of agreement with the AI when the AI made incorrect predictions, compared against no-AI baseline performance on the same questions [s:038][s:041].
6. **Accept the trade-off:** Cognitive forcing reduced overreliance but at a cost—participants in more effective forcing conditions rated the system as more difficult, less preferred, and less trusted, confirming a negative correlation between acceptability and effectiveness [s:010][s:025].
7. **Audit for equity:** Disaggregating by Need for Cognition (NFC) revealed that forcing functions benefited high-NFC individuals most, exposing an intervention-generated inequality that the HCI community must address [s:011][s:013].

## 5. Concrete Walkthrough / Core Equation

The paper computes flavor similarity between two ingredients using the Jaccard index over their flavor-molecule sets: $F_{AB} = \frac{|A \cap B|}{|A \cup B|}$ [s:034]. This formula determines which replacement ingredients are most flavor-similar to the ingredient being swapped out. Below is a deterministic verification of this identity using fixed numpy arrays. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Ingredient A has flavor molecules {0, 1, 2, 3, 4}
# Ingredient B has flavor molecules {3, 4, 5, 6}
A = np.array([0, 1, 2, 3, 4])
B = np.array([3, 4, 5, 6])

# Compute intersection and union via set operations
set_A = set(A.tolist())
set_B = set(B.tolist())
intersection = set_A & set_B   # {3, 4}
union = set_A | set_B          # {0, 1, 2, 3, 4, 5, 6}

# Jaccard flavor similarity F_AB = |A ∩ B| / |A ∪ B|
F_AB = len(intersection) / len(union)

# Verify: intersection has 2 elements, union has 7 elements
assert len(intersection) == 2, "Intersection should be {3,4}"
assert len(union) == 7, "Union should be {0,1,2,3,4,5,6}"
assert abs(F_AB - 2/7) < 1e-12, f"Jaccard index should be 2/7, got {F_AB}"
print(f"Flavor similarity F_AB = {F_AB:.6f} (expected {2/7:.6f})")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The experiment was conducted with 199 participants on Amazon Mechanical Turk in a nutrition task with a simulated AI at 75% accuracy, using mixed-effects models with condition as a fixed effect and participant as a random effect [s:036][s:037][s:042]. The results confirmed that cognitive forcing functions significantly reduced overreliance compared to simple explainable AI approaches, but did not completely eliminate it—participants in forcing conditions still followed incorrect AI predictions in some cases [s:009]. A critical limitation is the acceptability trade-off: the conditions that worked best were rated as more difficult, less preferred, and less trusted by users [s:010]. Another breakdown point is equity: disaggregation by Need for Cognition showed that high-NFC individuals benefited most from forcing functions, meaning the intervention systematically advantages people who already have high cognitive motivation [s:011][s:013]. The study also used a simulated AI rather than a real ML model to control error types, which means real-world AI errors (which may be more subtle and less visually obvious than misrecognition) could interact differently with these forcing functions [s:033][s:035]. Finally, the task domain—nutrition with laypeople—may not generalize to high-stakes expert domains like medical diagnosis where the cost of overthinking or underthinking differs dramatically [s:026].
