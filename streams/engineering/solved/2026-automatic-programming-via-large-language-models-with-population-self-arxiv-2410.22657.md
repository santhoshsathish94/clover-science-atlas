---
schema_version: '2.1'
id: ARXIV-2410.22657
kind: solved_problem
title: Automatic Programming via Large Language Models With Population Self-Evolution for Dynamic Fuzzy
  Job Shop Scheduling Problem
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: b47466ac70fca2a913d1eb57c913580633a33983a1e12504f54b7c6ea615844a
raw_observation:
  what_was_getting_in_the_way: The scheduler only knows planned processing times while actual times are
    fuzzy and uncertain, creating a critical information gap that blocks proactive robust scheduling [s:007].
    Prior automated methods (GP, GEP) relied on stochastic search operators with high randomness, and
    their generated heuristics often failed to generalize to unseen instances [s:013].
  what_changed: The authors introduced a teacher-student learning mechanism where the environment acts
    as a "teacher" with knowledge of actual processing times, while the LLM "student" only sees planned
    times plus an exponential moving average (EMA) feature that tracks the relative deviation between
    planned and actual times [s:022]. This EMA feature is injected into the LLM's prompt, enabling the
    generated heuristic to implicitly account for future time fluctuations [s:023].
  what_moved: The SeEvo framework demonstrated superior generalization across unseen and dynamic DFJSSP
    instances compared to GP, GEP, DRL, and ten common HDRs, producing high-quality solutions within 40
    seconds for a 100-job, 20-machine problem [s:010][s:024].
one_sentence_insight: Teaching an LLM to infer fuzzy uncertainty from planned-vs-actual deviation statistics
  — rather than reacting to disruptions after they occur — transforms heuristic dispatching rule design
  from blind stochastic search into guided semantic reasoning.
the_trick: A population self-evolution strategy with three reflection operators (co-evolution, self-evolution,
  and collective) replaces traditional random mutation/crossover with knowledge-driven LLM-guided evolution,
  while the EMA feature bridges the information gap between planned and actual processing times [s:025][s:023].
  The EMA tracks relative deviation between planned and actual times using a smoothing coefficient κ=0.2,
  giving the LLM a statistical signal to anticipate future fluctuations rather than merely reacting to
  past disruptions.
counterfactual: Without the EMA deviation-tracking feature, the LLM student would have no signal to anticipate
  fuzzy processing time variations, reducing the framework to reactive scheduling that merely responds
  to disruptions rather than proactively designing robust schedules [s:007][s:022].
enabling_conditions:
- EMA feature with κ=0.2 provides a smoothed relative-deviation signal bridging planned and actual processing
  times [s:023]
- Flexible encoding allows LLM-generated code fragments without fixed-length representations or predefined
  function sets [s:029]
- Three reflection operators (co-evolution, self-evolution, collective) replace stochastic mutation/crossover
  with knowledge-driven guidance [s:025][s:030][s:031][s:032]
- Teacher-student separation ensures the LLM operates only on observable planned-time features while the
  environment retains actual-time knowledge [s:022]
- Taguchi L9 orthogonal array efficiently tunes population size, iteration count, mutation rate, and LLM
  temperature [s:041]
problem_structure:
  objects: Jobs with operations requiring sequential assignment to machines, each operation having a planned
    processing time and a fuzzy actual processing time; dispatching rules (HDRs) represented as executable
    code fragments mapping job-state features to priority scores.
  unknown: A dispatching heuristic (code fragment) that maps observable job-state features to machine-assignment
    decisions, minimizing makespan and tardiness under fuzzy processing times, dynamic order arrivals,
    and random machine breakdowns.
  constraints: NP-hard combinatorial optimization; actual processing times deviate from planned estimates
    via gamma-distributed noise (shape=1.0, scale=0.10); orders arrive dynamically at unpredictable times;
    machines can break down randomly; the LLM student never observes actual processing times directly,
    only planned times plus EMA-smoothed deviation features [s:004][s:007][s:038].
  objective: Minimize makespan and tardiness across both static and dynamic DFJSSP instances while maintaining
    generalization to unseen problem sizes and conditions [s:036].
  regime: Large-scale dynamic fuzzy job shop instances ranging from 15×15 to 100×20 (Taillard) and 20×15
    to 50×20 (Demirkol), with fuzzy noise applied via gamma distribution; solutions must be produced within
    40 seconds for the largest instances [s:042][s:024].
  invariants: Each job's operations must be processed in fixed technological order; each machine processes
    at most one operation at a time; no preemption; the EMA smoothing factor κ=0.2 remains constant across
    all operations; the feature set (processing time, remaining work, EMA, due date, tardiness) is fixed
    and observable [s:021][s:023].
failed_attempts:
- approach: Genetic Programming (GP) and Gene Expression Programming (GEP) for automated HDR design
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: GP and GEP relied primarily on stochastic search operators — random mutation and crossover
    — leading to high randomness, and the large feature space of DFJSSP exponentially increased the search
    space, hindering exploration efficiency while generated heuristics often failed to generalize to unseen
    instances [s:005][s:013].
  span: s:005
- approach: Deep Reinforcement Learning (DRL) for scheduling policy learning
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: DRL methods addressed fuzzy processing times by treating deviations as reactive events
    triggering adjustments rather than proactively anticipating uncertainty, leaving the fundamental information
    gap between planned and actual times unbridged [s:005][s:007].
  span: s:007
- approach: ReEvo framework combining LLMs with evolutionary algorithms for combinatorial problems
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ReEvo was primarily designed for static problems, did not distinguish between training
    and test sets, and had not fully explored population self-evolution, making it unsuitable for dynamic
    fuzzy scheduling where conditions change in real time [s:018].
  span: s:018
- approach: LLM-based hyper-heuristic approaches with lengthy iterative evolution
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: These approaches relied on lengthy iterative evolution processes requiring tens of minutes
    to generate high-performance rules, making them impractical for dynamic environments where workshop
    conditions can change within minutes [s:019].
  span: s:019
operator_interface:
  requires:
  - A stochastic optimization problem where planned parameters are known but actual parameters are fuzzy
    or uncertain
  - A population of candidate solution programs (code fragments) that can be evaluated against a noisy
    environment
  - An observable deviation signal (actual vs planned) that can be summarized into a smoothed feature
  - A semantic reasoning agent (LLM) capable of comparative reflection on solution programs
  produces:
  - A population of evolved heuristic programs that implicitly account for parameter uncertainty via injected
    deviation features
  - Accumulated evolutionary knowledge (collective reflection memory) guiding subsequent search generations
  - Generalizable dispatching or scheduling heuristics transferable to unseen problem instances
  conflicts_with:
  - Problems where actual parameters are fully known and deterministic (EMA feature degenerates to zero,
    adding noise)
  - Problems where the deviation distribution is non-stationary with regime shifts faster than the EMA
    smoothing timescale (κ too small to track, too large to filter)
  - Settings where LLM API latency dominates the real-time constraint budget, making the self-evolution
    training phase infeasible
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'Replace stochastic mutation/crossover in program search with LLM-driven semantic reflection
    operators (co-evolution, self-evolution, collective), while injecting an exponential-moving-average
    deviation feature into the search environment to bridge the information gap between planned and actual
    parameters.

    '
  before_state: 'A population of candidate heuristic programs is evolved via random mutation and crossover
    operators in a stochastic environment where the evaluator has access to true (fuzzy) parameters but
    the program inputs only expose planned (nominal) parameters, creating an information asymmetry.

    '
  obstacle: 'Two coupled obstructions: (1) stochastic search operators (random mutation/crossover) explore
    a large feature space inefficiently and produce heuristics that fail to generalize to unseen instances;
    (2) the search environment''s actual parameters are fuzzy and uncertain, but the program inputs lack
    any signal to anticipate this uncertainty, reducing the search to reactive rather than proactive optimization.

    '
  transformation: 'Three reflection operators replace stochastic genetic operators: (a) co-evolution reflection
    compares two randomly selected programs and generates a comparative semantic analysis; (b) self-evolution
    reflection compares each offspring with its parent, producing failure analysis or strategy reinforcement;
    (c) collective evolution reflection synthesizes all local insights into accumulated evolutionary knowledge.
    Simultaneously, an EMA feature φ ← κ·δ + (1−κ)·φ_old, where δ = actual/planned − 1, is injected into
    program inputs, giving the search a smoothed deviation signal to exploit.

    '
  invariant_exploited: 'The exponential moving average provides a low-variance, recursively updated estimate
    of the relative deviation between planned and actual parameters, exploiting the temporal correlation
    structure of fuzzy uncertainties to create a stationary summary statistic from a non-stationary signal.

    '
  cost_paid: 'LLM API calls for reflection and crossover/mutation at each generation (population size
    × iterations × LLM latency); the EMA smoothing factor κ introduces a bias-variance tradeoff (small
    κ filters noise but lags regime shifts); the self-evolution training phase requires substantial computation
    before deployment.

    '
  preconditions:
  - Actual parameters must be observable (even if only post-hoc) to compute the deviation signal δ
  - Deviations must exhibit temporal correlation so that EMA smoothing is informative (not i.i.d. white
    noise)
  - A semantic reasoning agent must be available to perform comparative reflection on program fragments
  - The problem must admit flexible-length program encoding (no fixed-length genotype constraint)
  failure_modes:
  - If the EMA smoothing factor κ is poorly calibrated relative to the deviation autocorrelation timescale,
    the injected feature becomes either too noisy or too lagged to be useful
  - If the LLM's reflection quality degrades (e.g., due to context length limits or poor program representations),
    the knowledge-driven operators collapse toward random search
  - If the gamma-distribution noise model used during training does not match real-world uncertainty patterns,
    the evolved heuristics may overfit to the specific deviation distribution
  - The self-evolution training phase may be computationally infeasible under strict real-time constraints
    where LLM API latency dominates
sources:
- id: ARXIV-2410.22657
  title: Automatic Programming via Large Language Models With Population Self-Evolution for Dynamic Fuzzy
    Job Shop Scheduling Problem
  url: https://doi.org/10.1109/tfuzz.2025.3650586
solves:
- P-automatic-programming-via-large-language-models-with-pop
uses:
- exponential-moving-average-deviation-tracking
- population-self-evolution-reflection
breaks_obstacle:
- stochastic-search-generalization-gap
- reactive-disruption-only-scheduling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c23059944d7c
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 63.48
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-06
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** In dynamic fuzzy job shop scheduling, the scheduler only knows planned processing times while actual times are fuzzy and uncertain, creating a critical information gap that blocks proactive robust scheduling [s:007]. Prior automated methods (GP, GEP) relied on stochastic search operators with high randomness, and their generated heuristics often failed to generalize to unseen instances [s:013].
- **What Changed:** The authors introduced a teacher-student learning mechanism where the environment acts as a "teacher" with knowledge of actual processing times, while the LLM "student" only sees planned times plus an exponential moving average (EMA) feature that tracks the relative deviation between planned and actual times [s:022]. This EMA feature is injected into the LLM's prompt, enabling the generated heuristic to implicitly account for future time fluctuations [s:023].
- **What Moved:** The SeEvo framework demonstrated superior generalization across unseen and dynamic DFJSSP instances compared to GP, GEP, DRL, and ten common HDRs, producing high-quality solutions within 40 seconds for a 100-job, 20-machine problem [s:010][s:024].
- **One-Sentence Insight:** Teaching an LLM to infer fuzzy uncertainty from planned-vs-actual deviation statistics — rather than reacting to disruptions after they occur — transforms heuristic dispatching rule design from blind stochastic search into guided semantic reasoning [s:007][s:009].
- **The Trick:** A population self-evolution strategy with three reflection operators (co-evolution, self-evolution, and collective) replaces traditional random mutation/crossover with knowledge-driven LLM-guided evolution, while the EMA feature bridges the information gap between planned and actual processing times [s:025][s:023].
- **Counterfactual:** Without the EMA deviation-tracking feature, the LLM student would have no signal to anticipate fuzzy processing time variations, reducing the framework to reactive scheduling that merely responds to disruptions rather than proactively designing robust schedules [s:007][s:022].

## 1. What Was the Problem?

The dynamic fuzzy job shop scheduling problem (DFJSSP) involves allocating limited manufacturing resources to complete tasks under three simultaneous uncertainties: fuzzy processing times where actual durations deviate from planned estimates, dynamic order arrivals at unpredictable times, and random machine breakdowns [s:004]. This is an NP-hard optimization problem where exact methods like dynamic programming and branch-and-bound become computationally infeasible for large-scale instances [s:003]. In real-world manufacturing, heuristic dispatching rules (HDRs) are preferred for their low computational complexity and rapid responsiveness, but designing effective HDRs traditionally relied on expert knowledge and extensive trial-and-error [s:004]. The core difficulty is that actual processing times are often fuzzy, creating significant information gaps for decision-makers — the scheduler only knows planned times while actual times remain uncertain [s:007]. Many existing dynamic scheduling methods addressed this uncertainty by treating deviations as dynamic events triggering reactive adjustments, rather than proactively designing schedules robust to such variations [s:007]. The problem requires both static optimization (minimizing makespan and tardiness) and dynamic adaptability to handle randomly arriving orders, machine breakdowns, and fuzzy processing times simultaneously [s:036].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Genetic programming (GP) and gene expression programming (GEP) automated HDR design but relied primarily on stochastic search operators — random mutation and crossover — for exploration, leading to high randomness in the search process [s:005]. A major challenge was the large feature space of DFJSSP, which exponentially increased the search space and hindered exploration efficiency, while generated heuristics often failed to generalize well to unseen instances [s:013]. Deep reinforcement learning (DRL) methods learned scheduling policies through environment interaction and excelled in fast-paced environments with inference times under one second, but they addressed fuzzy processing times by treating deviations as reactive events rather than proactively anticipating uncertainty [s:005][s:007]. When LLMs were first combined with evolutionary algorithms for problems like the traveling salesman problem (TSP) and online bin packing, the ReEvo framework demonstrated success through short-term and long-term reflection, but it was primarily designed for static problems, did not distinguish between training and test sets, and had not fully explored population self-evolution [s:018]. Furthermore, recent LLM-based hyper-heuristic approaches relied on lengthy iterative evolution processes requiring tens of minutes to generate high-performance rules, making them impractical for dynamic environments where workshop conditions can change within minutes [s:019].

## 3. What Solution Worked

The authors proposed a population self-evolutionary (SeEvo) framework where LLMs act as hyper-heuristic generators employing self-evolution within the population to automatically design and optimize HDRs [s:008]. The framework has two stages: a self-evolution (training) stage where numerous cases are processed to accumulate experience and refine HDRs, and an online application stage using the best HDRs generated during training [s:024]. The core innovation is a teacher-student learning mechanism: the environment acts as the "teacher" with knowledge of actual processing times, while the LLM "student" only knows planned processing times and observable states, with an exponential moving average (EMA) feature tracking relative deviations to bridge the information gap [s:022]. The SeEvo method replaces traditional genetic operators with three reflection mechanisms — individual co-evolution reflection comparing two randomly selected HDRs, individual self-evolution reflection comparing each offspring with its parent, and collective evolution reflection synthesizing all local insights into accumulated evolutionary knowledge [s:025][s:030][s:031][s:032]. The crossover operator performs intelligent semantic fusion through two processes: co-evolution crossover guided by local and global reflections, and self-evolution refinement of each offspring [s:033]. The mutation operator transforms random perturbation into knowledge-driven exploration using collective memory to guide strategic modifications of elite individuals [s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Feature engineering for fuzzy awareness:** The LLM receives statistical features including processing time, remaining work time, remaining processing time excluding current operation, subsequent operations' processing time, total processing time, exponential moving average (EMA), due date, and estimated tardiness [s:021]. The EMA feature tracks the relative deviation between planned and actual processing times using a fuzzy adaptive adjustment coefficient κ set to 0.2, mapping the smoothing factor back to time-related metrics [s:023].

2. **LLM-based HDR generation without fixed encoding:** Unlike traditional evolutionary algorithms with fixed-length representations, SeEvo employs flexible encoding where individuals are code fragments generated by the LLM without constraints on encoding length or predefined function sets — only requiring adherence to specific function names, input parameters, and output parameters [s:029].

3. **Co-evolution reflection:** Two randomly selected parent HDRs are compared by a reflector LLM, which generates a comparative reflection capturing the underlying reasons for their performance difference, serving as guidance for the crossover operator [s:030].

4. **Self-evolution reflection (core contribution):** After crossover generates offspring, each offspring is compared with its parent, and the performance differential generates a self-reflection that functions as failure analysis when performance decreases or reinforcement of successful strategies when it improves [s:031].

5. **Collective evolution reflection:** At the conclusion of each generation, all local insights are synthesized with memory from the previous generation, creating accumulated evolutionary knowledge that guides all evolution operators in the subsequent generation [s:032].

6. **Knowledge-driven crossover and mutation:** The crossover operator receives parent HDRs, co-evolution reflections, and collective wisdom for strategy-level reasoning, then refines offspring using self-evolution reflections [s:033]. The mutation operator leverages collective memory for intelligent modifications grounded in accumulated evolutionary knowledge rather than random perturbation [s:034].

7. **Efficient deployment:** After a single iteration of the self-evolution framework trained on 20 selected cases, high-quality HDRs are produced for practical use, providing solutions within 40 seconds for a 100-job, 20-machine problem [s:024].

## 5. Concrete Walkthrough / Core Equation

The core equation is the exponential fuzzy time smoothing formula that tracks the relative deviation between planned and actual processing times [s:022][s:023]. The EMA feature φ_{ij} is updated using: φ_{ij} ← κ · δ_{ij} + (1 − κ) · φ_{ij}^{old}, where κ = 0.2 is the fuzzy adaptive adjustment coefficient and δ_{ij} = p'_{ij}/p_{ij} − 1 is the latest relative deviation between actual time p'_{ij} and planned time p_{ij} [s:023]. This smoothing factor is then mapped back to time-related metrics like pt and wkr, creating the ema feature injected into the LLM's prompt [s:023]. Below is a deterministic verification of this formula with fixed values [d:toy_check]:

```python
# [d:toy_check]
import numpy as np

# Fixed planned and actual processing times
p_ij = 100.0       # planned processing time
p_prime_ij = 120.0  # actual processing time (20% over)

# Step 1: Compute relative deviation delta
delta_ij = p_prime_ij / p_ij - 1.0  # = 0.2

# Step 2: EMA update with kappa = 0.2
kappa = 0.2
phi_old = 0.0  # initial smoothing factor
phi_new = kappa * delta_ij + (1 - kappa) * phi_old  # = 0.2 * 0.2 + 0.8 * 0.0 = 0.04

# Step 3: Second observation with different deviation
p_prime_ij_2 = 90.0  # actual is 10% under
delta_ij_2 = p_prime_ij_2 / p_ij - 1.0  # = -0.1
phi_new_2 = kappa * delta_ij_2 + (1 - kappa) * phi_new  # = 0.2*(-0.1) + 0.8*0.04 = 0.012

# Verify exact algebraic identity
assert np.isclose(delta_ij, 0.2), "Relative deviation should be 0.2"
assert np.isclose(phi_new, 0.04), "First EMA update should yield 0.04"
assert np.isclose(delta_ij_2, -0.1), "Second deviation should be -0.1"
assert np.isclose(phi_new_2, 0.012), "Second EMA update should yield 0.012"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The SeEvo method was validated on both static and dynamic conditions using publicly available benchmark datasets from Taillard (TA) and Demirkol (DMU), covering 160 benchmark cases across 8 distinct problem sizes ranging from 15×15 to 100×20 for TA and 20×15 to 50×20 for DMU [s:042]. For dynamic experiments, a DFJSSP environment with randomly generated order variations, machine breakdowns, and fuzzy processing times was simulated, with gamma-distributed noise perturbation applied to job processing times using a shape parameter of 1.0 and scale parameter of 0.10 [s:038]. Parameter selection used Taguchi orthogonal experimental design with an L9 orthogonal array, identifying optimal settings of population size = 20, maximum iterations = 20, mutation rate = 0.9, and LLM temperature = 1.0 [s:041]. The authors noted that population size and maximum iterations were intentionally constrained to balance performance improvements with computational costs of LLM API calls [s:041]. Three LLM APIs were employed: gpt-4.1-mini, Qwen-Turbo, and DeepSeek-V3, with DeepSeek-R1 excluded due to slow response time [s:036]. The framework's practical deployment is bounded by the timeliness of LLM API calls — while a single iteration produces high-quality HDRs within 40 seconds for large instances, the self-evolution training phase still requires substantial computation, and achieving high-quality dynamic scheduling results with low computational costs remains a direction for future research [s:024][s:041]. The method's generalization depends on the quality of the EMA feature in capturing true deviation patterns, and the gamma-distribution noise model used in testing may not capture all real-world uncertainty patterns [s:038].
