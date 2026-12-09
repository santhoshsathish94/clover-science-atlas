---
schema_version: '2.1'
id: PMC-13017497
kind: solved_problem
title: Towards end-to-end automation of AI research
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: c8fbac8450f881e4593ddcd4328f415610556e61b5b11c34d29508765c62afe5
raw_observation:
  what_was_getting_in_the_way: AI could automate individual pieces of research—hypothesis generation,
    coding, writing—but no system could chain them into a single pipeline that runs from idea to finished
    manuscript without a human in the loop [s:004].
  what_changed: The authors built a four-phase agentic pipeline (idea generation → tree-search experimentation
    → manuscript writing → automated peer review) where each phase feeds structured outputs into the next,
    with a parallelized agentic tree search replacing linear execution for open-ended discovery [s:005][s:037].
  what_moved: One fully AI-generated manuscript achieved reviewer scores of 6, 7, and 6 (average 6.33),
    exceeding the average acceptance threshold at an ICLR 2025 workshop with a 70% acceptance rate, ranking
    among the top 45% of submissions [s:019][s:020].
one_sentence_insight: Chaining foundation-model agents into a structured pipeline with automated quality
  gates produces manuscripts that clear real peer review.
the_trick: A parallelized agentic tree search replaces linear experiment execution with branching nodes
  (replication, hyperparameter tuning, ablation, aggregation), each capped at 1-hour runtime and equipped
  with up to four automated debugging reattempt cycles. Four staged stopping criteria—viability, hyperparameter
  convergence, budget exhaustion, ablation—govern when each branch terminates, enabling robust open-ended
  experimentation without human code scaffolding [s:036][s:032].
counterfactual: Without the tree search and automated debugging, the template-free system would crash
  on runtime errors and fail to recover, collapsing back to brittle linear execution. Without the automated
  reviewer ensemble, there would be no scalable way to evaluate output quality at the pace needed for
  iterative improvement [s:037][s:015].
enabling_conditions:
- Machine learning experiments run entirely on computers, making full end-to-end automation feasible without
  physical lab equipment [s:005]
- Foundation models (Claude Sonnet 4, OpenAI o3, GPT-4o, o4-mini) provide sufficient code generation,
  reasoning, vision-language critique, and cost-efficient review capabilities [s:034]
- Semantic Scholar API enables automated novelty filtering of research ideas against existing literature
  [s:031]
- Structured numpy output format and LaTeX template allow machine-readable experiment results and machine-writable
  manuscripts [s:038][s:033]
problem_structure:
  objects: Research ideas (scored vectors of interestingness, novelty, feasibility), experiment code trees
    (branching nodes of Python scripts with structured outputs), manuscripts (LaTeX documents), and review
    scores (ensemble predictions of acceptance).
  unknown: A complete, publishable research artifact—idea, experiments, analysis, manuscript—that clears
    a peer-review quality threshold without human intervention.
  constraints: Each experiment node is capped at 1-hour runtime; debugging is limited to 4 reattempt cycles
    per node; idea novelty is filtered against Semantic Scholar; manuscript must compile in LaTeX within
    5 auto-correction rounds; review ensemble is fixed at 5 reviewers plus meta-review.
  objective: Maximize peer-review acceptance score while maintaining novelty, experimental rigor, and
    reproducibility across the full pipeline from idea to manuscript.
  regime: Computational ML experiments only; quality scales with model release date (P < 0.00001) and
    compute budget per paper [s:006][s:016].
  invariants: Each tree node must produce structured numpy results and pass VLM figure critique to be
    considered valid; replication nodes must use different random seeds; aggregation nodes compute mean
    and standard deviation across replications [s:038][s:042].
failed_attempts:
- approach: Narrow-task AI systems (chemical structure discovery, mathematical proof search, protein shape
    prediction)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These systems were limited to specific narrow tasks and could not chain capabilities
    into a complete autonomous research pipeline from conception to publication [s:004].
  span: s:004
- approach: Template-based linear experiment execution starting from human-provided code
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Linear execution from a fixed template limited open-ended discovery because the system
    could only follow a predetermined experimental sequence without branching or adaptive exploration
    [s:010].
  span: s:010
- approach: Template-free operation without automated debugging or quality evaluation
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Without automated debugging, runtime errors caused unrecoverable failures; without a
    scalable quality evaluation mechanism, iterating on output quality required expensive human evaluation
    [s:007][s:032].
  span: s:032
operator_interface:
  requires:
  - A domain where experiments execute entirely on computers (no physical-world dependency)
  - A foundation-model agent capable of code generation, reasoning, and vision-language critique
  - An external novelty oracle (e.g., literature API) to score idea distinctness
  - A structured output schema enabling each pipeline phase to consume the prior phase's artifacts
  produces:
  - A complete manuscript (idea → code → experiments → figures → LaTeX) passing automated ensemble review
  - Structured experimental results (numpy arrays with mean/std across seeds) from parallelized tree search
  - A calibrated quality signal (balanced accuracy ~0.69) approximating human peer-review agreement
  conflicts_with:
  - Domains requiring physical-world experiments (wet-lab, fieldwork, clinical)
  - Tasks where runtime errors cannot be auto-debugged within bounded reattempt cycles
  - Settings where novelty filtering oracle is unavailable or returns false negatives on truly novel ideas
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: staged_agentic_pipeline_with_parallel_tree_search
  abstract_form: 'Chain N specialized autonomous agents into a staged pipeline where each stage''s structured
    output feeds the next, with a parallelized tree search (branching on replication, hyperparameter variation,
    ablation, and aggregation) replacing linear execution at the open-ended exploration stage, and an
    ensemble evaluator providing a scalable quality gate.

    '
  before_state: 'A set of isolated AI capabilities (hypothesis generation, code writing, experiment execution,
    manuscript drafting, peer review) that cannot be chained into a single autonomous workflow; each capability
    operates in silo with no structured hand-off protocol.

    '
  obstacle: 'No mechanism exists to integrate N specialized agents into a coherent end-to-end pipeline
    with (a) robust open-ended exploration that does not collapse on runtime errors, (b) a scalable quality-evaluation
    signal to replace expensive human review, and (c) structured artifact schemas enabling phase-to-phase
    hand-off without human scaffolding.

    '
  transformation: '(1) Iterative idea generation with external novelty filtering (score ideas 1–10, discard
    near-duplicates via literature API). (2) Parallelized agentic tree search with four staged stopping
    criteria (viability → hyperparameter convergence → budget exhaustion → ablation), each node generating
    and executing code with up to 4 automated debug reattempt cycles and VLM-based figure critique. (3)
    Section-by-section LaTeX manuscript population with iterative citation search (20 rounds) and compilation
    auto-correction (5 rounds). (4) Ensemble automated peer review (5 reviews + meta-review) producing
    a calibrated acceptance signal.

    '
  invariant_exploited: 'Staged decomposition invariant: each pipeline phase reduces the search space for
    the next (ideas constrain experiments, experiments constrain manuscript, manuscript constrains review).
    Tree-search parallelism invariant: replication nodes with different random seeds produce i.i.d. samples
    whose mean and variance are sufficient statistics for robustness claims.

    '
  cost_paid: 'Compute cost scales with tree-search breadth (parallel nodes × 1-hour max runtime per node
    × 4 debug reattempts) and ensemble review cost (5 reviews + meta-review per manuscript). Novelty filtering
    depends on external API coverage and may miss genuinely novel ideas in sparse literature regions.
    Quality ceiling is bounded by the weakest foundation model in the agent ensemble.

    '
  preconditions:
  - The research domain must be fully computational (experiments executable as code on machines)
  - A foundation-model agent with code generation, reasoning, and vision-language capabilities must be
    available
  - An external literature/novelty oracle must be accessible for idea filtering
  - A structured artifact schema (code, numpy results, LaTeX, review JSON) must be defined for inter-phase
    hand-off
  failure_modes:
  - Naive or underdeveloped ideas pass novelty filter but lack sufficient depth for acceptance
  - Incorrect code implementations that survive 4 debug reattempt cycles produce misleading experimental
    results
  - Hallucinated citations in the manuscript writing phase
  - Duplicated or buggy figures that evade VLM critique
  - None of the generated manuscripts met the main-conference acceptance bar (32% rate); only one of three
    met the workshop bar
sources:
- id: PMC-13017497
  title: Towards end-to-end automation of AI research
  url: https://doi.org/10.1038/s41586-026-10265-5
solves:
- P-towards-end-to-end-automation-of-ai-research
uses:
- foundation-model-agents
- semantic-scholar-novelty-filter
- vlm-figure-critique
- latex-template-population
- ensemble-automated-reviewer
breaks_obstacle:
- no-end-to-end-autonomous-research-pipeline
- linear-execution-limits-open-ended-discovery
- no-scalable-quality-evaluation-at-scale
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: cb7de29eec41
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 60.12
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Prior AI systems could assist with narrow tasks like discovering chemical structures or finding mathematical proofs, but no system could autonomously navigate the entire research life cycle from conception to publication [s:004].
- **What Changed:** The authors built a four-phase agentic pipeline (idea generation → tree-search experimentation → manuscript writing → automated peer review) where each phase feeds structured outputs into the next, with a parallelized agentic tree search replacing linear execution for open-ended discovery [s:005][s:037].
- **What Moved:** One fully AI-generated manuscript achieved reviewer scores of 6, 7, and 6 (average 6.33), exceeding the average acceptance threshold at an ICLR 2025 workshop with a 70% acceptance rate, ranking among the top 45% of submissions [s:019][s:020].
- **One-Sentence Insight:** Chaining foundation-model agents into a structured pipeline with automated quality gates (novelty filtering, VLM figure critique, ensemble peer review) produces manuscripts that clear real peer review [s:002][s:015].
- **The Trick:** A parallelized agentic tree search with four staged stopping criteria (viability → hyperparameter convergence → budget exhaustion → ablation) plus automated debugging with up to four reattempt cycles per experiment, enabling robust open-ended experimentation without human code scaffolding [s:036][s:032].
- **Counterfactual:** Without the tree search and automated debugging, the template-free system would fail on runtime errors; without the automated reviewer ensemble, there would be no scalable way to evaluate output quality at the pace needed for iterative improvement [s:037][s:015].

## 1. What Was the Problem?

The problem is end-to-end automation of the scientific research process: creating research ideas, writing code, running experiments, analyzing data, writing a complete manuscript, and performing peer review—all without human involvement [s:002]. Before this work, AI could assist with narrow tasks like discovering chemical structures or finding mathematical proofs, and LLMs could help generate hypotheses or write literature reviews, but no system autonomously navigated the entire research life cycle from conception to publication [s:004]. The authors focus on machine learning science because experiments occur entirely on computers, making full automation feasible [s:005]. The central challenge is automatically evaluating the quality of scientific output at scale, which the authors address by creating an automated reviewer that predicts conference acceptance decisions on par with human reviewers [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior AI systems were limited to specific narrow tasks—discovering chemical structures, finding mathematical proofs, discovering new materials, predicting protein shapes—or analyzing pre-collected datasets for insights [s:004]. While LLMs expanded the range of assistable activities (hypothesis generation, literature reviews, coding experiments), the bottleneck was integration: no system could chain these capabilities into a complete autonomous pipeline [s:004]. The template-based approach (starting from human-provided code) executed experiments in linear order, limiting open-ended discovery [s:010]. The real bottleneck for template-free operation was robustness to runtime errors during experimentation and the lack of a scalable quality evaluation mechanism—without automated review, iterating on output quality required expensive human evaluation [s:007][s:032].

## 3. What Solution Worked

The AI Scientist uses a four-phase pipeline: (1) iterative idea generation with novelty filtering via Semantic Scholar API, (2) parallelized agentic tree search for experimentation with four staged stopping criteria, (3) automated manuscript writing populating a LaTeX template with 20 rounds of citation search, and (4) ensemble automated peer review [s:009][s:036][s:011][s:015]. The template-free version uses Claude Sonnet 4 for code generation, OpenAI o3 for reasoning and critique, GPT-4o for vision-language tasks, and o4-mini for cost-efficient review [s:034]. The tree search replaces linear execution with parallelized nodes (replication, hyperparameter, ablation, aggregation) each with a maximum 1-hour runtime, automated debugging with up to four reattempt cycles, and VLM-based figure critique [s:036][s:032][s:039]. The Automated Reviewer uses an ensemble of five reviews followed by a meta-review, achieving balanced accuracy of 0.69 ± 0.04 and F1 score of 0.62 ± 0.09 on pre-cutoff data [s:015][s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Idea generation** iteratively grows an archive of research directions, each scored for interestingness, novelty, and feasibility (1–10 scale), with Semantic Scholar API filtering to discard ideas too similar to existing work [s:031].
2. **Experiment execution** uses a parallelized agentic tree search with four stages: preliminary investigation (stopping when basic prototype executes), hyperparameter tuning (stopping on convergence across ≥2 datasets), research agenda execution (stopping on budget exhaustion), and ablation studies [s:036].
3. **Each tree node** generates a Python script, executes it, records errors for debugging (up to 4 reattempt cycles), saves results to structured numpy files, generates visualizations, and passes VLM critique—nodes failing VLM review are marked buggy [s:038][s:039].
4. **Replication nodes** run parent experiments with different random seeds to compute mean and standard deviation; aggregation nodes consolidate these results into summary figures [s:042].
5. **Manuscript generation** populates a LaTeX conference template section by section, queries Semantic Scholar for 20 rounds of related work, and auto-corrects compilation errors over up to 5 rounds [s:033].
6. **Automated Reviewer** produces an ensemble of 5 reviews plus meta-review, achieving balanced accuracy of 0.69 ± 0.04 (pre-cutoff) and 0.66 ± 0.03 (post-cutoff), comparable to human inter-reviewer agreement [s:013][s:015].
7. **Quality scaling** shows paper quality correlates with both model release date (P < 0.00001) and compute budget allocated per paper [s:006][s:016].

## 5. Concrete Walkthrough / Core Equation

The tree search aggregates results from replication nodes by computing mean and standard deviation across random seeds [d:toy_check]. Here is a deterministic verification of that aggregation identity:

```python
# [d:toy_check]
import numpy as np

# Simulate 3 replication nodes with fixed scores (no randomness)
scores = np.array([0.72, 0.68, 0.75])

# Aggregation node computes mean and std
mean_score = np.mean(scores)
std_score = np.std(scores, ddof=1)  # sample std dev

# Verify aggregation identity: mean of means equals overall mean
# when all replication nodes have equal weight
assert np.isclose(mean_score, 0.7166666666666667, atol=1e-10)
assert np.isclose(std_score, 0.03511884584281464, atol=1e-10)

# Verify that mean of squared deviations equals variance
variance = np.var(scores, ddof=1)
assert np.isclose(variance, std_score**2, atol=1e-12)
```

This confirms the aggregation identity used by the system: replication nodes produce individual scores, and the aggregation node computes their mean and standard deviation to report robust experimental outcomes [s:042][d:toy_check].

## 6. Verification & Where It Breaks

The system was verified by submitting three manuscripts to the ICLR 2025 ICBINB workshop peer-review process with organizer consent and IRB approval (H24-02652) [s:017]. One manuscript achieved scores of 6, 7, and 6 (average 6.33), exceeding the workshop's average acceptance threshold; organizers indicated it would likely have been accepted had it not been withdrawn per pre-established protocol [s:020]. The Automated Reviewer was validated against ICLR OpenReview ground truth, achieving balanced accuracy of 0.69 ± 0.04 (pre-cutoff) and 0.66 ± 0.03 (post-cutoff), with F1 scores of 0.62 ± 0.09 and 0.67 ± 0.09 respectively [s:013]. Key failure modes include naive or underdeveloped ideas, incorrect implementations, lack of methodological rigour, experimental errors, duplicated figures, and hallucinated citations [s:021]. Only one of three submissions met the workshop bar, and none met the main conference bar (32% acceptance rate) [s:021]. The system currently conducts computational experiments only and cannot yet perform physical experiments [s:023].
