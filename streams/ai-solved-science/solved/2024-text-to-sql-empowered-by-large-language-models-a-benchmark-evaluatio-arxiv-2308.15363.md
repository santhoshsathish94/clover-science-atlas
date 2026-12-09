---
schema_version: '2.1'
id: ARXIV-2308.15363
kind: solved_problem
title: 'Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation'
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 49cbc2baa6439ac7c16fe1b2dbe72d38031011c062a7715110e4da9f3bf767a7
raw_observation:
  what_was_getting_in_the_way: Prior Text-to-SQL prompt engineering studies used wildly different question
    representations, example selection strategies, and example organizations, each tested on different
    LLMs inside different frameworks, making fair comparison impossible and leaving the role of individual
    prompt components unclear [s:005][s:027].
  what_changed: The authors ran a systematic, controlled benchmark over five question representations,
    four example selection strategies, and three example organization strategies on four LLMs, then composed
    the best-performing choices into a single integrated pipeline called DAIL-SQL [s:012][s:013].
  what_moved: Spider leaderboard execution accuracy rose from the prior state-of-the-art of 85.3% to 86.6%,
    a 1.3% improvement, while using fewer tokens than previous top solutions [s:012][s:014].
one_sentence_insight: The bottleneck was not the LLM's raw capability but the lack of a controlled, systematic
  comparison of prompt engineering knobs whose best individual choices, when composed, yield a new state
  of the art.
the_trick: DAIL Selection masks domain-specific words in both target and candidate questions, ranks by
  Euclidean distance of masked embeddings, then filters by a pre-predicted SQL query similarity threshold
  τ, ensuring selected examples are relevant on both the question and query axes [s:040]. DAIL Organization
  keeps question-SQL pairs but strips the database schema from each example to save tokens while preserving
  the mapping signal [s:041]. Together with Code Representation Prompt, these three best-performing components
  compose into a pipeline that beats prior SOTA with fewer tokens [s:012][s:014].
counterfactual: Without the systematic ablation, practitioners would have continued guessing which prompt
  components matter, and the 1.3% gain from composing Code Representation Prompt with skeleton-aware selection
  and schema-free organization would have remained undiscovered [s:027][s:042].
enabling_conditions:
- A controlled benchmark environment where all prompt components are tested on the same LLMs under identical
  conditions, isolating each factor's contribution [s:013]
- Availability of pre-trained LLMs with strong code understanding, enabling Code Representation Prompt
  to leverage pre-training on SQL and code corpora [s:042]
- Access to a large candidate pool of question-SQL pairs for dual-similarity example selection (masked
  question embedding + pre-predicted SQL query filter) [s:040]
- Token-efficiency awareness as a first-class metric, motivating schema-free example organization that
  preserves mapping signal at lower cost [s:011][s:014]
problem_structure:
  objects: 'A natural language question Q over a relational database schema S (tables, columns, types,
    primary/foreign keys), a candidate pool of (question, SQL) example pairs, and a set of prompt engineering
    knobs: question representation R, example selection strategy E_sel, and example organization strategy
    E_org.'
  unknown: The optimal composition (R*, E_sel*, E_org*) that maximizes execution accuracy of the generated
    SQL query on a held-out benchmark, subject to a token budget.
  constraints: Each knob is discrete and independently variable; the LLM is a fixed black box whose weights
    are not modified during prompting; token cost grows with schema complexity and number of examples;
    the pre-predicted SQL query s' used in DAIL Selection is itself an approximation of the true SQL s*.
  objective: Maximize execution accuracy on the Spider benchmark while minimizing token consumption per
    API call.
  regime: Cross-domain Text-to-SQL with a fixed set of open-weight and API LLMs; the benchmark evaluates
    generalization to unseen databases, not in-domain memorization.
  invariants: The database schema S is fixed per query; the question-SQL mapping signal (the translation
    pattern from natural language to SQL syntax) must be preserved in any example organization; the LLM's
    pre-training on code corpora is a fixed resource that Code Representation Prompt exploits but does
    not alter.
failed_attempts:
- approach: Heterogeneous prompt designs (Basic, Text, OpenAI Demo, Code, Alpaca SFT) tested on different
    LLMs with different frameworks
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Each representation was tested on a different LLM inside a different framework, so the
    effect of any single prompt component (instruction text, rule implications, foreign key inclusion)
    was confounded with model and framework differences, making fair comparison impossible [s:021][s:027].
  span: s:027
- approach: Single-signal example selection (Question Similarity QTSS, Masked Question Similarity MQSS,
    Query Similarity QRSS)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Each selection strategy used only one signal—either question text or SQL query alone—ignoring
    the other axis, so examples that looked similar on one dimension but diverged on the other were selected,
    degrading the in-context learning signal [s:031][s:032][s:033][s:034][s:035].
  span: s:031
- approach: Full-Information Organization (FIO) preserving complete schema per example
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: FIO preserved example quality but consumed a large number of tokens per example because
    the full database schema was repeated for each example, making the approach token-inefficient and
    expensive at API scale [s:037][s:038].
  span: s:037
- approach: SQL-Only Organization (SOO) stripping question text from examples
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: SOO saved tokens but destroyed the question-SQL mapping that teaches the LLM the translation
    pattern from natural language to SQL, leaving only raw SQL examples without the linguistic signal
    needed for in-context learning [s:038].
  span: s:038
- approach: Open-source LLMs left unstudied for Text-to-SQL prompting
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Open-source LLMs were virtually unstudied for Text-to-SQL despite growing capabilities,
    leaving a gap in observable evidence about whether representation strategy and model scale interact
    differently for open vs. closed models [s:006].
  span: s:006
operator_interface:
  requires:
  - A multi-dimensional design space of interchangeable pipeline components with no prior controlled comparison
  - A measurable end-task metric (e.g., accuracy) and a secondary resource metric (e.g., token cost)
  - A candidate pool from which examples or sub-components can be selected and ranked
  produces:
  - A composed pipeline of individually optimal component choices that outperforms any single-component
    baseline
  - '{''A token-efficiency guarantee'': ''the composed pipeline achieves higher accuracy at lower resource
    cost than prior top solutions''}'
  conflicts_with:
  - When the pre-predicted approximation used for filtering is too poor, the filter discards genuinely
    useful candidates
  - When domain-specific vocabulary in the input carries critical structural signal, masking that vocabulary
    degrades selection quality
  - When per-example context (e.g., schema) is essential for correct output, removing it to save resources
    reverses the efficiency gain
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: controlled_ablation_composition
  abstract_form: 'Systematically ablate each dimension of a multi-component pipeline under controlled
    conditions, then compose the individually best-performing choices into a single integrated pipeline
    that outperforms any single-component baseline while reducing resource cost.

    '
  before_state: 'Multiple heterogeneous pipeline designs exist, each varying several components simultaneously,
    tested on different backends with different evaluation frameworks, making fair comparison and component
    attribution impossible.

    '
  obstacle: 'The combinatorial design space of pipeline components cannot be explored by ad-hoc trial
    because confounded variations across dimensions prevent isolating each component''s marginal contribution,
    leaving practitioners unable to identify which knobs matter.

    '
  transformation: '(1) Fix all dimensions except one and sweep that dimension under identical conditions
    to isolate each component''s effect; (2) select the best-performing value for each dimension independently;
    (3) compose the selected values into a single pipeline; (4) apply a dual-signal filtering step (mask
    domain-specific tokens, rank by embedding distance, then filter by a secondary similarity threshold)
    to select the most relevant examples from a candidate pool; (5) strip redundant per-example context
    to reduce resource cost while preserving the core mapping signal.

    '
  invariant_exploited: 'Component-wise additivity of contributions: when each dimension is varied in isolation,
    the best individual choices compose to yield a pipeline at least as good as any prior heterogeneous
    design, because confounding interactions are eliminated by the controlled sweep.

    '
  cost_paid: 'The controlled ablation requires running O(|D1| × |D2| × ... × |Dn|) or O(sum of dimension
    sizes) experiments, which is expensive upfront; the dual-signal filtering depends on a pre-predicted
    approximation whose quality bounds the filter''s precision; masking domain-specific tokens loses signal
    in domains where vocabulary itself encodes structural information.

    '
  preconditions:
  - A multi-dimensional pipeline design space where each dimension has a small, enumerable set of candidate
    strategies
  - A consistent evaluation metric and backend on which all candidates can be compared under identical
    conditions
  - A candidate pool large enough that example selection (not just organization) materially affects output
    quality
  - A secondary resource metric (e.g., token count, latency) that can be traded against accuracy
  failure_modes:
  - When the pre-predicted approximation used for the secondary similarity filter is poor, the filter
    discards genuinely useful candidates, degrading selection below single-signal baselines
  - When domain-specific vocabulary in the input carries critical structural signal, masking that vocabulary
    removes the very information needed for correct ranking
  - When per-example context is essential for correct output (e.g., complex relational schemas), stripping
    it to save resources reverses the efficiency gain into an accuracy loss
  - When component interactions are strongly non-additive, independently optimal choices may not compose
    to an optimal pipeline, and the controlled ablation misses the interaction effect
sources:
- id: ARXIV-2308.15363
  title: 'Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation'
  url: https://doi.org/10.14778/3641204.3641221
solves:
- P-text-to-sql-empowered-by-large-language-models-a-benchma
uses:
- controlled-ablation-composition
breaks_obstacle:
- heterogeneous-design-comparison-blindness
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: ad3d32361a09
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.53
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior Text-to-SQL prompt engineering studies used wildly different question representations, example selection strategies, and example organizations, each tested on different LLMs inside different frameworks, making fair comparison impossible and leaving the role of individual prompt components (foreign keys, rule implications, instruction text) unclear [s:005][s:027].
- **What Changed:** The authors ran a systematic, controlled benchmark over five question representations, four example selection strategies, and three example organization strategies on four LLMs, then composed the best-performing choices into a single integrated pipeline called DAIL-SQL [s:012][s:013].
- **What Moved:** Spider leaderboard execution accuracy rose from the prior state-of-the-art of $85.3\%$ to $86.6\%$, a $1.3\%$ improvement, while using fewer tokens than previous top solutions [s:012][s:014].
- **One-Sentence Insight:** The bottleneck was not the LLM's raw capability but the lack of a controlled, systematic comparison of prompt engineering knobs—question representation, example selection, and example organization—whose best individual choices, when composed, yield a new state of the art [s:002][s:008].
- **The Trick:** DAIL Selection masks domain-specific words in both target and candidate questions, ranks by Euclidean distance of masked embeddings, then filters by a pre-predicted SQL query similarity threshold $\tau$, while DAIL Organization keeps question-SQL pairs but strips the database schema from each example to save tokens [s:040][s:041].
- **Counterfactual:** Without the systematic ablation, practitioners would have continued guessing which prompt components matter, and the $1.3\%$ gain from composing Code Representation Prompt with skeleton-aware selection and schema-free organization would have remained undiscovered [s:027][s:042].

## 1. What Was the Problem?

Text-to-SQL maps a natural language question on a relational database into a correct SQL query, bridging non-expert users and database systems [s:015]. Before LLMs, encoder-decoder models trained on Text-to-SQL corpora dominated the task [s:004][s:016]. LLMs like GPT-4 and LLaMA emerged as a new paradigm, but the core challenge shifted from model training to prompt engineering: how to represent the question, select examples, and organize them so the LLM generates the right SQL [s:004][s:017]. The problem was compounded by three gaps: no systematic comparison of prompt engineering strategies existed, open-source LLMs were virtually unstudied for Text-to-SQL, and token efficiency—critical because API calls are expensive and rate-limited—was ignored [s:005][s:006][s:007]. Without a controlled benchmark, progress was ad hoc and irreproducible.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work used heterogeneous prompt designs—Basic Prompt, Text Representation Prompt, OpenAI Demonstration Prompt, Code Representation Prompt, Alpaca SFT Prompt—each tested on different LLMs with different frameworks, making fair comparison impossible [s:021][s:027]. Even within similar representations, small details like whether a pound sign `#` separates prompt from response caused significant performance drops [s:005]. For example selection, strategies like Random, Question Similarity (QTSS), Masked Question Similarity (MQSS), and Query Similarity (QRSS) each used only one signal (question text or SQL query alone), ignoring the other [s:031][s:032][s:033][s:034][s:035]. For example organization, Full-Information Organization (FIO) preserved quality but consumed many tokens, while SQL-Only Organization (SOO) saved tokens but destroyed the question-SQL mapping that teaches the LLM the translation pattern [s:037][s:038]. Open-source LLMs were left unstudied despite their growing capabilities [s:006]. Token efficiency was flagged as an open question with an observed inverted-U accuracy-vs-prompt-length curve but no systematic resolution [s:007].

## 3. What Solution Worked

The authors systematically evaluated five question representations, four example selection strategies, and three example organization strategies across four LLMs, then composed the best choices into DAIL-SQL [s:013]. For question representation, they adopted Code Representation Prompt (CRP), which presents `CREATE TABLE` SQL statements with column types and primary/foreign keys, because it gives the LLM full database structure information and leverages the LLM's pre-training on code corpora [s:042]. For example selection, DAIL Selection combines masked question similarity (Euclidean distance on embeddings with domain-specific words masked) with a pre-predicted SQL query similarity filter at threshold $\tau$, ensuring selected examples are relevant on both the question and query axes [s:040]. For example organization, DAIL Organization presents question-SQL pairs without the database schema in each example, preserving the mapping signal while cutting token cost [s:041]. This integrated pipeline achieved $86.6\%$ execution accuracy on Spider, surpassing the prior best of $85.3\%$ by $1.3\%$ with fewer tokens [s:012][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Systematic representation ablation:** Five question representations (Basic, Text, OpenAI Demo, Code, Alpaca SFT) were tested under zero-shot conditions on multiple LLMs, isolating the effect of instruction text, rule implications, and foreign key inclusion [s:021][s:022][s:023][s:024][s:025][s:026].
2. **Code Representation Prompt selected:** CRP was chosen because it encodes full database structure (column types, primary/foreign keys) in SQL syntax that LLMs already understand from code pre-training, enabling better JOIN clause prediction [s:042].
3. **Example selection via dual similarity:** DAIL Selection first masks domain-specific words (table names, column names, values) in both target and candidate questions, ranks candidates by Euclidean distance of masked embeddings, then filters by cosine similarity between a pre-predicted SQL query $s'$ and each candidate's SQL $s_i$ above threshold $\tau$ [s:040].
4. **Token-efficient example organization:** DAIL Organization keeps the question-SQL pair for each example but removes the per-example database schema, trading a small amount of redundancy for a large token saving while preserving the question-to-SQL mapping signal [s:041].
5. **Open-source LLM exploration:** The authors evaluated open-source LLMs under both in-context learning and supervised fine-tuning, finding that increasing model scale and alignment quality significantly benefits performance, and that representation strategy matters equally for SFT [s:010].
6. **Token efficiency measured:** All strategies were compared under a token-efficiency metric across the full pipeline, confirming that DAIL-SQL achieves its accuracy gain with lower token cost than prior top solutions [s:011][s:014].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny Text-to-SQL scenario with a database `students(dept_id, name, gpa)` and a target question "Which students have high GPA?" [d:toy_check]. DAIL Selection masks domain-specific tokens in the target question and candidate questions, computes Euclidean distances on masked embeddings, then filters by SQL similarity. We verify the core algebraic identity: the Euclidean distance between two 2-dimensional masked question embeddings equals the square root of the sum of squared differences, which is the ranking metric used in DAIL Selection [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two masked question embeddings (2D toy vectors)
q_target_masked = np.array([0.9, 0.1])   # "Which students have high GPA?" masked
q_cand1_masked  = np.array([0.8, 0.2])   # "Which students score high?" masked
q_cand2_masked  = np.array([0.1, 0.9])   # "How many departments exist?" masked

# Euclidean distance (DAIL Selection ranking metric)
dist1 = np.sqrt(np.sum((q_target_masked - q_cand1_masked) ** 2))
dist2 = np.sqrt(np.sum((q_target_masked - q_cand2_masked) ** 2))

# Verify: cand1 (similar question) is closer than cand2 (different domain)
assert dist1 < dist2, "Similar question should be closer"

# Verify exact value: sqrt((0.9-0.8)^2 + (0.1-0.2)^2) = sqrt(0.02)
assert np.isclose(dist1, np.sqrt(0.02)), "Euclidean distance must match formula"

# Verify ranking: sorted candidates put cand1 first
order = np.argsort([dist1, dist2])
assert order[0] == 0, "Most similar candidate ranks first"
```

## 6. Verification & Where It Breaks

The $86.6\%$ execution accuracy on Spider is the primary empirical verification, measured against the prior state-of-the-art of $85.3\%$ [s:012][s:014]. The systematic ablation across five representations, four selection strategies, and three organization strategies on four LLMs provides internal verification that each component contributes [s:013]. However, the approach has clear boundaries. First, DAIL Selection depends on a pre-predicted SQL query $s'$ as an approximation of the true SQL $s^*$; if the preliminary model generates a poor approximation, the query similarity filter at threshold $\tau$ may discard genuinely useful examples [s:034][s:040]. Second, the masking step removes domain-specific words, which could hurt performance in cross-domain scenarios where domain vocabulary itself carries signal about query structure [s:033][s:040]. Third, the token-efficiency gain from DAIL Organization comes from removing per-example schema; in databases with complex schemas where schema information is critical for correct JOINs, this trade-off may reverse [s:041][s:042]. Fourth, the study focuses on cross-domain Text-to-SQL where the target database is not in the candidate set, so results may not transfer to in-domain settings where exact schema matches exist [s:030]. Finally, the open-source LLM exploration showed that supervised fine-tuning can decrease in-context learning capability, meaning the optimal strategy may differ depending on whether the deployment uses prompting or fine-tuning [s:010].
