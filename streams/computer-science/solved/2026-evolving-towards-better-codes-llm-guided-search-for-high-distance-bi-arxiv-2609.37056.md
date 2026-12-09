---
schema_version: '2.1'
id: ARXIV-2609.37056
kind: solved_problem
title: 'Evolving Towards Better Codes: LLM-Guided Search for High-Distance Binary Linear Codes'
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: b153f8de17ee9db8a346ccbf95637222aca128b08ce2ce38653161dc7ff58ce6
raw_observation:
  what_was_getting_in_the_way: Computing the exact minimum distance of a binary linear code is NP-hard,
    so verifying whether a candidate code actually beats the best-known bound is computationally expensive,
    and improvements to the lower bound occur only in discrete integer steps, giving very coarse feedback
    to any search procedure [s:012][s:019].
  what_changed: The authors built LinCodeEvolve, which uses an LLM to propose and iterate on construction
    programs (not raw code matrices), evaluates each candidate exactly, and feeds verified results back
    through a multi-agent loop with specialist islands, a hand-written strategy Toolkit of 87 functions,
    and a lexicographic fitness on (d, −A_d) [s:006][s:019][s:021].
  what_moved: Seven record-breaking codes were discovered — [172,21,66], [173,20,68], [176,21,68], [181,21,70],
    [184,21,72], [189,22,72], and [200,21,77] — improving 22 entries in CodeTables by one to three units
    of minimum distance [s:002][s:007].
one_sentence_insight: Evolving programs that construct codes rather than evolving codes directly lets
  an LLM exploit algebraic structure, combine known strategies, and navigate the discrete landscape of
  minimum-distance improvements.
the_trick: A three-role agent chain (oracle diagnoses the current code, strategist selects a construction
  approach and writes a plan, implementer translates the plan into a program calling a Toolkit of 87 coding-theory
  strategies) plus eight construction-family specialist islands and a lexicographic fitness (d, −A_d)
  that breaks ties by preferring fewer minimum-weight codewords. All proposals are gated by exact Brouwer-Zimmermann
  evaluation so no self-reported claim ever enters the archive [s:020][s:022][s:035].
counterfactual: Without exact verification gating the archive, the LLM could propose codes whose claimed
  distance is wrong, poisoning the search with false progress signals and wasting the expensive evaluation
  budget [s:015][s:022]. Without the lexicographic tie-breaking on −A_d, many candidates share the same
  integer distance and the search receives almost no gradient signal to distinguish promising directions
  from dead ends [s:019].
enabling_conditions:
- Exact minimum-distance evaluation via Brouwer-Zimmermann algorithm providing ground-truth fitness for
  every candidate
- A hand-written Toolkit of 87 coding-theory construction strategies (cyclic codes, BCH codes, quasi-cyclic
  lifts, Construction X, simulated annealing, etc.) giving the LLM a rich combinatorial vocabulary
- Island-based population diversity with eight specialist islands seeded by different construction families,
  plus migration every six generations to prevent premature convergence
- Lexicographic fitness (d, −A_d) providing finer-grained search signal than minimum distance alone
- Human-guided target selection from CodeTables gap analysis identifying parameter pairs where better
  codes likely exist
problem_structure:
  objects: Binary linear codes represented as k×n generator matrices over F₂, characterized by parameters
    [n, k, d] where n is length, k is dimension, and d is minimum distance. Construction programs (Python
    scripts) that output such matrices using algebraic strategies from a fixed Toolkit.
  unknown: The generator matrix G of a [n, k] binary linear code achieving the largest possible minimum
    distance d for given (n, k), and the weight distribution A_d at that distance.
  constraints: The code must be a valid k×n binary matrix of rank k. Minimum distance is integer-valued
    and NP-hard to compute exactly. Each construction must be expressible as a program calling Toolkit
    functions within a time limit. The search space spans construction families, parent codes, and modification
    strategies across parameter pairs.
  objective: Maximize minimum distance d lexicographically, then minimize the number of minimum-weight
    codewords A_d, for each target (n, k) pair.
  regime: Finite-length, moderate-dimension regime (n ≈ 170–200, k ≈ 20–22) where exhaustive search over
    all 2^k − 1 codewords is infeasible but Brouwer-Zimmermann evaluation completes in seconds, and where
    CodeTables shows gaps between known lower and upper bounds on d.
  invariants: The row space of the generator matrix determines the code's parameters; two matrices with
    the same row space are equivalent. The weight distribution is invariant under permutation and column
    operations. Only evaluator-computed (d, A_d) enters the archive, never a program's self-reported claims.
failed_attempts:
- approach: Exhaustive enumeration of all 2^k − 1 nonzero codewords
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The number of nonzero codewords grows as 2^k − 1, making exhaustive enumeration feasible
    only for small k; at the dimensions of interest (k ≈ 20–22) the search space is astronomically large
    [s:012].
  span: s:012
- approach: Randomized information-set decoding to find low-weight codewords
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Randomized searches like information-set decoding can find low-weight codewords but cannot
    certify their absence, so they cannot prove a lower bound on minimum distance [s:012].
  span: s:012
- approach: Naive search over code space using minimum distance as sole fitness signal
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: 'Minimum distance is integer-valued, giving coarse feedback: many candidates share the
    same distance, so a naive search gets almost no gradient signal to distinguish promising from unpromising
    directions [s:019].'
  span: s:019
- approach: Prior computational searches exploiting quasi-cyclic families, secondary constructions, or
    group-invariant searches
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Each prior search was limited to a single construction family or hand-designed procedure,
    and a construction that works at one (n,k) need not work at another, making the combinatorial search
    over construction families, parent codes, and modification strategies too large for any single fixed
    approach [s:013].
  span: s:013
operator_interface:
  requires:
  - A discrete combinatorial search space parameterized by a generative program (not a fixed-size vector)
  - An exact (non-heuristic) evaluator for the primary objective that can certify candidate quality without
    ambiguity
  - A secondary tie-breaking metric available at equal primary-objective value to provide finer-grained
    search signal
  - A finite library of composable primitive strategies (toolkit) that the generative program can invoke
  produces:
  - Verified candidate solutions with exact objective values, stored in a growing archive of proven-good
    programs
  - A population-diverse set of construction strategies maintained across isolated specialist subpopulations
    with periodic migration
  - A lexicographic fitness ranking that distinguishes candidates sharing the same primary objective value
  conflicts_with:
  - When no exact evaluator exists (only heuristic or approximate scoring), the archive is poisoned by
    false progress signals
  - When the search space is continuous rather than program-generated, the program-evolution mechanism
    degenerates to standard parameter search
  - When the secondary tie-breaking metric is unavailable or equally coarse, the search reverts to flat
    discrete feedback with no gradient signal
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'Evolve generative programs (not raw solutions) via a multi-role LLM agent chain inside
    a population-based search with specialist islands, exact verification gating, and lexicographic fitness
    on (primary, secondary) objective pairs.

    '
  before_state: 'A discrete combinatorial optimization landscape where the objective is integer-valued
    and coarse (many candidates share the same score), exact evaluation is computationally expensive,
    and the search space of possible constructions is too large for brute-force enumeration.

    '
  obstacle: 'The objective function is integer-valued and piecewise-constant over the search space, providing
    almost no gradient signal to distinguish promising from unpromising directions; additionally, exact
    evaluation is NP-hard, making each candidate assessment costly and limiting the number of candidates
    that can be certified.

    '
  transformation: '(1) Shift the search from raw solutions to programs that construct solutions, enabling
    compositional reuse of primitive strategies via a hand-written toolkit. (2) Decompose proposal into
    a three-role agent chain (diagnostic oracle → strategic planner → implementer) to separate diagnosis,
    planning, and execution. (3) Partition the population into specialist islands seeded with different
    construction-family prompts, with periodic migration to maintain diversity. (4) Apply lexicographic
    fitness (primary objective, then negative secondary objective) to break ties among candidates sharing
    the same primary score. (5) Gate the archive with exact evaluation so only verified results enter,
    never self-reported claims.

    '
  invariant_exploited: 'The algebraic closure of the primitive strategy toolkit: composing known construction
    primitives yields new valid solutions by construction, so every generated program is guaranteed to
    produce a valid candidate (modulo runtime errors), and the lexicographic secondary metric provides
    a consistent refinement ordering even when the primary metric is flat.

    '
  cost_paid: 'Each generation requires multiple LLM calls (three per Discover proposal) plus exact evaluation
    of each generated program (seconds to minutes per candidate depending on problem scale); the multi-island
    architecture multiplies the evaluation budget by the number of islands; the novelty judge adds an
    additional comparison cost per proposal to prevent archive collapse.

    '
  preconditions:
  - A finite, hand-curated library of primitive construction strategies (toolkit) that can be composed
    programmatically
  - An exact, deterministic evaluator for the primary objective that can certify candidate quality (not
    merely estimate it)
  - A secondary objective or tie-breaking metric that provides additional discrimination at equal primary-objective
    value
  - A mechanism to detect and reject proposals that are trivially identical to the parent (novelty gate)
  failure_modes:
  - When the LLM repeatedly returns the parent unchanged (collapse phenomenon), search pressure drops
    unless island diversity and novelty gating are strong enough to force exploration
  - When programs crash or time out, they are scored as if they returned the parent, which can slow convergence
    under tight proposal budgets
  - When the target parameters are chosen by human intuition rather than automated, the search cannot
    autonomously discover which problem instances are worth attacking
  - When exact evaluation is the bottleneck (slower than proposal generation), each program must search
    many candidates per execution to amortize the LLM cost, limiting the effective population size
sources:
- id: ARXIV-2609.37056
  title: 'Evolving Towards Better Codes: LLM-Guided Search for High-Distance Binary Linear Codes'
  url: https://arxiv.org/abs/2609.37056
solves:
- P-evolving-towards-better-codes-llm-guided-search-for-high
uses:
- probabilistic-concentration-over-random-linear-codes
breaks_obstacle:
- discrete-objective-coarse-feedback-in-combinatorial-search
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c79517b00818
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.42
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Computing the exact minimum distance of a binary linear code is NP-hard, so verifying whether a candidate code actually beats the best-known bound is computationally expensive, and improvements to the lower bound occur only in discrete integer steps, giving very coarse feedback to any search procedure [s:012][s:019].
- **What Changed:** The authors built LinCodeEvolve, which uses an LLM to propose and iterate on *construction programs* (not raw code matrices), evaluates each candidate exactly, and feeds verified results back through a multi-agent loop with specialist islands, a hand-written strategy Toolkit of 87 functions, and a lexicographic fitness on $(d, -A_d)$ [s:006][s:019][s:021].
- **What Moved:** Seven record-breaking codes were discovered — $[172,21,66]$, $[173,20,68]$, $[176,21,68]$, $[181,21,70]$, $[184,21,72]$, $[189,22,72]$, and $[200,21,77]$ — improving 22 entries in CodeTables by one to three units of minimum distance [s:002][s:007].
- **One-Sentence Insight:** Evolving *programs that construct codes* rather than evolving codes directly lets an LLM exploit algebraic structure, combine known strategies, and navigate the discrete landscape of minimum-distance improvements [s:006][s:019].
- **The Trick:** A three-role agent chain (oracle → strategist → implementer) plus eight construction-family islands and a 87-function Toolkit, all gated by exact Brouwer-Zimmermann evaluation so no self-reported claim ever enters the archive [s:020][s:022][s:035].
- **Counterfactual:** Without exact verification gating the archive, the LLM could propose codes whose claimed distance is wrong, poisoning the search with false progress signals and wasting the expensive evaluation budget [s:015][s:022].

## 1. What Was the Problem?

The central problem is constructing binary linear codes $[n,k]$ with the largest possible minimum distance $d$ for given length $n$ and dimension $k$. Minimum distance determines a code's worst-case error-correction capability — it guarantees correction of up to $\lfloor(d-1)/2\rfloor$ arbitrary errors — and enters standard upper bounds on block error probability under maximum-likelihood decoding on the binary symmetric channel [s:003][s:009]. The Gilbert-Varshamov bound proves that codes with favorable rate-distance tradeoffs exist, but explicit constructions that exceed this bound for particular $(n,k)$ pairs are rare and hard to find [s:003][s:010]. Grassl's CodeTables database records the best-known lower and upper bounds for each $(n,k)$, and many entries have a gap between them, meaning better codes likely exist but nobody has found them [s:011]. Finding such codes improves known lower bounds and can reveal shared algebraic structure [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three bottlenecks blocked progress. First, computing the exact minimum distance of a binary linear code is NP-hard, so certifying a candidate requires either exhaustive enumeration of all $2^k - 1$ nonzero messages (feasible only for small $k$) or the Brouwer-Zimmermann algorithm, both of which are expensive [s:012]. Randomized searches like information-set decoding can find low-weight codewords but cannot certify their absence, so they cannot prove a lower bound [s:012]. Second, minimum distance is integer-valued, giving coarse feedback: many candidates share the same distance, so a naive search gets almost no gradient signal to distinguish promising from unpromising directions [s:019]. Third, a construction that works at one $(n,k)$ need not work at another, so progress requires selecting, adapting, and combining algebraic constructions across parameter pairs — a combinatorial search over construction families, parent codes, and modification strategies that is too large for brute-force [s:004][s:013]. Prior computational searches exploited quasi-cyclic families, secondary constructions (Construction X/XX, shortening, puncturing), or group-invariant searches, but each was limited to a single family or hand-designed procedure [s:013].

## 3. What Solution Worked

LinCodeEvolve evolves *construction programs* — not raw code matrices — using an LLM inside an evolutionary loop built on ShinkaEvolve [s:006][s:014]. The key design choices are: (1) a three-role agent chain where an oracle diagnoses the current code, a strategist selects a construction approach and writes a structured plan, and an implementer translates the plan into a program that can call a Toolkit of 87 hand-written coding-theory strategies (cyclic codes, BCH codes, quasi-cyclic lifts, Construction X, simulated annealing, etc.) [s:020][s:025][s:035]; (2) eight specialist islands, each seeded with a different construction family prompt, plus a cold-start island and an invention island with no Toolkit access, with migration every six generations [s:033][s:034]; (3) a lexicographic fitness $(d, -A_d)$ that prefers higher minimum distance and, at equal distance, fewer minimum-weight codewords, providing finer-grained search signal [s:021][s:029]; and (4) strict exact verification — only evaluator-computed $(d, A_d)$ enters the archive, never a program's self-reported claims [s:022]. The system discovered seven record-breaking codes, six with concise quasi-cyclic descriptions, improving 22 CodeTables entries [s:002][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Target selection:** Humans examine CodeTables for open entries where $d_{\text{LB}} < d_{\text{UB}}$, looking for plateaus in minimum distance as $n$ increases (e.g., $k=21$ frozen at $d=64$ for $165 \leq n \leq 173$), which suggest unused coordinates [s:037][s:038].
2. **Initialization:** A diverse portfolio of structured code families (design-based, quasi-cyclic, algebraic) is evaluated exactly; the code with the largest minimum distance seeds the search [s:031].
3. **Evolutionary loop:** Each generation, a parent program and its code are selected from an archive of up to 96 programs (one per distinct row space), and the proposal context includes the code's exact $(d, A_d)$, the island's construction family, and accumulated evidence about failed routes [s:022][s:023][s:027].
4. **Proposal via Discover or Invent:** The Discover operator uses three successive LLM calls — oracle diagnoses, strategist plans, implementer codes — while Invent generates a procedure without Toolkit access; both are subject to static checks and a novelty judge that rejects programs hardly different from the parent [s:025][s:026][s:027].
5. **Execution and exact evaluation:** The generated program runs under a time limit, must return a valid $k \times n$ binary matrix of rank $k$, and the evaluator computes the full weight distribution using Brouwer-Zimmermann, recording exact $(d, A_d)$ [s:027][s:029].
6. **Archive update and island migration:** Verified results enter the archive; programs migrate between islands every six generations; if the best score stalls for six generations, a new island is seeded from an archived program [s:034].
7. **Post-search derivation:** The seven parent codes are combined with standard code modification techniques (lengthening, puncturing) to improve 22 additional CodeTables entries at lengths 171–200 [s:007][s:041].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny binary linear code $[n,k] = [7,3]$ with generator matrix $G$ over $\mathbb{F}_2$. The minimum distance equals the minimum Hamming weight among all $2^k - 1 = 7$ nonzero codewords, since the code is linear [s:008]. The fitness is the lexicographic pair $(d, -A_d)$: first maximize $d$, then minimize the number of minimum-weight codewords $A_d$ [s:029]. Below is a deterministic check verifying that for a specific $[7,3]$ code, the minimum distance and weight enumerator computed by brute-force enumeration match the expected values, illustrating the exact evaluation that LinCodeEvolve's evaluator performs on every candidate [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# A [7,4] binary linear code — the Hamming [7,4,3] code.
# Generator matrix in systematic form G = [I_4 | P].
P = np.array([
    [0, 1, 1],
    [1, 0, 1],
    [1, 1, 0],
    [1, 1, 1]
], dtype=int)
I4 = np.eye(4, dtype=int)
G = np.hstack([I4, P])  # shape (4, 7)

# Enumerate all 2^4 - 1 = 15 nonzero codewords
codewords = []
for u in range(1, 16):
    msg = np.array([(u >> b) & 1 for b in range(4)], dtype=int)
    c = (msg @ G) % 2
    codewords.append(c)

# Compute weights and minimum distance d
weights = [int(np.sum(c)) for c in codewords]
d = min(weights)
A_d = weights.count(d)

# Verify: Hamming [7,4,3] has d=3 and A_3=7 (seven weight-3 codewords)
assert d == 3, f"Expected d=3, got {d}"
assert A_d == 7, f"Expected A_3=7, got {A_d}"

# Verify the lexicographic fitness (d, -A_d) used by LinCodeEvolve
fitness = (d, -A_d)
assert fitness == (3, -7), f"Unexpected fitness {fitness}"
```

## 6. Verification & Where It Breaks

All seven discovered codes were verified using both SageMath and Magma, with generator matrices, weight distributions, derivations, and verification scripts provided in the appendix [s:042]. Markus Grassl, the maintainer of CodeTables, independently checked the new constructions and accepted them for inclusion [s:042]. The improvements are measured against the CodeTables snapshot of 24–25 September 2026 [s:040][s:042]. The approach breaks down or faces limits in several ways: (1) the search targets fixed $(n,k)$ pairs chosen by human intuition, so it cannot autonomously discover which parameters are worth attacking [s:037]; (2) exact minimum-distance evaluation is the bottleneck — at the dimensions considered, one evaluation takes seconds while a model proposal takes minutes, so each generated program must search many candidates per execution to amortize the LLM cost [s:019]; (3) the LLM often returns the parent matrix unchanged, a known collapse phenomenon in LLM mutation chains, requiring the novelty judge and island diversity to maintain search pressure [s:015][s:027]; and (4) programs that crash, time out, or return invalid matrices are scored as if they returned the parent unchanged, which can slow convergence when the proposal budget is tight [s:027].
