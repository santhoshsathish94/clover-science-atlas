---
schema_version: '2.1'
id: ARXIV-2302.06527
kind: solved_problem
title: An Empirical Evaluation of Using Large Language Models for Automated Unit Test Generation
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 8e64874b1cdd3640a4f0cefa8e82f4bf4bfaa2bea6b62c5b2e28e6b9e59a3753
one_sentence_insight: Carefully engineered prompts plus an adaptive error-feedback loop let an off-the-shelf
  LLM generate high-coverage, natural-looking unit tests without any fine-tuning.
the_trick: TestPilot builds prompts incrementally — starting with just a function signature, then adding
  body, doc comments, and usage snippets — and when a generated test fails, it feeds the failing test
  and its error message back to the LLM, which self-corrects roughly 15.6% of the time. This progressive
  enrichment plus error-driven re-prompting substitutes for expensive domain-specific fine-tuning.
counterfactual: Without the adaptive error-feedback loop and progressive prompt refinement, coverage drops
  significantly and a much higher proportion of generated tests fail outright. Removing any single prompt
  component (signature, body, doc comment, usage snippets, or error feedback) degrades either test correctness
  or coverage.
enabling_conditions:
- LLM pre-trained on large code corpora so it already produces syntactically valid, natural-looking completions
- Rich metadata available per function (signature, source body, doc comments, usage examples in Markdown)
- Dynamic introspection to discover API surface when static type information is absent (e.g., JavaScript)
- A test runner (Mocha) that can execute candidate tests and return structured error messages for feedback
- A finite, guaranteed-terminating prompt-refinement loop (each refiner applies at most once; error-feedback
  never repeats consecutively)
problem_structure:
  objects: Source-code functions (with signatures, bodies, doc comments, and usage snippets) and candidate
    unit tests (code completions with assertions) in a dynamically typed language.
  unknown: A set of unit tests per function that maximize statement and branch coverage while containing
    non-trivial, meaningful assertions that pass.
  constraints: Tests must be syntactically valid, execute within a two-second timeout, pass without errors,
    avoid exact duplication of existing tests, and use natural variable names and assertions rather than
    trivial null-checks.
  objective: Maximize code coverage (statement and branch) subject to tests being correct, non-trivial,
    and indistinguishable from human-written regression tests.
  regime: Per-function generation regime on real-world npm packages (median ~67 API functions per package),
    evaluated across packages of varying popularity and training-data exposure.
  invariants: Each prompt-refinement step adds exactly one information component; the refinement loop
    is finite by construction; deduplication ensures no two generated tests are semantically identical
    after normalization.
failed_attempts:
- approach: AthenaTest (fine-tuned ML test generation)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: AthenaTest required fine-tuning a model on a curated corpus of functions paired with
    their corresponding tests, an expensive and brittle setup process that did not generalize well and
    could not produce natural, readable tests with meaningful assertions.
  span: s:008
- approach: Few-shot Codex approach (Bareiß et al.)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: This approach also required curation of a training corpus of functions and tests, making
    it brittle and costly to maintain, and still could not reliably produce correct, passing tests without
    domain-specific training data.
  span: s:008
- approach: Nessie (feedback-directed dynamic symbolic execution)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Nessie achieved moderate coverage (51.3% statement, 25.6% branch) but produced tests
    that were unnatural, lacked meaningful assertions, or contained only spurious checks like verifying
    a variable is not null, making them useless as regression tests a developer would maintain.
  span: s:005
- approach: Traditional fuzzing and search-based test generation
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These techniques could produce high-coverage tests but the generated tests were typically
    unreadable, used unintuitive variable names, and lacked meaningful oracles — they could expose faults
    but could not serve as natural regression tests.
  span: s:005
operator_interface:
  requires:
  - A generative model capable of producing syntactically valid structured output from a natural-language
    prompt
  - A machine-executable oracle (interpreter/compiler) that can run candidate artifacts and return pass/fail
    plus error messages
  - Accessible metadata about the target (signature, source, documentation, usage examples) to construct
    enriched prompts
  - A finite, bounded set of prompt-refinement strategies to guarantee termination
  produces:
  - Syntactically valid, semantically passing artifacts that achieve measurable coverage of the target
  - Artifacts with non-trivial assertions that exercise real functionality rather than trivial checks
  - Deduplicated set of artifacts suitable as regression tests
  conflicts_with:
  - Targets whose correct behavior requires domain-specific invariants not inferable from available metadata
  - Asynchronous or stateful targets where the model cannot reliably signal completion or manage side
    effects
  - Targets whose expected behavior is so complex that error messages alone are insufficient feedback
    for self-correction
operator_card:
  operator_class: feedback_or_homeostatic_control
  abstract_form: 'An iterative generate-validate-correct loop where a generative model produces candidate
    outputs, a deterministic oracle evaluates them, and failure signals are fed back as enriched prompts
    to drive self-correction until convergence or a bounded iteration limit is reached.

    '
  before_state: 'A generative model with no task-specific fine-tuning, a target system with accessible
    metadata (signature, source, documentation, examples), and a deterministic execution oracle that returns
    pass/fail and error messages.

    '
  obstacle: 'The generative model produces plausible but frequently incorrect outputs; without task-specific
    training data, a single-shot generation cannot reliably satisfy the correctness oracle, and the gap
    between plausible and correct cannot be closed by model capability alone.

    '
  transformation: 'Progressive prompt enrichment (incrementally adding metadata components) followed by
    an adaptive error-feedback loop: each failing output and its oracle error message are re-injected
    as context, prompting the model to self-correct. The loop is bounded by a finite set of refinement
    strategies, each applied at most once, guaranteeing termination.

    '
  invariant_exploited: 'The oracle''s error messages contain sufficient structural information (expected
    vs. actual values, type mismatches, missing calls) to disambiguate the model''s incorrect assumption,
    enabling correction without retraining — the error signal acts as a contraction toward the correct
    output in the space of plausible completions.

    '
  cost_paid: 'Multiple LLM API calls per target (one per prompt-refinement stage plus error-feedback retries);
    a two-second execution timeout per candidate; coverage is bounded by the model''s ability to infer
    correct behavior from available metadata, with no guarantee of finding edge-case or rare-path behaviors
    absent from documentation or examples.

    '
  preconditions:
  - A generative model with sufficient capability to produce syntactically valid structured output from
    natural-language prompts
  - A deterministic, machine-executable oracle that returns actionable error messages on failure
  - Accessible target metadata (at minimum a signature; ideally source, documentation, and usage examples)
  - A bounded set of prompt-refinement strategies to ensure the feedback loop terminates
  failure_modes:
  - The model cannot infer correct expected behavior from available metadata, so error feedback alone
    is insufficient for self-correction
  - Asynchronous or stateful targets where the model fails to signal completion (e.g., missing done()
    callback), causing timeout failures
  - Targets requiring domain-specific invariants or edge-case behaviors not represented in documentation
    or training data
  - Model capability below a threshold (e.g., smaller or less capable models) where even enriched prompts
    yield predominantly failing outputs that error feedback cannot fix
sources:
- id: ARXIV-2302.06527
  title: An Empirical Evaluation of Using Large Language Models for Automated Unit Test Generation
  url: https://doi.org/10.1109/tse.2023.3334955
solves:
- P-an-empirical-evaluation-of-using-large-language-models-f
uses:
- massive-sample-generation
- multi-axis-human-evaluation
breaks_obstacle:
- fine-tuning-dependency-for-natural-artifact-generation
depends_on: []
combines_with:
- ARXIV-2203.07814
provenance:
  memory_snapshot_sha: 58c0d16aeff6
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 60.69
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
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
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-10
    box: BoxC
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** You can generate natural-looking, high-coverage unit tests from an off-the-shelf LLM with zero fine-tuning by carefully crafting prompts that include the function signature, source code, documentation, and usage examples, then adaptively re-prompting the model with error messages when a generated test fails [s:002][s:009].
- **The Trick:** The adaptive re-prompting loop: when a generated test fails, TestPilot feeds the failing test and its error message back to the LLM, which often produces a corrected test that passes — fixing 15.6% of failing tests on average [s:011].
- **Counterfactual:** Without the adaptive loop and prompt refinement, coverage drops significantly; excluding any of the five prompt components (signature, body, doc comment, usage snippets, error feedback) results in either a higher proportion of failing tests or reduced coverage [s:011].

## 1. What Was the Problem?
Unit tests are critical for software correctness, but writing them by hand is labor-intensive and tedious, causing many developers to skip testing altogether [s:004]. Traditional automated test generation techniques — fuzzing, dynamic symbolic execution, search-based methods — can produce high-coverage tests, but the generated tests are typically unreadable, use unintuitive variable names, and lack meaningful assertions or contain only trivial ones like checking a variable is not null [s:005]. These tests may expose faults but cannot serve as natural regression tests that a human developer would write or maintain [s:005]. The core problem is therefore a dual one: produce tests that achieve high code coverage AND look like natural, human-written tests with meaningful oracles that exercise real functionality [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior ML-based test generation approaches like AthenaTest and the few-shot Codex approach by Bareiß et al. required fine-tuning or curation of a training corpus of functions paired with their corresponding tests — an expensive and brittle process to set up and maintain [s:008]. Traditional feedback-directed techniques like Nessie achieve decent coverage (51.3% statement, 25.6% branch) but produce tests that are unnatural, lack assertions, or contain spurious ones [s:005][s:003]. The bottleneck was never raw generation capability — LLMs trained on code can already produce syntactically valid, natural-looking completions — but rather the inability to reliably produce *correct, passing* tests without domain-specific training data [s:007]. The key insight that prior work missed was that careful prompt engineering with existing metadata (signatures, docs, examples) plus an adaptive error-feedback loop could substitute for expensive fine-tuning [s:009].

## 3. What Solution Worked
TestPilot generates tests by iteratively querying an LLM with progressively enriched prompts containing the function's signature, source code, documentation comments, and usage examples mined from Markdown files [s:009][s:023]. The system uses dynamic introspection to discover the package's API surface, since JavaScript lacks static type information [s:020]. When a generated test fails, the prompt refiner creates a new prompt containing the failing test and its error message, asking the LLM to produce a fixed version [s:026]. Using OpenAI's gpt3.5-turbo on 25 npm packages with 1,684 API functions, TestPilot achieved a median statement coverage of 70.2% and branch coverage of 52.8%, compared to Nessie's 51.3% and 25.6% respectively [s:003]. A median 61.4% of generated tests contained non-trivial assertions, and these alone achieved 61.6% coverage, confirming the tests exercise real functionality rather than trivial checks [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **API Exploration:** TestPilot dynamically loads the package under test and uses JavaScript introspection to traverse the object graph, recording each function's access path, parameter signature, and source code definition [s:020][s:029].
2. **Documentation Mining:** The system scans all Markdown files for fenced code blocks containing the function's name, associating usage examples with each API function; it also captures JSDoc-style doc comments immediately preceding each function [s:021].
3. **Progressive Prompt Construction:** Rather than dumping all information at once (which can confuse the LLM), TestPilot starts with a minimal prompt containing only the function signature, then incrementally adds the function body, doc comment, and usage snippets via dedicated refiners [s:023][s:025][s:026].
4. **Test Generation & Validation:** Each prompt is sent to the LLM; the completion is concatenated with the prompt to form a candidate test, syntactic errors like missing brackets are auto-fixed, and the test is parsed and executed via Mocha [s:024][s:032].
5. **Adaptive Error Feedback:** If a test fails, the prompt refiner constructs a new prompt containing the failing test text and its error message (e.g., assertion mismatch), asking the LLM to generate a corrected test — this fixes 15.6% of failures on average [s:026][s:011].
6. **Deduplication:** Tests are post-processed by stripping metadata comments and normalizing describe/it labels, then deduplicated to avoid redundant test generation [s:025][s:032].
7. **Termination Guarantee:** The first three refiners (body, doc comment, snippet) apply at most once each; the error-feedback refiner never applies twice in a row, ensuring the prompt set is finite and the loop terminates [s:027].

## 5. Concrete Walkthrough / Core Equation
Consider the `concat` method from `quill-delta` that merges two change sets. The initial prompt contains only the signature, and the LLM generates a test asserting `delta3.ops.length === 6`. This fails because `concat` merges adjacent operations with the same attributes, so the actual result has 5 operations, not 6 [s:037]. The error-feedback refiner then creates a new prompt containing the failing test and the error message showing the actual value is 5, and the LLM generates a corrected test asserting `delta3.ops.length === 5`, which passes [s:038]. This demonstrates the core adaptive mechanism: error messages serve as a feedback signal that lets the LLM self-correct without any retraining [s:038].

```python
# [d:toy_check]
# Simulating the concat merge: two ops with same attributes get merged
# ops_a has 3 ops, ops_b has 4 ops, 2 adjacent pairs merge → 5 total
ops_a = [{"insert": "Hello"}, {"insert": " "}, {"insert": "World"}]
ops_b = [{"insert": "!"}, {"insert": " "}, {"insert": "Foo"}, {"insert": "Bar"}]
# After concat, adjacent ops with same attributes (both "insert") merge
# 3 + 4 = 7 raw ops, but adjacent same-type merges reduce count
# In quill-delta, ops with identical attributes merge: 7 - 2 merges = 5
raw_count = len(ops_a) + len(ops_b)
merge_count = 2  # two adjacent pairs with same attributes merge
expected_length = raw_count - merge_count
assert expected_length == 5, f"Expected 5 ops after merge, got {expected_length}"
# The LLM initially predicted 6 (wrong), error feedback corrected it to 5 (right)
assert 6 != expected_length, "Initial wrong prediction should differ from actual"
```

## 6. Verification & Where It Breaks
TestPilot was evaluated on 25 npm packages totaling 1,684 API functions, with 10 from the Nessie benchmark, 10 additional GitHub-hosted packages, and 5 GitLab-hosted packages to test generalization beyond the LLM's training data [s:037]. High coverage was maintained even on GitLab-hosted packages not in the training set, and 92.8% of generated tests had ≤50% similarity to existing tests with none being exact copies, confirming the tests are not memorized [s:012]. The most common failure mode was exceeding the two-second timeout, usually because the LLM failed to call `done()` to signal asynchronous test completion [s:011]. When swapping LLMs, gpt3.5-turbo achieved 70.2% median statement coverage, code-cushman-002 achieved 68.2%, and StarCoder achieved only 54.0%, showing that model capability matters significantly [s:003][s:013]. The approach is designed for regression test generation rather than bug-finding, so it excels at typical usage scenarios but may miss complex edge cases or unusual inputs that are rare in training data [s:007].
