---
schema_version: '2.1'
id: PMC-12179260
kind: solved_problem
title: 'AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based design
  in an authentic educational setting'
year: 2025
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: f955937d518f26db7ffc89559f0299433a4d87f50cac483ba9069dc8b50c16c0
raw_observation:
  what_was_getting_in_the_way: Unguided generative AI chatbots are designed to be helpful rather than
    to promote learning, and they do not follow pedagogical best practices such as facilitating active
    learning, managing cognitive load, or promoting a growth mindset [s:004].
  what_changed: The authors engineered a custom AI tutor whose system prompt and platform structure explicitly
    encode seven research-based pedagogical best practices, then tested it head-to-head against a proven
    in-class active learning lesson in a randomized controlled crossover trial [s:007][s:017].
  what_moved: Students in the AI group exhibited a median post-score of M = 4.5 versus M = 3.5 for the
    in-class group, with median learning gains over double those of the in-class group (z = −5.6, p <
    10⁻⁸), while spending a median of only 49 minutes on task versus 60 minutes in class [s:010][s:011].
one_sentence_insight: An AI tutor explicitly engineered around pedagogical best practices produces significantly
  greater learning gains in less time than a well-run active learning classroom.
the_trick: Embed step-by-step expert-written solutions into the AI tutor's prompts to prevent hallucinations,
  and use a platform that forces sequential problem-solving to maintain scaffolding [s:018][s:019]. The
  system prompt encodes seven research-based practices—active learning, cognitive load management, growth
  mindset, scaffolding, accuracy, targeted feedback, and self-pacing—while the platform architecture enforces
  the sequential structure that a prompt alone cannot reliably deliver.
counterfactual: Without the structured prompt engineering and sequential scaffolding, students would interact
  with an unguided chatbot that lets them complete assignments without engaging in critical thinking,
  as previous studies have shown [s:004][s:021].
enabling_conditions:
- Custom system prompt encoding seven research-based pedagogical best practices (active learning, cognitive
  load management, growth mindset, scaffolding, accuracy, targeted feedback, self-pacing) [s:017]
- Platform architecture enforcing sequential problem-solving through multi-part problems [s:018]
- Expert-written step-by-step solutions embedded in prompts to prevent hallucinations [s:019]
- Crossover RCT design (N = 194) with identical content across conditions and tests constructed by a separate
  team member [s:036][s:038]
- Content at understanding, applying, and analyzing levels of Bloom's Taxonomy suited to current generative
  AI capabilities [s:026]
problem_structure:
  objects: A language model (GPT-4) conditioned on a system prompt, a platform enforcing sequential problem
    presentation, expert-written solution keys, and a student interacting via dialogue.
  unknown: Whether a pedagogically engineered AI tutor can produce learning gains equal to or exceeding
    a proven in-class active learning intervention, measured as post-test score differences controlling
    for pre-test baseline.
  constraints: LLMs proceed by next-token prediction and can produce confidently wrong answers (hallucinations)
    [s:019]. A system prompt alone cannot reliably scaffold multi-part problems in sequence [s:018]. Generic
    chatbots are optimized for helpfulness, not learning [s:004].
  objective: Maximize learning gains (post-test minus pre-test) relative to time on task, while maintaining
    engagement and motivation, under a rigorous crossover RCT with controls for confounds.
  regime: Single undergraduate physics course (Harvard Physical Sciences 2), one semester, N = 194, Bloom's
    Taxonomy levels of understanding/applying/analyzing, current-generation LLM (GPT-4).
  invariants: Identical content and worksheets across both conditions; tests constructed by a separate
    team member to prevent bias; pre-test scores, midterm performance, FCI scores, prior ChatGPT experience,
    class topic, test version, and time on task controlled as covariates [s:012][s:038].
failed_attempts:
- approach: Unguided use of generic AI chatbots (e.g., ChatGPT) without pedagogical structure
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous studies showed limited reflection among students using ChatGPT without guidance
    and reported declines in student performance when AI interactions lacked structure and did not encourage
    critical thinking [s:021].
  span: s:021
- approach: Relying solely on GPT-4's own generation for solutions without expert-written answer keys
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Hallucinations by large language models posed a significant challenge for accuracy in
    educational use, since LLMs proceed by next-token prediction and can produce confidently wrong answers
    [s:019].
  span: s:019
- approach: Using a system prompt alone to scaffold multi-part problems sequentially
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A system prompt alone could not reliably provide enough structure to scaffold problems
    with multiple parts, because the AI tutor would occasionally discuss parts out of sequence or that
    were not immediately relevant [s:018].
  span: s:018
operator_interface:
  requires:
  - A domain task with decomposable sub-problems that can be sequenced
  - Expert-verified step-by-step solutions available for embedding as ground-truth constraints
  - A generative model capable of following structured instructional prompts
  - A platform or interface that enforces sequential problem traversal
  produces:
  - Measurably higher learning gains than unstructured interaction or passive instruction
  - Personalized, self-paced feedback loop without human-per-student scaling cost
  - Reduced hallucination rate via expert-solution grounding
  conflicts_with:
  - Tasks requiring open-ended creative exploration where structured scaffolding constrains divergent
    thinking
  - Domains where expert solutions do not yet exist or cannot be pre-written
  - Learning objectives at Bloom's highest levels (evaluate, create) where guided sequential scaffolding
    may under-challenge
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: pedagogical_constraint_encoding_via_structured_prompting
  abstract_form: 'Replace an unconstrained helpful agent with a constrained instructional agent by encoding
    domain-specific best-practice constraints into both the agent''s prompt and its interaction platform,
    while grounding outputs in pre-verified expert solutions to suppress hallucination.

    '
  before_state: 'An unconstrained generative agent optimized for helpfulness (maximizing user satisfaction)
    rather than for a secondary objective (e.g., learning, skill acquisition), producing unstructured,
    ungrounded interactions that do not reliably promote the secondary objective.

    '
  obstacle: 'The agent''s default optimization target (helpfulness / next-token plausibility) is misaligned
    with the desired outcome (deep engagement, critical thinking, skill transfer). Unguided interaction
    lets the user bypass effortful processing, and hallucinated outputs further degrade reliability.

    '
  transformation: '(1) Encode N research-based best-practice constraints into a structured system prompt
    that overrides the agent''s default helpfulness orientation. (2) Design a platform that enforces sequential
    traversal of decomposed sub-problems, preventing out-of-order or skipped steps. (3) Embed expert-written
    step-by-step solutions into prompts as ground-truth anchors, replacing reliance on the model''s own
    generative accuracy.

    '
  invariant_exploited: 'The decomposition of a complex task into a sequence of sub-problems with known
    expert solutions is invariant across individual learner states; the same scaffolded sequence can be
    applied to any learner regardless of their starting point, while the agent''s constrained prompt ensures
    each interaction step remains within pedagogically productive bounds.

    '
  cost_paid: 'Significant upfront engineering cost: months of platform development, days of prompt iteration
    per lesson, and expert-written solutions for every problem. The approach does not scale to domains
    where expert solutions are unavailable or where problems cannot be cleanly decomposed into sequential
    sub-steps.

    '
  preconditions:
  - Domain knowledge is decomposable into a sequence of well-defined sub-problems with known correct solutions
  - Expert-written step-by-step solutions exist or can be authored for all target problems
  - The generative model is capable of reliably following structured instructional prompts
  - A platform or interface can be built to enforce sequential problem traversal
  failure_modes:
  - If expert solutions are absent or incorrect, the grounding mechanism fails and hallucination risk
    returns
  - If the domain requires open-ended exploration or creative synthesis, rigid sequential scaffolding
    may constrain rather than enable learning
  - If the generative model cannot reliably follow the structured prompt, pedagogical constraints degrade
    silently
  - High upfront preparation cost may make the approach impractical for rapidly changing or highly diverse
    content
sources:
- id: PMC-12179260
  title: 'AI tutoring outperforms in-class active learning: an RCT introducing a novel research-based
    design in an authentic educational setting'
  url: https://doi.org/10.1038/s41598-025-97652-6
solves:
- P-ai-tutoring-outperforms-in-class-active-learning-an-rct-
uses:
- pedagogical-constraint-encoding-via-prompt-engineering
- expert-solution-grounding-for-accuracy
breaks_obstacle:
- unguided-helpfulness-vs-learning-optimization-misalignment
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b98b8c1c70b3
  domain_engineer:
    role: eng-02
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 62.97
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
    exec_on: eng-00
    box: BoxA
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
- **What Was Getting In The Way:** Unguided generative AI chatbots are designed to be helpful rather than to promote learning, and they do not follow pedagogical best practices such as facilitating active learning, managing cognitive load, or promoting a growth mindset [s:004].
- **What Changed:** The authors engineered a custom AI tutor whose system prompt and platform structure explicitly encode seven research-based pedagogical best practices, then tested it head-to-head against a proven in-class active learning lesson in a randomized controlled crossover trial [s:007][s:017].
- **What Moved:** Students in the AI group exhibited a median post-score of M = 4.5 versus M = 3.5 for the in-class group, with median learning gains over double those of the in-class group (z = −5.6, p < 10⁻⁸), while spending a median of only 49 minutes on task versus 60 minutes in class [s:010][s:011].
- **One-Sentence Insight:** An AI tutor that is explicitly engineered around pedagogical best practices—rather than left as a generic helpful chatbot—produces significantly greater learning gains in less time than a well-run active learning classroom [s:016].
- **The Trick:** Embed step-by-step expert-written solutions into the AI tutor's prompts to prevent hallucinations, and use a platform that forces sequential problem-solving to maintain scaffolding [s:018][s:019].
- **Counterfactual:** Without the structured prompt engineering and sequential scaffolding, students would interact with an unguided chatbot that lets them complete assignments without engaging in critical thinking, as previous studies have shown [s:004][s:021].

## 1. What Was the Problem?
Passive lectures remain widespread in STEM courses despite being among the least effective modes of instruction, suffering from fixed pacing, lack of personalized feedback, and inconsistent engagement [s:005]. Active learning pedagogies like peer instruction improve over passive lectures, but any approach with one teacher and many students still cannot provide the individualized, self-paced, on-demand feedback that makes expert human tutoring the most efficient form of education [s:005][s:006]. Generative AI chatbots inspired visions of expert tutors available on demand, but previous studies showed mixed results: unguided use lets students complete assignments without critical thinking, and AI chatbots are not trained to follow pedagogical best practices [s:004]. The core problem was whether a carefully designed AI tutor could replicate the advantages of one-on-one expert tutoring—personalized feedback, self-pacing, cognitive load management, and growth mindset promotion—at scale, and whether it could outperform even a well-implemented active learning classroom [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous studies of AI-powered instruction showed limited reflection among students using ChatGPT without guidance, and reported declines in student performance when AI interactions lacked structure and did not encourage critical thinking [s:021]. The bottleneck was not the language model's raw capability but the absence of pedagogical structure: AI chatbots are generally designed to be helpful, not to promote learning, and they are not trained to follow best practices like facilitating active learning, managing cognitive load, or promoting a growth mindset [s:004]. A system prompt alone could not reliably provide enough structure to scaffold problems with multiple parts, because the AI tutor would occasionally discuss parts out of sequence or that were not immediately relevant [s:018]. Additionally, hallucinations by large language models posed a significant challenge for accuracy in educational use, since LLMs proceed by next-token prediction and can produce confidently wrong answers [s:019]. Prior approaches failed because they treated the AI as a generic Q&A tool rather than engineering it around the specific pedagogical mechanisms that make human tutoring effective [s:021].

## 3. What Solution Worked
The authors designed a custom AI tutor called "PS2 Pal" for a Harvard introductory physics course, embedding seven research-based best practices: facilitating active learning, managing cognitive load, promoting a growth mindset, scaffolding content, ensuring accuracy, delivering targeted and timely feedback, and allowing self-pacing [s:017]. Best practices (i–iii) were incorporated via a carefully engineered system prompt, while scaffolding (iv) required a platform that guided students sequentially through each part of each problem [s:018]. Accuracy (v) was ensured by enriching prompts with comprehensive, step-by-step expert-written answers rather than relying solely on GPT-4's generation [s:019]. The study used a rigorous crossover RCT design (N = 194) where each student experienced both the AI tutor and in-class active learning conditions, with identical content and worksheets, and tests constructed by a separate team member to prevent bias [s:036][s:038]. Students in the AI group showed a median post-score of M = 4.5 versus M = 3.5 for in-class active learning, with a Mann-Whitney test yielding z = −5.6, p < 10⁻⁸, and a regression-based effect size of 0.63 (underestimated due to ceiling effects; quantile regression gave 0.73–1.3 standard deviations) [s:010][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **System prompt engineering for pedagogical best practices:** The AI tutor's system prompt was designed with guidelines to facilitate active engagement, manage cognitive load, and promote a growth mindset—practices (i–iii) that generic chatbots lack [s:018].
2. **Sequential platform scaffolding:** Because a system prompt alone could not reliably scaffold multi-part problems, the platform was designed to guide students sequentially through each part of each problem, mirroring the instructor's approach in class [s:018].
3. **Expert-written step-by-step solutions embedded in prompts:** To prevent hallucinations, the authors did not rely solely on GPT-4 to generate solutions; instead they enriched prompts with comprehensive, pre-written step-by-step answers, ensuring accuracy (practice v) [s:019].
4. **Personalized, on-demand feedback:** The AI tutor provided timely, targeted feedback to each student's specific questions and needs (practice vi), something impossible to maintain in a typical classroom with one teacher and many students [s:020].
5. **Self-pacing:** Students controlled their own pace—70% spent less than 60 minutes on task, while 30% spent more—allowing students who needed more time to build understanding and students who were ahead to move faster [s:011][s:020].
6. **Rigorous crossover RCT with controlled confounds:** The study controlled for pre-test scores, midterm exam performance, FCI scores, prior ChatGPT experience, class topic, test version, and time on task, clustering at the student level [s:012].
7. **Result:** Students in the AI group performed substantially better on post-tests (p < 10⁻⁸, effect size 0.63–1.3 SD) while spending less time on task, and reported feeling significantly more engaged (Mean = 4.1 vs. 3.6, p < 0.0001) and more motivated (Mean = 3.4 vs. 3.1, p < 0.001) [s:013][s:015].

## 5. Concrete Walkthrough / Core Equation
The key quantitative finding is the crossover RCT's learning gain comparison. Students' learning gains were measured as the difference between post-test scores and the combined pre-test baseline (M = 2.75). The AI group's median post-score was M = 4.5, giving a median gain of 4.5 − 2.75 = 1.75, while the in-class group's median post-score was M = 3.5, giving a median gain of 3.5 − 2.75 = 0.75. The ratio of median gains is 1.75 / 0.75 ≈ 2.33, consistent with the paper's statement that AI-tutored gains were "over double" those of in-class active learning [s:010]. The following toy check verifies this arithmetic identity using fixed arrays [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Median scores from the RCT (s:010)
pre_test_baseline = 2.75   # combined pre-test median
ai_post = 4.5              # AI group median post-score
class_post = 3.5           # in-class active learning median post-score

# Compute median learning gains
ai_gain = ai_post - pre_test_baseline
class_gain = class_post - pre_test_baseline

# Verify gains
assert ai_gain == 1.75, f"AI gain should be 1.75, got {ai_gain}"
assert class_gain == 0.75, f"Class gain should be 0.75, got {class_gain}"

# Verify AI gains are over double class gains
ratio = ai_gain / class_gain
assert ratio > 2.0, f"Ratio should exceed 2.0, got {ratio}"
assert np.isclose(ratio, 1.75 / 0.75), "Ratio mismatch"
```

## 6. Verification & Where It Breaks
The study's strengths include a rigorous crossover RCT design at N = 194, controls for pre-test scores, midterm performance, FCI scores, prior ChatGPT experience, class topic, test version, and time on task, and tests constructed by a separate team member to prevent bias [s:012][s:038]. Results held across subpopulations with both lower and higher FCI scores (below and above 40%) and across degrees of scientific attitudes as gauged by the CLASS survey [s:032]. However, the study was conducted in a single course (Harvard Physical Sciences 2) during one semester, and the lessons covered topics at the understanding, applying, and analyzing levels of Bloom's Taxonomy—stages characterized by meaningful information delivery that appear particularly well suited for current generative AI tutors [s:026]. The accuracy of the AI tutor relied on pre-written expert answers rather than the model's own scientific reasoning, and the authors note that as generative AI models improve, future studies could explore whether similar efficacy could be achieved without provided solutions [s:028]. The significant overhead of preparing AI-supported lessons—converting content format, writing prompts, and iterating through test conversations over several days, plus months of platform development—remains a practical constraint [s:041]. The authors explicitly advise against using AI to entirely supplant in-class instruction, recommending instead a flipped classroom approach where AI handles initial material introduction and class time is reserved for higher-order skills [s:023][s:024].
