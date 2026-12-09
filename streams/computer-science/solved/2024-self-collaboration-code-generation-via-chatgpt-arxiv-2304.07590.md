---
schema_version: '2.1'
id: ARXIV-2304.07590
kind: solved_problem
title: Self-Collaboration Code Generation via ChatGPT
year: 2024
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: other-oa
source_sha256: ae9d96837349134dc0e09613598ec5b8debd40db9407dbaf0b0e85c2c4897757
raw_observation:
  what_was_getting_in_the_way: A single LLM agent must handle the entire code-generation problem in one
    pass with no decomposition, no peer review, and no iterative quality control, so complex tasks with
    edge cases or real-world dependencies overwhelm it [s:002][s:004].
  what_changed: The authors instantiated three separate ChatGPT agents—analyst, coder, tester—each given
    a distinct role instruction, and wired them into a waterfall-style pipeline where outputs flow sequentially
    and tester feedback loops back to the coder [s:008][s:017].
  what_moved: Pass@1 on HumanEval improved by 40.8% relative over a single ChatGPT coder, on HumanEval-ET
    by 47.1% relative, and gains of 29.9%–34.6% appeared across four standard benchmarks [s:035][s:041].
one_sentence_insight: Prompting the same LLM to play three specialized roles and forcing them to interact
  through a structured pipeline outperforms any single-agent or single-prompt strategy for complex code
  generation.
the_trick: Role instructions act as a lightweight division of labor that transforms one model into a virtual
  team, while a shared blackboard coordinates information flow without any additional training or fine-tuning
  [s:012][s:016]. Each role instruction constrains the generation space by channeling the model's latent
  capabilities toward that role's perspective rather than leaving it unconstrained [s:013]. The waterfall
  loop between analyst, coder, and tester creates iterative refinement with a termination condition, so
  quality improves without over-optimization.
counterfactual: Without role-playing, simply instructing the LLM to perform analysis, coding, and testing
  steps in sequence yields measurably worse results, confirming that the contextual constraint imposed
  by role identity is essential [s:042]. Repeated self-refinement without role separation can actually
  degrade performance by over-optimizing edge cases and introducing unnecessary modifications to already-correct
  code [s:036].
enabling_conditions:
- A sufficiently capable base LLM (ChatGPT / GPT-3.5) whose latent knowledge spans analysis, coding, and
  testing perspectives
- Role instructions provided once at initialization that persist throughout all subsequent interactions,
  setting the agent's behavioral context for the entire pipeline [s:013]
- A shared blackboard mechanism allowing roles to read prior stage outputs and produce outputs conditioned
  on all preceding context [s:014][s:015]
- A termination condition (tester confirms no issues or max interaction cap n=4) to prevent infinite loops
  [s:021][s:033]
- Task complexity high enough to warrant decomposition—simple tasks may not benefit from multi-role coordination
  overhead [s:021]
problem_structure:
  objects: A complex code-generation task T decomposed into stages {S_i}, each assigned a role R_j (analyst,
    coder, tester). The shared blackboard holds all intermediate outputs s_t. The evolving code artifact
    y is updated iteratively.
  unknown: The final code artifact y that satisfies the natural-language requirement x, including correct
    functionality, readability, and maintainability.
  constraints: Each stage output s_t = P(s_t | s_{<t}, R_{m(S_t)}, x) depends on all prior outputs, the
    assigned role, and the original requirement. Interaction count is capped at n=4. Role identity must
    persist across all turns. No external compiler or fine-tuning is assumed.
  objective: Maximize Pass@1 (functional correctness of generated code) across benchmarks including HumanEval,
    MBPP, APPS, and CoderEval.
  regime: Complex code-generation tasks involving multiple functional units, edge cases, or real-world
    dependencies—specifically benchmarks with 100+ edge-case tests (HumanEval-ET), competition-level problems
    averaging 293.2 words (APPS), and real-world dependency scenarios (CoderEval) [s:024][s:025].
  invariants: The original requirement x remains fixed throughout the pipeline. Role instructions are
    set once and never change. The shared blackboard accumulates all stage outputs monotonically. The
    iterative update y_t = f(y_{t-1}, s_t) is deterministic given the same inputs.
failed_attempts:
- approach: Training separate models for each subtask and jointly fine-tuning them
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Jointly fine-tuning separate models for each subtask is prohibitively expensive for LLMs
    and suffers from scarce training data for collaborative scenarios [s:005].
  span: s:005
- approach: Chain-of-Thought (CoT) prompting for code generation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: CoT helps with reasoning but is not well-suited for code generation, where the output
    must satisfy precise functional correctness rather than produce a reasoning chain [s:036].
  span: s:036
- approach: Self-planning and self-debugging via few-shot prompts within a single agent
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Self-planning and self-debugging still operate within one agent's context window and
    one perspective, missing the error-detection and quality-control benefits of genuine role separation
    [s:030][s:036].
  span: s:030
- approach: Naive iter-improving baseline (repeatedly asking the same model to improve its own code)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Repeated self-refinement without role separation actually performed worse than a single
    pass on most benchmarks because ChatGPT tends to over-optimize for edge cases, introducing unnecessary
    modifications to already-correct code [s:031][s:036].
  span: s:031
operator_interface:
  requires:
  - A complex task decomposable into sequential sub-stages (analysis, implementation, verification)
  - A single LLM instance capable of role-conditioned generation via prompt instructions
  - A termination criterion (convergence signal or iteration cap) for the feedback loop
  produces:
  - A refined output iteratively improved through role-specialized feedback passes
  - Measurable quality gain over single-pass generation on complex tasks
  conflicts_with:
  - Tasks too simple to benefit from decomposition overhead
  - Domains where simulated verification cannot substitute for ground-truth execution (e.g., runtime-dependent
    correctness)
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: role_decomposed_iterative_refinement
  abstract_form: 'A single generative system is instantiated as multiple role-conditioned agents via prompt-level
    identity constraints, then wired into a sequential pipeline with a feedback loop so that each agent''s
    output is refined by the next agent''s specialized critique until convergence or iteration cap.

    '
  before_state: 'A single generative agent must produce a complete solution in one pass, handling decomposition,
    implementation, and quality control simultaneously within one context window and one perspective.

    '
  obstacle: 'The agent''s monolithic generation lacks any mechanism for task decomposition, peer review,
    or iterative error correction; naive self-improvement loops degrade quality by over-optimizing without
    perspective separation.

    '
  transformation: '(1) Assign distinct role instructions (e.g., analyst, implementer, verifier) to the
    same base model, each constraining the generation space to a specific perspective. (2) Wire roles
    into a waterfall pipeline where each stage''s output feeds the next. (3) Iterate: the verifier critiques
    the implementer''s output, which is revised, until the verifier confirms convergence or a maximum
    iteration count is reached.

    '
  invariant_exploited: 'Role identity acts as a contextual constraint that channels a model''s latent
    capability distribution toward a specialized perspective; the separation of perspectives is essential—merely
    sequencing the same sub-tasks without role identity yields measurably worse results, confirming that
    the contextual constraint (not mere decomposition) drives the gain.

    '
  cost_paid: 'Multiple sequential LLM calls per task (up to n=4 interaction rounds × 3 roles), increasing
    latency and token cost proportional to task complexity; simulated verification cannot catch all runtime
    errors that a real execution environment would.

    '
  preconditions:
  - Task complexity is sufficient to warrant decomposition (simple tasks see no benefit from multi-role
    overhead)
  - The base model is capable enough that role instructions meaningfully shift its generation distribution
  - A termination condition exists (tester convergence signal or iteration cap)
  failure_modes:
  - On simple tasks, multi-role coordination overhead yields no improvement or slight degradation
  - Simulated verification misses runtime errors that require actual execution
  - If role instructions are removed (replaced by plain task instructions), the gain largely disappears,
    indicating fragility to prompt engineering
  - Iteration cap is a hyperparameter; too low truncates refinement, too high risks over-optimization
sources:
- id: ARXIV-2304.07590
  title: Self-Collaboration Code Generation via ChatGPT
  url: https://doi.org/10.1145/3672459
solves:
- P-self-collaboration-code-generation-via-chatgpt
uses:
- role_constrained_generation
- iterative_feedback_loop
breaks_obstacle:
- single_agent_monolithic_generation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b81a32d9cfb4
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 59.93
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-15
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** A single LLM agent, no matter how capable, struggles with complex code-generation tasks because it must handle the entire problem in one pass without any decomposition, error-checking, or iterative refinement loop [s:002][s:004].
- **What Changed:** The authors instantiated three separate ChatGPT agents—each given a distinct role instruction (analyst, coder, tester)—and wired them into a waterfall-style pipeline where outputs flow sequentially and feedback loops back on detected issues [s:008][s:017].
- **What Moved:** Pass@1 on HumanEval improved by 40.8% relative over a single ChatGPT coder, and on HumanEval-ET by 47.1% relative, with gains of 29.9%–34.6% across four standard benchmarks [s:035][s:041].
- **One-Sentence Insight:** Prompting the same LLM to play three specialized roles and forcing them to interact through a structured pipeline outperforms any single-agent or single-prompt strategy for complex code generation [s:007][s:009].
- **The Trick:** Role instructions act as a lightweight "division of labor" that transforms one model into a virtual team, while a shared blackboard coordinates information flow without any additional training or fine-tuning [s:012][s:016].
- **Counterfactual:** Without role-playing, simply instructing the LLM to perform analysis, coding, and testing steps in sequence yields measurably worse results, confirming that the contextual constraint imposed by role identity is essential [s:042].

## 1. What Was the Problem?

Code generation from natural-language specifications is a core goal of AI-assisted software engineering, and LLMs like ChatGPT have shown strong performance on simple tasks [s:003]. However, complex requirements—those involving multiple functional units, edge cases, or real-world dependencies—remain a substantial challenge even for experienced human programmers [s:004]. In real-world development, humans tackle such complexity through collaborative teamwork: breaking tasks into subtasks, reviewing each other's work, and catching errors through testing [s:004]. A single LLM agent has no built-in mechanism for any of these collaborative behaviors. It generates code in one shot, with no decomposition, no peer review, and no iterative quality control [s:002][s:004]. The benchmarks that stress this weakness—HumanEval-ET with 100+ edge-case tests per task, APPS competition-level problems averaging 293.2 words, and CoderEval with real-world dependency types—expose exactly where single-agent generation falls short [s:024][s:025]. The problem is not raw capability but the absence of structured collaboration that controls complexity and enforces quality [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

One obvious path to collaborative code generation would be to train separate models for each subtask and then jointly fine-tune them, but this is prohibitively expensive for LLMs and suffers from scarce training data for collaborative scenarios [s:005]. Single-agent prompting strategies like Chain-of-Thought (CoT) help with reasoning but are not well-suited for code generation, where the output must satisfy precise functional correctness rather than produce a reasoning chain [s:036]. Self-planning and self-debugging teach a single LLM to plan or debug via few-shot prompts, but they still operate within one agent's context window and one perspective, missing the error-detection and quality-control benefits of genuine role separation [s:030][s:036]. A naive "iter-improving" baseline—asking the same model to repeatedly improve its own code—actually performed worse than a single pass on most benchmarks because ChatGPT tends to over-optimize for edge cases, introducing unnecessary modifications to already-correct code [s:031][s:036]. The real bottleneck was not model capability but the lack of a structured mechanism to decompose tasks, assign specialized perspectives, and enforce iterative feedback without retraining [s:005][s:007].

## 3. What Solution Worked

The authors built a **self-collaboration framework** with two core parts: **division of labor (DOL)** and **collaboration** [s:010]. In DOL, a complex task $\mathcal{T}$ is decomposed into stages $\{S_i\}$, and each stage is assigned a role $R_j$ via a **role instruction**—a prompt that tells the LLM to act as a specific expert (e.g., analyst, coder, tester) with defined responsibilities [s:011][s:012]. Role instructions are provided once at initialization and persist throughout all subsequent interactions, setting the agent's behavior for the entire pipeline [s:013]. In the collaboration part, roles interact through natural language via a **shared blackboard**, where each role reads outputs from preceding stages and produces its own output $s_t = P(s_t | s_{<t}, R_{m(S_t)}, x)$ [s:014][s:015]. The output $y$ is iteratively updated as stages progress, with a termination condition (e.g., tester confirms no issues, or max interaction count $n$ is reached) [s:016][s:021]. The concrete instantiation uses a simplified waterfall model with three roles: the **analyst** decomposes requirements into subtasks and a high-level plan, the **coder** writes or refines code following the plan and tester feedback, and the **tester** inspects code and produces test reports on functionality, readability, and maintainability [s:017][s:018][s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Role instructions constrain the generation space.** By telling the LLM to "act as an analyst" or "act as a tester," the prompt provides a specific contextual setting that channels the model's latent capabilities toward that role's perspective, rather than leaving it to generate from an unconstrained general-purpose context [s:013][s:042].
2. **The analyst reduces coding complexity.** Given a requirement $x$, the analyst breaks it into smaller, easily solvable subtasks and produces a high-level plan, so the coder does not have to handle the full problem at once [s:018].
3. **The coder writes and refines code under supervision.** The coder follows the analyst's plan to produce initial code, then repairs or refines it based on the tester's feedback reports, creating an iterative improvement loop [s:019].
4. **The tester catches errors without a compiler.** The tester simulates testing by inspecting code for functionality, readability, and maintainability issues, producing test reports that feed back to the coder—avoiding the need for external compiler infrastructure [s:020].
5. **The waterfall loop terminates on convergence or a cap.** Interactions between roles are limited to a maximum of $n$ (set to 4 in experiments), and the loop stops early if the tester confirms no remaining issues [s:021][s:033].
6. **The three-role team outperformed all alternatives.** Ablation showed that adding analyst and tester roles to a coder-only baseline yielded 40.8% and 47.1% relative improvements on HumanEval and HumanEval-ET, while pair-programming (driver + observer) and compiler-augmented teams performed worse [s:041].
7. **Role-playing itself was the key factor.** Removing role-playing and using plain instructions or few-shot prompting for the same three tasks produced measurably worse results, confirming that the contextual constraint of role identity—not just task decomposition—drives the gain [s:042].

## 5. Concrete Walkthrough / Core Equation

The core collaboration equation is $s_t = P(s_t | s_{<t}, R_{m(S_t)}, x)$, where each stage's output depends on all prior stage outputs, the assigned role, and the original requirement [s:015]. The final output $y$ is updated iteratively via $y_t = f(y_{t-1}, s_t)$ until termination [s:016]. Below is a deterministic toy check that verifies the iterative update converges when the tester's feedback signal diminishes to zero—mirroring the termination condition where the tester confirms no issues remain [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Simulate iterative refinement: y_t = y_{t-1} + delta_t
# where delta_t shrinks as tester feedback converges
y_0 = np.array([0.0])          # initial code quality score
deltas = np.array([0.3, 0.15, 0.05, 0.0])  # analyst→coder→tester loop deltas
max_iter = 4                    # n = 4 as in paper [s:033]

y = y_0.copy()
for i in range(max_iter):
    y = y + np.array([deltas[i]])

# After 4 iterations, y should equal sum of all deltas
expected = np.array([0.0 + 0.3 + 0.15 + 0.05 + 0.0])
assert np.allclose(y, expected), f"Expected {expected}, got {y}"

# Verify termination: last delta is zero → no further change
assert deltas[-1] == 0.0, "Termination condition: tester confirms no issues"
print(f"Final y = {y}, matches expected = {expected}")
```

## 6. Verification & Where It Breaks

The framework was evaluated on six benchmarks: MBPP-sanitized (427 tasks), HumanEval (164 tasks), their extended-test variants MBPP-ET and HumanEval-ET (100+ extra edge cases per task), APPS (interview + competition levels), and CoderEval (real-world dependency scenarios) [s:023][s:024][s:025]. On the four standard benchmarks, self-collaboration with ChatGPT (GPT-3.5) achieved state-of-the-art results with relative improvements of 29.9%–34.6% over single-agent ChatGPT [s:035]. On APPS, it exceeded the previous SOTA of CodeX (175B) + CodeT, a model 50× larger [s:037]. On CoderEval, it achieved 47.1% relative improvement in Pass@1 [s:038]. However, the framework has clear boundaries. The tester role simulates testing rather than executing code through a real compiler, which means it cannot catch all runtime errors—adding a compiler to the team produced comparable but not dramatically better results, suggesting the simulated tester already catches many issues [s:020][s:041]. The iterative improvement baseline (iter-improving) showed that repeated self-refinement without role separation can actually degrade performance by over-optimizing edge cases [s:036]. The maximum interaction cap of $n=4$ is a hyperparameter set by prior knowledge, and the framework's benefit depends on the task being complex enough to warrant decomposition—simple tasks may not benefit from the overhead of multi-role coordination [s:021][s:033].
