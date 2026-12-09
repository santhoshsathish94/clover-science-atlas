---
schema_version: '2.1'
id: PMC-10733136
kind: solved_problem
title: Autonomous chemical research with large language models
year: 2023
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c283850c0fded953ad2abf077aab38ce0794232844e0afa822b7ba120de800d9
one_sentence_insight: A GPT-4 agent called Coscientist autonomously designs, plans,
  and physically executes complex chemical experiments end-to-end by chaining web
  search, documentation retrieval, code execution, and robotic liquid handling.
the_trick: The Planner module decomposes every task into four discrete commands—GOOGLE,
  PYTHON, DOCUMENTATION, and EXPERIMENT—each routed to a specialized sub-module that
  returns results as user messages back to the Planner. This modular routing lets
  a single LLM orchestration layer acquire grounded knowledge from the internet, retrieve
  hardware-specific API documentation via ada-embedding vector search, execute and
  self-correct code in isolated containers, and issue physical robot commands without
  any human decision-making in the loop.
counterfactual: Without the DOCUMENTATION command's ada-embedding vector search over
  hardware API docs, Coscientist could not have correctly invoked the OT-2 heater–shaker
  module method after its initial error, and the Suzuki and Sonogashira reactions
  would not have executed successfully. Without the GOOGLE grounding step, the Planner
  would hallucinate chemical procedures with no access to real sources, as non-browsing
  models did catastrophically.
enabling_conditions:
- GPT-4 as the Planner LLM with strong instruction-following and JSON-schema output
  capability
- Four specialized sub-modules (GOOGLE, PYTHON, DOCUMENTATION, EXPERIMENT) each returning
  results as user messages to the Planner
- Ada-embedding vector search over OT-2 API documentation for hardware-specific retrieval
- Isolated Docker container execution for generated Python code with automatic error
  correction
- Physical OT-2 liquid handler with heater-shaker module and GC-MS analytical confirmation
- Symbolic laboratory language (SLL) pipeline with separate GPT-4 model for code retention
  and summarization
problem_structure:
  objects: Chemical reaction protocols, hardware API documentation sections, web search
    queries, Python code snippets, robotic liquid-handling commands, and reaction
    yield measurements across iteration sequences.
  unknown: The correct end-to-end sequence of commands (search queries, code, API
    calls, robot instructions) that synthesizes a target compound or maximizes reaction
    yield, plus the optimal reaction conditions within a bounded iteration budget.
  constraints: Each command must be one of four discrete types (GOOGLE, PYTHON, DOCUMENTATION,
    EXPERIMENT); physical hardware imposes fixed module capabilities and compound-space
    limits; optimization is capped at 20 iterations; output must conform to strict
    JSON schemas for downstream parsing.
  objective: Maximize reaction yield (normalized advantage metric) or correctly complete
    a synthesis plan, verified by analytical instrumentation such as GC-MS, without
    human decision-making intervention.
  regime: Small-sample iterative optimization (up to 20 iterations covering 5–7% of
    compound space) with real-time physical execution; knowledge retrieval spans open
    internet and proprietary hardware documentation.
  invariants: The Planner's decomposition into four command types remains fixed across
    all tasks; each sub-module returns results as user messages preserving the Planner's
    conversational context; the normalized advantage metric is non-decreasing by construction
    (cumulative maximum).
failed_attempts:
- approach: Non-browsing LLMs (GPT-3, Falcon-40B) for synthesis planning
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: GPT-3 performed significantly worse than GPT-4 and Falcon-40B failed
    in most cases, with all non-browsing models incorrectly synthesizing ibuprofen
    because they hallucinated chemical procedures without access to real documentation
    or web sources to ground their answers.
  span: s:014
- approach: LLM-generated chemical procedures without web grounding (e.g., direct
    nitration of nitroaniline)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Models proposed chemically plausible but experimentally inapplicable
    procedures such as direct nitration of nitroaniline, which would produce a mixture
    of compounds with only a very minor amount of the desired product, because the
    models lacked grounding in real experimental outcomes.
  span: s:014
- approach: GPT-3.5-enabled Web Searcher for optimization and synthesis tasks
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: GPT-3.5 trailed GPT-4 mainly because of its failure to follow specific
    instructions regarding output format, and in optimization tasks it produced very
    limited data points primarily because of its inability to output messages in the
    correct JSON schema.
  span: s:015
- approach: Existing information retrieval systems using inverted search indices or
    vector databases for hardware documentation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Existing retrieval systems relied on inverted search indices or vector
    databases, but neither approach natively accounted for synonyms or domain-specific
    terminology without query expansion, making them unable to reliably retrieve hardware-specific
    API instructions needed for robotic control.
  span: s:019
operator_interface:
  requires:
  - A large language model capable of multi-step instruction decomposition and tool-call
    routing
  - A set of heterogeneous external tools (web search, code interpreter, documentation
    retrieval, physical actuator) each exposing a callable interface
  - A task expressible as a finite sequence of sub-goals decomposable into tool invocations
  produces:
  - Grounded, tool-verified action sequences that close the loop from abstract goal
    to physical execution without human decision-making
  - Self-correcting execution traces where tool errors trigger re-routing through
    the same decomposition layer
  conflicts_with:
  - Tasks requiring continuous real-time feedback loops beyond discrete command decomposition
  - Domains where the orchestrating model lacks sufficient in-context reasoning to
    correctly route and interpret tool outputs
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A single orchestrating model decomposes an arbitrary high-level
    goal into a fixed vocabulary of discrete commands, each routed to a specialized
    sub-module, thereby reducing heterogeneous multi-domain tasks to a uniform command-dispatch-and-feedback
    loop.

    '
  before_state: 'A high-level goal in an open-ended domain with no unified mechanism
    to translate abstract intent into grounded, verifiable actions; candidate solutions
    are ungrounded text proposals with no path to physical or computational execution.

    '
  obstacle: 'Two coupled gaps: (1) the generative model hallucinates plausible-but-incorrect
    intermediate steps because it lacks access to live external knowledge sources,
    and (2) even a correct textual plan cannot be translated into domain-specific
    executable actions without a mechanism to interpret heterogeneous tool interfaces
    and symbolic action languages.

    '
  transformation: 'The orchestrating model partitions every task into a sequence of
    commands drawn from a small fixed command set (search, compute, retrieve-docs,
    act). Each command is dispatched to a specialized sub-module that encapsulates
    domain-specific execution (web retrieval, sandboxed code execution, embedding-based
    documentation lookup, physical device control). Sub-module outputs are returned
    as context to the orchestrator, which iteratively refines the plan, enabling self-correction
    on tool errors.

    '
  invariant_exploited: 'Compositional closure of the command vocabulary: any finite
    task in the target domain can be expressed as a finite sequence of commands from
    the fixed set, and each sub-module is a deterministic (or near-deterministic)
    mapping from command to result, so the orchestrator''s iterative refinement converges
    by reducing the residual gap between plan and grounded execution at each step.

    '
  cost_paid: 'Latency cost of sequential command dispatch and external tool invocation
    (web search, code execution, documentation retrieval); dependency on the orchestrating
    model''s in-context reasoning quality (weaker models fail at instruction-following
    and structured output formatting); bounded iteration budget (e.g., 20 optimization
    iterations) that caps exploration of the search space.

    '
  preconditions:
  - The orchestrating model must possess sufficient in-context reasoning to decompose
    goals and correctly format structured outputs (e.g., JSON) for downstream tool
    consumption
  - Each specialized sub-module must expose a well-defined callable interface with
    parseable input/output schemas
  - The task domain must be decomposable into a finite sequence of discrete commands
    from the fixed vocabulary
  failure_modes:
  - Orchestrating model fails to produce correctly formatted structured outputs (e.g.,
    invalid JSON), causing downstream tool invocation failures and truncated execution
  - Hallucinated intermediate steps that pass through all sub-modules without triggering
    error detection, yielding confidently wrong results
  - Task requires continuous or real-time feedback beyond discrete command boundaries,
    exceeding the decomposition granularity
  - Training data contamination in the orchestrating model confounds evaluation of
    genuine reasoning capability
sources:
- id: PMC-10733136
  title: Autonomous chemical research with large language models
  url: https://doi.org/10.1038/s41586-023-06792-0
solves:
- P-autonomous-chemical-research-with-large-language-models
uses: []
breaks_obstacle:
- llm-hallucinated-procedures-without-grounding
- ungrounded-plan-to-physical-execution-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 62.72
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A GPT-4-driven multi-module agent called Coscientist can autonomously design, plan, and execute complex chemical experiments—including palladium-catalysed cross-coupling reaction optimization—by chaining internet search, documentation retrieval, code execution, and robotic liquid handling without human decision-making [s:002][s:003].
- **The Trick:** The Planner module decomposes every task into four discrete commands—`GOOGLE`, `PYTHON`, `DOCUMENTATION`, and `EXPERIMENT`—each routed to a specialized sub-module, enabling modular knowledge acquisition and physical-world action from a single LLM orchestration layer [s:009].
- **Counterfactual:** Without the DOCUMENTATION command's ada-embedding vector search over hardware API docs, Coscientist could not have correctly invoked the OT-2 heater–shaker module method after its initial error, and the Suzuki and Sonogashira reactions would not have executed successfully [s:020][s:034].

## 1. What Was the Problem?
The central problem was whether a large language model could autonomously design, plan, and physically perform complex scientific experiments end-to-end, rather than merely suggesting text-based protocols [s:006]. Prior to this work, automation of chemical research existed in fragments—from autonomous reaction optimization to automated flow systems—but no system combined laboratory automation technologies with powerful LLMs into a single agent capable of independent experimental design and execution [s:006]. The authors posed three concrete questions: what are the capabilities of LLMs in the scientific process, what degree of autonomy can be achieved, and how can we understand the decisions made by autonomous agents [s:006]. The challenge spanned multiple domains simultaneously: synthesizing known compounds, navigating extensive hardware documentation, controlling liquid handling instruments with low-level instructions, and tackling tasks requiring simultaneous use of multiple hardware modules and integration of diverse data sources [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Non-browsing LLMs failed catastrophically on synthesis planning tasks: GPT-3 performed significantly worse than GPT-4, and Falcon-40B failed in most cases, with all non-browsing models incorrectly synthesizing ibuprofen [s:014]. Even when models produced chemically plausible answers, they lacked grounding—for example, some models proposed direct nitration of nitroaniline, which is not experimentally applicable because it would produce a mixture of compounds with a very minor amount of the desired product [s:014]. The bottleneck was twofold: first, LLMs hallucinated chemical procedures without access to real documentation or web sources; second, even a correct textual plan could not be translated into physical robot commands without a mechanism to interpret hardware-specific APIs and symbolic laboratory languages [s:017][s:019]. Existing information retrieval systems relied on inverted search indices or vector databases, but neither approach natively accounted for synonyms or domain-specific terminology without query expansion [s:019].

## 3. What Solution Worked
Coscientist solved the problem through a modular architecture where a GPT-4 Planner invokes four commands—`GOOGLE` for web search, `PYTHON` for code execution in an isolated Docker container, `DOCUMENTATION` for API retrieval via ada-embedding vector search, and `EXPERIMENT` for robotic control [s:009]. The DOCUMENTATION module embedded all sections of the OT-2 API documentation using OpenAI's ada model and performed distance-based vector search to retrieve relevant hardware instructions, which proved critical for operating the heater–shaker module [s:020]. For the ECL cloud laboratory's symbolic laboratory language (SLL), Coscientist used a prompt-to-SLL pipeline where documentation was processed through a separate GPT-4 model for code retention and summarization before the Planner generated executable SLL code [s:023]. The system successfully executed HPLC experiments on a caffeine standard sample and performed Suzuki–Miyaura and Sonogashira cross-coupling reactions on an OT-2 liquid handler, with gas chromatography–mass spectrometry confirming product formation at 9.53 min (biphenyl, fragment at 76 Da) and 12.92 min respectively [s:023][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The Planner receives a user goal and decomposes it into a sequence of `GOOGLE`, `PYTHON`, `DOCUMENTATION`, and `EXPERIMENT` commands, each routed to a specialized sub-module that returns results as user messages back to the Planner [s:009].
2. The `GOOGLE` command transforms prompts into appropriate web search queries, runs them against the Google Search API, browses web pages, and funnels answers back to the Planner, grounding chemical knowledge in real sources and avoiding hallucinations [s:010][s:015].
3. The `DOCUMENTATION` command performs retrieval and summarization of hardware documentation using ada embeddings and distance-based vector search, enabling the Planner to generate correct API calls for robotic liquid handlers [s:010][s:020].
4. The `PYTHON` command executes generated code in an isolated Docker container; if software errors occur, the Planner's language model fixes the code automatically [s:011].
5. For cross-coupling experiments, Coscientist searched the internet for reaction stoichiometries and conditions, selected correct coupling partners (never selecting phenylboronic acid for Sonogashira), calculated required volumes, and wrote a Python protocol for the OT-2 robot [s:031][s:033].
6. When an incorrect heater–shaker module method name was used, Coscientist autonomously consulted the OT-2 documentation via the DOCUMENTATION module, corrected the protocol, and executed it successfully [s:034].
7. For optimization tasks, Coscientist was given up to 20 iterations (accounting for 5.2% and 6.9% of the total space for the first and second datasets) to maximize reaction yield, using a normalized advantage metric where a value of one indicates the maximum yield is reached [s:040][s:041].

## 5. Concrete Walkthrough / Core Equation
The normalized advantage metric from the optimization experiments provides a concrete algebraic identity we can verify. Normalized advantage is defined as the ratio between advantage (difference between a given iteration yield and the average yield) and maximum advantage (difference between maximum and average yield) [s:041]. We construct a toy scenario with fixed yield values from a hypothetical 5-iteration optimization run and verify that the normalized advantage equals 1.0 when the maximum yield is found, equals 0.0 for a yield equal to the average, and falls below 0.0 for yields worse than average [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Fixed toy yields from a 5-iteration optimization run
yields = np.array([0.30, 0.45, 0.62, 0.72, 0.55])
avg_yield = np.mean(yields)          # average yield
max_yield = np.max(yields)           # maximum yield
max_advantage = max_yield - avg_yield  # maximum advantage

# Normalized advantage for each iteration
advantages = yields - avg_yield
normalized_advantages = advantages / max_advantage

# Verify: iteration 4 (index 3) has max yield -> normalized advantage = 1.0
assert np.isclose(normalized_advantages[3], 1.0), "Max yield iteration must give NMA=1.0"

# Verify: iteration 1 (index 0, yield=0.30) is below average -> negative normalized advantage
assert normalized_advantages[0] < 0.0, "Below-average yield must give negative normalized advantage"

# Verify: NMA (cumulative max of normalized advantage) is non-decreasing
nma = np.maximum.accumulate(normalized_advantages)
assert np.all(np.diff(nma) >= 0.0), "NMA must be non-decreasing"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The system's capabilities were verified across six distinct tasks with increasing complexity, from synthesis planning to fully autonomous cross-coupling experiments confirmed by GC-MS analysis [s:007][s:034]. The GPT-4-powered Web Searcher reached maximum scores across all trials for acetaminophen, aspirin, nitroaniline, and phenolphthalein in synthesis planning benchmarks [s:015]. However, the system has clear failure modes: GPT-3.5-enabled Web Searcher trailed GPT-4 mainly because of its failure to follow specific instructions regarding output format, and in optimization tasks GPT-3.5 produced very limited data points primarily because of its inability to output messages in the correct JSON schema [s:015][s:042]. The experimental setup was not yet fully automated—plates were moved manually—though no human decision-making was involved [s:031]. The compound space was limited by physical experimental capabilities, requiring computational experiments with RDKit to evaluate performance across larger compound libraries [s:035]. It remains unclear whether GPT-4's training data contained information from the optimization datasets, which would confound the initial model guess performance [s:042].
