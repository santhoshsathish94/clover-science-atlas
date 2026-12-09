---
schema_version: '2.1'
id: PMC-10794145
kind: solved_problem
title: Mathematical discoveries from program search with large language models
year: 2023
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6db7cf7bb0db9ea31da11a8855aa5d5d8914121d3930f2444bde1524b71fb9f9
one_sentence_insight: FunSearch evolves short programs that generate solutions rather
  than searching for solutions directly, pairing a frozen LLM with a systematic evaluator
  to filter confabulations.
the_trick: Instead of asking an LLM to output a solution, FunSearch evolves a compact
  priority function inside a fixed greedy skeleton using an island-based evolutionary
  loop with best-shot prompting. The evaluator scores every candidate program deterministically,
  so the LLM only needs to supply diverse syntactically valid code variants while
  the evaluator guarantees correctness.
counterfactual: Without program-space search, an LLM alone tends to reproduce known
  results or confabulate incorrect solutions, falling short of genuinely novel verifiable
  discoveries. Without the systematic evaluator, there is no reliable filter to discard
  confabulated or incorrect programs.
enabling_conditions:
- An efficient evaluate function exists that can score candidate solutions without
  solving the problem itself
- The problem admits a greedy skeleton where only a priority function needs evolution
- The LLM is frozen (pretrained) and used purely as a diverse program generator, not
  as a reasoning engine
- Island-based evolutionary model maintains population diversity and prevents premature
  convergence
- Distributed architecture with parallel samplers and evaluators enables scaling to
  millions of LLM samples
problem_structure:
  objects: Discrete combinatorial structures (e.g., sets of vectors in Z_3^n, item-to-bin
    assignments) and short programs (priority functions) that generate them greedily.
  unknown: The optimal or improved constructive solution—e.g., the largest cap set
    for a given n, the cap set capacity lower bound, or a superior bin-packing heuristic.
  constraints: Hard structural constraints such as no-three-collinear condition (no
    three distinct vectors summing to zero mod 3) for cap sets, or fixed bin capacity
    for packing. Programs must produce correct output within time and memory limits.
  objective: Maximize the size or quality of the constructed solution as scored by
    the evaluator function (cap set size, fraction of excess bins).
  regime: Combinatorial explosion regime where brute-force search is infeasible (e.g.,
    3^1600 candidates for n=8), far beyond exhaustive enumeration.
  invariants: The evaluator function is deterministic and fixed; the skeleton boilerplate
    (greedy selection logic) is fixed; only the priority function body evolves. Correctness
    of output is invariant—any program producing invalid output is discarded.
failed_attempts:
- approach: Direct LLM solution generation (asking the LLM to output a solution directly)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: LLMs suffer from confabulations—plausible but incorrect statements—and
    when asked to directly solve open problems they reproduce known results from training
    data or generate incorrect solutions, falling short of going beyond existing results.
  span: s:004
- approach: Brute-force combinatorial search over solution space
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Brute-force search is infeasible at scale because the number of candidates
    grows exponentially (e.g., around 3^1600 for n=8 in the cap set problem), making
    exhaustive enumeration impossible.
  span: s:022
- approach: Prior methods imposing restrictions on the search space
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous methods imposed potentially suboptimal restrictions on the
    search space, limiting the quality of discoverable solutions and preventing improvement
    beyond known bounds.
  span: s:022
- approach: Standard bin-packing heuristics (first fit, best fit)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Well-studied heuristics with strong worst-case performance guarantees
    often show poor practical performance, and designing better heuristics is difficult
    in practice due to the complexity of the heuristic design space.
  span: s:033
operator_interface:
  requires:
  - A deterministic evaluator function that can score any candidate solution without
    domain-specific human judgment
  - A program skeleton that isolates the critical decision logic as a replaceable
    function while keeping boilerplate fixed
  - A sufficiently large but structured search space where candidate programs can
    be executed and scored in bounded time
  - A frozen pretrained generative model capable of producing syntactically valid
    program variants from scored exemplars
  produces:
  - A population of evolved programs whose outputs are guaranteed correct by the evaluator,
    with progressively higher scores over iterations
  - A compact, human-inspectable program encoding a constructive strategy that generalizes
    beyond brute-force enumeration
  conflicts_with:
  - Problems where no efficient or reliable evaluator function exists
  - Problems whose solution requires algorithmic structures fundamentally outside
    the chosen skeleton's expressiveness
  - Domains where the evaluator itself is noisy, approximate, or gameable by the search
    process
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'Evolve a population of short programs in a structured search space
    using a frozen generative model for mutation and a deterministic evaluator for
    selection, maintaining diversity via island-based subpopulations with periodic
    migration, to discover constructive strategies that outperform direct solution
    search.

    '
  before_state: 'A search space of candidate solutions too large for exhaustive enumeration,
    with no reliable generative mechanism to propose correct novel solutions directly;
    a generative model that can produce plausible but unverified outputs.

    '
  obstacle: 'Direct search for solutions operates in an unstructured, combinatorially
    explosive space, while ungrounded generative proposals cannot be trusted to be
    correct—there is no mechanism to simultaneously ensure validity and drive improvement
    toward optimality.

    '
  transformation: 'Reframe the search from solution-space to program-space: represent
    each candidate solution implicitly as a short program (a priority or scoring function
    within a fixed skeleton), then run an island-based evolutionary loop where a frozen
    generative model proposes program variants via best-shot prompting from a scored
    database, a deterministic evaluator scores each variant, and periodic island migration
    enables cross-population information flow.

    '
  invariant_exploited: 'The asymmetry between evaluation and generation: verifying
    whether a candidate solution is valid and scoring its quality is computationally
    cheap and deterministic, while finding the optimal solution is intractable—this
    gap allows the evaluator to act as a hard filter that converts unreliable generative
    proposals into a reliable selection signal.

    '
  cost_paid: 'Millions of generative model samples and parallel evaluator executions;
    the skeleton constrains the space of discoverable solutions to those expressible
    within the chosen program structure; human interpretation is required to extract
    generalizable insights from discovered programs.

    '
  preconditions:
  - A deterministic, efficiently computable evaluator function exists that scores
    candidate solutions on a well-defined objective
  - The solution can be implicitly represented as the output of a short program within
    a fixed algorithmic skeleton
  - A generative model is available that can produce syntactically valid program variants
    conditioned on scored exemplar programs
  - Sufficient compute budget exists to run millions of generate-evaluate cycles in
    a distributed fashion
  failure_modes:
  - No efficient evaluator exists, making the selection signal unavailable or unreliable
  - The chosen skeleton cannot express the algorithmic structure needed for the optimal
    solution, capping discoverable performance
  - The evaluator is gameable or noisy, causing the evolutionary loop to converge
    on degenerate or incorrect solutions
  - The generative model lacks sufficient diversity in its program proposals, causing
    premature convergence within islands
sources:
- id: PMC-10794145
  title: Mathematical discoveries from program search with large language models
  url: https://doi.org/10.1038/s41586-023-06924-6
solves:
- P-mathematical-discoveries-from-program-search-with-large-
uses:
- evolutionary-program-population-search
- systematic-evaluator-filtering
- island-model-diversity-maintenance
- best-shot-prompting-from-scored-database
breaks_obstacle:
- llm-confabulation-in-open-problem-solving
- infeasible-brute-force-search-space
- direct-solution-generation-unreliability
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 62.38
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** FunSearch makes discoveries in established open problems by searching for *programs* that describe how to solve a problem, rather than searching for the solution itself, pairing a frozen LLM with a systematic evaluator to guard against confabulations. [s:002] [s:001]
- **The Trick:** Instead of asking an LLM to directly output a solution (e.g., a list of vectors forming a cap set), FunSearch evolves a short program—typically a priority function—that *generates* the solution, using an island-based evolutionary loop with best-shot prompting to iteratively improve it. [s:007] [s:005]
- **Counterfactual:** Without the program-space search, an LLM alone tends to confabulate or fall short of going beyond existing results, because it cannot reliably produce verifiably correct novel ideas for open problems. [s:004] [s:001]

## 1. What Was the Problem?
Many problems in mathematical sciences are "easy to evaluate" but "hard to solve"—you can quickly check whether a candidate solution is good, but finding the best solution is extremely difficult. [s:003] The cap set problem, described by Terence Tao as "perhaps my favourite open question," asks for the largest set of vectors in $\mathbb{Z}_3^n$ such that no three vectors sum to zero (no three points are collinear). [s:019] The exact size of the largest cap set is known only for $n \leq 6$, and brute force becomes impractical quickly—around $3^{1600}$ candidates for $n = 8$. [s:022] Beyond cap sets, a fundamental question is determining the cap set capacity $C = \sup_n c_n^{1/n}$, where breakthrough upper bounds established $C \leq 2.756$ but lower bounds lagged far behind. [s:025] Separately, online bin packing—packing items into fixed-sized bins as they arrive—requires designing heuristics that are hard to optimize, with standard approaches like first fit and best fit showing poor practical performance. [s:031] [s:032] [s:033]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
LLMs suffer from confabulations—plausible but incorrect statements—which hinders their use in scientific discovery. [s:001] When asked to directly solve open problems, LLMs tend to reproduce known results from training data or generate incorrect solutions, falling short of going beyond existing results. [s:004] For the cap set problem specifically, brute-force search is infeasible at scale, and previous methods imposed potentially suboptimal restrictions on the search space. [s:022] For online bin packing, well-studied heuristics with strong worst-case performance often show poor practical performance, and designing better heuristics is difficult in practice. [s:033] The core bottleneck is that direct search for solutions (e.g., a list of vectors) operates in an enormous, unstructured space, while LLMs lack the reliability to propose genuinely novel, verifiable constructions without a systematic evaluator to filter out confabulations. [s:001] [s:004] [s:042]

## 3. What Solution Worked
FunSearch combines a pretrained (frozen) LLM with a systematic evaluator in an evolutionary loop. [s:005] The input is an "evaluate" function that scores candidate solutions, plus an initial "solve" program written as a skeleton containing boilerplate code and known problem structure, where only the critical logic (e.g., a priority function) is evolved. [s:008] [s:010] The LLM generates new program variants via best-shot prompting: $k$ programs are sampled from a database (favouring high-scoring, shorter ones), sorted by score, and combined into a prompt for the LLM to improve upon. [s:015] An island-based evolutionary model maintains diversity by evolving multiple subpopulations independently, periodically discarding the worst islands and replacing them with clones of the best. [s:014] Programs that fail (incorrect output, timeout, memory limit) are discarded; correct ones are scored and stored. [s:013] The system runs as a distributed architecture with parallel samplers and evaluators, enabling scaling to millions of LLM samples. [s:016] [s:012]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Define the evaluate function and skeleton.** The user specifies an "evaluate" function that scores candidate solutions and writes a "solve" skeleton where only the critical logic (e.g., a priority function) is left for evolution. [s:010] [s:011]
2. **Initialize the program database.** A population of correct programs is created, with diversity encouraged via an island model—multiple subpopulations evolved independently. [s:014]
3. **Sample and prompt.** Programs are sampled from a single island, favouring higher-scoring and shorter ones, sorted by score, and combined into a prompt with versioned function names (e.g., `priority_v0`, `priority_v1`). [s:015]
4. **LLM generates new programs.** The frozen pretrained LLM (Codey, built on PaLM2) produces new program variants in response to the prompt, acting as a source of diverse, syntactically correct programs with occasionally interesting ideas. [s:012] [s:042]
5. **Evaluate and filter.** New programs are executed and scored; incorrect ones are discarded, correct ones enter the database. [s:013]
6. **Island migration.** Periodically, the worst half of islands are discarded and replaced by cloning the best individual from surviving islands, enabling information flow. [s:014]
7. **Iterate at scale.** The loop runs with millions of LLM samples across distributed samplers and evaluators, progressively evolving low-scoring programs into high-scoring ones. [s:012] [s:016]
8. **Human interpretation.** Discovered programs are inspected by researchers who extract mathematical insights (e.g., a new symmetry in the cap set construction), which are used to refine the search space for further discoveries. [s:030] [s:023]

## 5. Concrete Walkthrough / Core Equation
Let's build a tiny cap set in $\mathbb{Z}_3^2$ and verify the no-three-collinear condition. [d:toy_check] In $\mathbb{Z}_3^2$, three points $a, b, c$ are collinear if and only if $a + b + c \equiv \mathbf{0} \pmod{3}$ (with $a, b, c$ distinct). The cap set condition requires that no three distinct vectors in the set sum to zero mod 3. [s:019] [s:020] We construct a cap set of size 4 in $\mathbb{Z}_3^2$ (the maximum known for $n=2$) and verify the property programmatically. [d:toy_check]

```python
# [d:toy_check]
import numpy as np
from itertools import combinations

# A valid cap set of size 4 in Z_3^2 (no three distinct points sum to zero mod 3)
cap_set = [
    np.array([0, 0]),
    np.array([0, 1]),
    np.array([1, 0]),
    np.array([2, 1]),
]

# Verify: no three distinct points sum to zero mod 3
for a, b, c in combinations(cap_set, 3):
    s = (a + b + c) % 3
    assert not np.all(s == 0), f"Collinear triple found: {a}, {b}, {c}"

# Verify cap set size is 4
assert len(cap_set) == 4, "Expected cap set of size 4"

# Verify all points are valid and distinct
for p in cap_set:
    assert all(0 <= x < 3 for x in p), f"Invalid point: {p}"
assert len(set(tuple(p) for p in cap_set)) == 4, "Duplicate points found"

print("All checks passed: valid cap set of size 4 in Z_3^2.")
```

[d:toy_check] This toy example mirrors the structure FunSearch evolves: a priority function assigns real-valued scores to each vector in $\mathbb{Z}_3^n$, and a greedy algorithm selects vectors in priority order, adding each only if it doesn't create a collinear triple. [s:022] The discovered priority function for $n=8$ produces a cap set of size 512, improving on the previous best. [s:023] [s:024]

## 6. Verification & Where It Breaks
FunSearch's discoveries are verified by the evaluator function: cap sets are checked to confirm no three vectors sum to zero, and bin packing heuristics are scored by the fraction of excess bins over the $L2$ lower bound. [s:013] [s:035] For the cap set problem, FunSearch found a cap set of size 512 in $n=8$, improving on the previous best-known construction. [s:023] For the cap set capacity lower bound, FunSearch discovered a full-size $\mathcal{I}(15,10)$ admissible set implying $C \geq 2.219486$ and a partial admissible set in $\mathcal{A}(24,17)$ of size 237,984, implying $C \geq 2.2202$—the largest improvement in 20 years. [s:029] [s:006] For bin packing, FunSearch outperformed both first fit and best fit across all datasets, achieving only 0.03% excess bins on Weibull 100k instances. [s:036] [s:037] The approach breaks down when no efficient evaluate function exists, since the entire loop depends on scoring candidate programs. [s:003] The LLM's contribution is limited to providing diverse syntactically correct program suggestions; it does not contribute deep domain knowledge about the problem itself. [s:042] The skeleton constrains the space of discoverable programs, so problems requiring fundamentally different algorithmic structures (not expressible as a priority function within a greedy skeleton) would need different skeletons. [s:010]
