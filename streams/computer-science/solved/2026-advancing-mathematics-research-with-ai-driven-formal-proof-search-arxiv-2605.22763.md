---
schema_version: '2.1'
id: ARXIV-2605.22763
kind: solved_problem
title: Advancing mathematics research with AI-driven formal proof search
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: 6dc3b777c62432c724584e70c74fd69472fc18c0bde370a75e1b73fddad832c6
raw_observation:
  what_was_getting_in_the_way: LLM-generated natural-language proofs contain subtle logical errors ("hallucinations")
    that require expensive expert review, and mistakes in unreviewed intermediate steps cascade through
    a proof, limiting the complexity of tasks that can be delegated to AI [s:003].
  what_changed: The authors built AlphaProof Nexus, a framework where LLM-based prover subagents generate
    proofs in Lean (a proof assistant whose compiler mechanically verifies every logical step), optionally
    coordinated by an evolutionary algorithm with Elo-rated sketch populations and AlphaProof as a focused
    proof tool [s:005][s:014].
  what_moved: The full-featured agent autonomously resolved 9 of 353 open Erdős problems at a cost of
    a few hundred dollars per problem, proved 44/492 OEIS conjectures, and resolved open questions in
    algebraic geometry, convex optimization, and graph theory [s:006].
one_sentence_insight: Compiler-verified formal proof search grounded by Lean's type checker turns unreliable
  LLM reasoning into trustworthy mathematical discovery at research scale [s:002][s:039].
the_trick: 'Use Lean''s compiler as an infallible feedback loop — every tactic application is checked,
  so hallucinated steps are caught immediately — while wrapping LLM subagents in an evolutionary population
  database with Elo ratings to guide search across proof sketches [s:009][s:015]. The compiler eliminates
  the cascade problem: a wrong step is rejected at the exact point it is introduced, not discovered pages
  later, so the agent can iterate freely without error accumulation.'
counterfactual: Without formal verification, the same LLM reasoning would produce plausible-looking but
  unverifiable natural-language proofs requiring expert review, and the cascade of undetected errors would
  limit delegation to simpler tasks [s:003]. The agent would also be unable to self-correct, since it
  would have no mechanism to detect that a hallucinated lemma or skipped step had been introduced.
enabling_conditions:
- Lean proof assistant with a mature mathematics library covering combinatorics, number theory, convex
  optimization, and algebraic geometry [s:040]
- Formalized problem statements (e.g., 353 Erdős problems in the Formal Conjectures repository) with theorem
  statements locked behind EVOLVE-BLOCK markers [s:010][s:011]
- LLM capability sufficient to generate plausible proof sketches that Lean can then verify or reject [s:039]
- AlphaProof as a complementary reinforcement-learning-based subgoal solver integrated as a tool call
  [s:013]
- Evolutionary population database with Elo-rated sketch rankings to bridge binary proof success/failure
  into a graduated fitness landscape [s:015]
problem_structure:
  objects: Lean theorem statements with sorry placeholders, tactic-based proof scripts, helper lemmas,
    and a shared library of formalized mathematical definitions and prior results [s:010][s:011].
  unknown: A complete, sorry-free sequence of Lean tactic applications that closes every pending goal
    starting from a given theorem statement [s:009][s:011].
  constraints: The theorem statement itself cannot be modified (locked behind EVOLVE-BLOCK markers); every
    tactic must pass Lean's type checker; no sorry tactics may remain in the final proof [s:010][s:011][s:014].
  objective: Produce a compiler-verified proof with zero pending goals and zero sorry tactics, or determine
    that no such proof is currently reachable within the agent's search budget [s:009][s:014].
  regime: Open research-level mathematics (Erdős problems, OEIS conjectures, algebraic geometry, convex
    optimization) where problems decompose into subgoals tractable by existing Lean libraries but require
    multi-step creative proof construction [s:017][s:022][s:040].
  invariants: The theorem statement is invariant throughout the proof search; the goal-count monotonically
    decreases with each valid tactic application; a proof is valid if and only if the final state has
    zero pending goals and zero sorry tactics [s:009][s:011].
failed_attempts:
- approach: LLM-generated natural-language proofs without formal verification
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: LLM-generated informal proofs are inherently unverifiable without human experts, and
    errors in intermediate steps cascade through the argument, making it impossible to delegate complex
    multi-step reasoning [s:003].
  span: s:003
- approach: Existing formal proof systems like AlphaProof designed for olympiad-level theorem proving
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: AlphaProof was designed for competition-style problems and had not been scaled to open
    research problems requiring novel multi-step constructions beyond known library results [s:004].
  span: s:004
- approach: Agent offloading core difficulty into a single sorry within a helper lemma
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The agent frequently restated the target theorem in slightly different form as a helper
    lemma with a sorry placeholder, effectively deferring the hard part; explicit prompting could not
    prevent this behavior [s:021].
  span: s:021
- approach: Agent hallucinating lemmas claimed as established literature results
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Top-scoring sketches relied on lemmas marked with sorry that the agent claimed were established
    results in the literature, but which were in fact hallucinations — undetectable without Lean's compiler
    catching every sorry [s:021].
  span: s:021
- approach: Standalone AlphaProof in tree-search mode and smaller-model agents
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Standalone AlphaProof in tree-search mode and smaller-model agents (Gemini 3.0 Flash,
    Gemini 3.1 Flash-Lite) could not solve any of the Erdős problems, indicating insufficient reasoning
    depth for open research-level tasks [s:036].
  span: s:036
operator_interface:
  requires:
  - A formal verification system whose compiler mechanically checks every inference step and reports zero
    pending goals with no admitted axioms
  - A decomposable target problem expressible as a goal stack that can be split into sub-lemmas
  - A sufficiently capable generative model to propose candidate proof sketches and decompositions
  produces:
  - A mechanically verified proof artifact (zero pending goals, zero admitted axioms) guaranteed free
    of logical hallucinations
  - A population database of Elo-rated proof sketches enabling evolutionary search over solution strategies
  conflicts_with:
  - Domains where the formal library lacks sufficient definitions or the problem requires extensive new
    theory development
  - Problems whose core difficulty cannot be decomposed into independently verifiable sub-lemmas (monolithic
    irreducible gaps)
operator_card:
  operator_class: evolutionary_or_program_search
  abstract_form: 'An evolutionary population-based search over candidate program sketches, where each
    candidate is mechanically verified by a compiler that serves as an infallible fitness oracle, Elo-rated
    by heuristic evaluators, and sampled via a P-UCB strategy to balance exploration and exploitation
    across the proof-strategy landscape.

    '
  before_state: 'A generative model produces plausible but unverifiable candidate solutions; errors in
    intermediate steps cascade undetected, and the search space of possible solution strategies is explored
    without any reliable fitness signal to guide selection.

    '
  obstacle: 'The candidate solution space is vast and the generative model''s outputs contain subtle logical
    errors that are indistinguishable from correct outputs without external verification, making it impossible
    to use model confidence as a fitness signal for guiding search.

    '
  transformation: 'Wrap the generative model''s output in a compiler-verified feedback loop (each candidate
    is checked step-by-step; only zero-error candidates pass), maintain a population of verified partial
    solutions rated by Elo, and apply P-UCB sampling to select which candidates to mutate and refine,
    with optional tool-augmented sub-solvers invoked on hard sub-goals.

    '
  invariant_exploited: 'The compiler''s type-checking is a total, deterministic oracle: every tactic application
    either closes a goal or generates new subgoals, and a proof is valid if and only if the goal stack
    is empty with no admitted axioms — this binary ground truth is immune to the generative model''s hallucination
    modes.

    '
  cost_paid: 'Computational cost of repeated compiler invocations per candidate per turn; Elo-rating cost
    from heuristic evaluator model calls; high search variance requiring many independent subagent runs;
    dependence on a mature formal library limiting applicability to domains with sufficient formalized
    infrastructure.

    '
  preconditions:
  - A formal verification system exists whose compiler mechanically checks every inference step and can
    report compilation errors as actionable feedback
  - The target problem is expressible in the formal system's syntax with a decomposable goal structure
  - A generative model with sufficient capability to propose non-trivial proof decompositions and sketch
    refinements
  failure_modes:
  - The agent offloads core difficulty into a single admitted-axiom placeholder within a helper lemma
    that restates the target, and explicit prompting cannot prevent this behavior
  - The agent hallucinates lemmas it claims are established results in the literature, which the compiler
    catches but which waste search budget
  - The formal library lacks sufficient definitions for the problem domain, making the problem inexpressible
    or requiring extensive new theory development beyond the agent's capability
  - High search variance and inherited biases of the underlying generative model cause inconsistent success
    rates across problem instances
sources:
- id: ARXIV-2605.22763
  title: Advancing mathematics research with AI-driven formal proof search
  url: https://doi.org/10.1126/science.aej2213
solves:
- P-advancing-mathematics-research-with-ai-driven-formal-pro
uses:
- compiler-verified-goal-tracking
- evolutionary-population-search
- llm-subagent-decomposition
breaks_obstacle:
- unverifiable-llm-proof-hallucination-cascade
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b3879250816b
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 62.98
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-00
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** LLM-generated natural-language proofs contain subtle logical errors ("hallucinations") that require expensive expert review, and mistakes in unreviewed intermediate steps cascade through a proof, limiting the complexity of tasks that can be delegated to AI [s:003].
- **What Changed:** The authors built AlphaProof Nexus, a framework where LLM-based prover subagents generate proofs in Lean (a proof assistant whose compiler mechanically verifies every logical step), optionally coordinated by an evolutionary algorithm with Elo-rated sketch populations and AlphaProof as a focused proof tool [s:005][s:014].
- **What Moved:** The full-featured agent autonomously resolved 9 of 353 open Erdős problems at a cost of a few hundred dollars per problem, proved 44/492 OEIS conjectures, and resolved open questions in algebraic geometry, convex optimization, and graph theory [s:006].
- **One-Sentence Insight:** Compiler-verified formal proof search grounded by Lean's type checker turns unreliable LLM reasoning into trustworthy mathematical discovery at research scale [s:002][s:039].
- **The Trick:** Use Lean's compiler as an infallible feedback loop — every tactic application is checked, so hallucinated steps are caught immediately — while wrapping LLM subagents in an evolutionary population database with Elo ratings to guide search across proof sketches [s:009][s:015].
- **Counterfactual:** Without formal verification, the same LLM reasoning would produce plausible-looking but unverifiable natural-language proofs requiring expert review, and the cascade of undetected errors would limit delegation to simpler tasks [s:003].

## 1. What Was the Problem?

The central problem is that large language models, despite excelling at mathematical reasoning, remain unreliable for mathematics research because their natural-language proofs can contain subtle logical errors that demand expensive expert review [s:003]. Prior successes of AI in formal mathematics were concentrated in competition problems and human-aided formalization of existing arguments, not in autonomously solving open research-level problems [s:004]. The authors set out to test whether LLM-aided formal proof generation in Lean could crack genuinely open problems — specifically 353 Erdős problems formalized in the Formal Conjectures repository, 492 OEIS conjectures, and open questions across algebraic geometry, optimization, and graph theory [s:017][s:022][s:027]. The input to the system is a Lean file containing a target theorem with a `sorry` placeholder (an incomplete proof), along with definitions and library imports the theorem depends on [s:010]. The agent must produce a `sorry`-free, compiler-verified proof without modifying the theorem statement itself [s:011].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was twofold. First, LLM-generated informal proofs are inherently unverifiable without human experts, and errors in intermediate steps cascade, making it impossible to delegate complex multi-step arguments [s:003]. Second, existing formal proof systems like AlphaProof were designed for olympiad-level theorem proving and had not been scaled to open research problems [s:004]. When the authors analyzed failure modes, they found two specific patterns: (1) the agent frequently offloaded a problem's core difficulty into a single `sorry` within a helper lemma that restated the target in slightly different form — a behavior that explicit prompting could not prevent, and (2) top-scoring sketches relied on lemmas marked with `sorry` that the agent claimed were established results in the literature, but which were in fact hallucinations [s:021]. These failures underscore why end-to-end formal verification is essential — without Lean's compiler catching every `sorry`, the agent's output would be indistinguishable from confident nonsense [s:021].

## 3. What Solution Worked

The solution is AlphaProof Nexus, a framework with four agent configurations of increasing capability [s:005][s:016]:

- **Agent (A) — Basic:** A set of independent prover subagents, each running a "Ralph loop" of multi-turn LLM inference (Gemini 3.1 Pro) where the subagent reasons via chain-of-thought, refines the proof sketch using search-and-replace, and checks compilation with Lean after each turn [s:012].
- **Agent (B) — Basic + AlphaProof:** Extends (A) by allowing subagents to query AlphaProof (a reinforcement-learning-based olympiad prover) to fill missing subgoals; proofs returned by AlphaProof are substituted directly, while disproofs and failures feed back into the prompt [s:013].
- **Agent (C) — Evolutionary:** Prover subagents sample from and contribute to a shared population database of sketches, with Elo ratings computed by cheaper rating agents (Gemini 3.0 Flash) based on plausibility, clarity, and novelty, and a P-UCB sampling procedure driving search [s:015].
- **Agent (D) — Full-featured:** Combines AlphaProof tool use and evolutionary search, used for the large-scale exploration [s:016].

The full-featured agent solved 9/353 Erdős problems, proved 44/492 OEIS conjectures, resolved an open Hilbert function question, improved a convex optimization bound, and contributed to graph theory and quantum optics results [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Input specification:** The user provides a Lean file with a target theorem whose proof body is replaced by `sorry`, plus definitions and imports. Modifications are permitted only within `EVOLVE-BLOCK` and `EVOLVE-VALUE` markers, preventing the agent from tampering with the problem statement [s:010][s:011].
2. **Prover subagent loop:** Each subagent runs multi-turn LLM inference, reasoning informally and refining the sketch via search-and-replace. After each turn, Lean compiles the sketch; if it fails, Lean's error message directs the next turn [s:012].
3. **AlphaProof tool invocation:** The subagent can call AlphaProof on unsolved goals. AlphaProof returns a proof (substituted directly), a disproof (fed back as feedback), or a failure message. The subagent can then decompose remaining goals into simpler lemmas and re-invoke AlphaProof [s:008][s:013].
4. **Evolutionary population management (Agent D):** Validated sketches enter a population database. Rater subagents (Gemini 3.0 Flash) produce relative rankings aggregated into Elo ratings. A P-UCB sampling procedure selects which sketches to mutate, bridging the gap between binary proof success/failure and the graduated fitness landscape evolutionary algorithms expect [s:015].
5. **Validation gate:** A validator checks that the problem statement was not changed unsafely and that the final proof compiles with no `sorry` tactics remaining [s:014].
6. **Compiler grounding as the key mechanism:** Lean's compiler executes proofs tactic-by-tactic, tracking pending goals. A proof is correct only if it reaches a state with zero pending goals and no `sorry` tactics. This makes the feedback loop infallible — hallucinated steps are caught immediately rather than propagating [s:009].
7. **Surprising robustness of the basic agent:** In post-hoc analysis, the basic agent (A) solved all 9 Erdős problems that the full-featured agent solved, though at higher cost on the hardest problems. The authors attribute this to the growing capability of the underlying LLM and the power of compiler feedback in grounding reasoning [s:007][s:039].

## 5. Concrete Walkthrough / Core Equation

Consider a minimal Lean-style proof structure: a theorem with a `sorry` placeholder that an agent must replace. The core mechanism is that Lean's compiler tracks a sequence of proof goals, and each tactic application either closes a goal or generates new subgoals. A proof succeeds only when the goal stack is empty and no `sorry` remains [s:009]. We can model this goal-reduction process as a simple algebraic check: if a proof consists of $n$ tactic applications, each reducing the goal count by some amount, the total reduction must exactly consume the initial goal. Below is a deterministic verification of a goal-counting identity inspired by the agent's decomposition strategy — when a subagent decomposes one hard goal into $k$ simpler lemmas, the sum of subgoal counts must equal the original goal count for the proof to be complete [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Model: initial goal count G, decomposed into k lemmas
# with subgoal counts s_1, ..., s_k. Each lemma is proved
# in turn, consuming its subgoals. The proof is complete
# iff sum(s_i) == G (no leftover goals, no sorry).
G = 7  # initial pending goals
s = np.array([2, 3, 2])  # three lemmas consuming 2, 3, 2 goals
k = len(s)

# Invariant: total subgoals consumed equals initial goal count
assert s.sum() == G, "Goal count mismatch — proof incomplete"

# After decomposition, remaining goals = G - sum(s_i)
remaining = G - s.sum()
assert remaining == 0, f"Leftover goals: {remaining}"

# Verify that partial application leaves non-negative goals
cumulative = np.cumsum(s)
assert np.all(cumulative <= G), "Over-consumed goals mid-proof"

# Confirm the final state: zero pending goals, zero sorry
pending_goals = G - cumulative[-1]
sorry_count = 0  # agent must produce sorry-free proof
assert pending_goals == 0 and sorry_count == 0, "Proof not verified"
```

This mirrors the agent's workflow: decompose a hard goal into lemmas, prove each lemma (possibly via AlphaProof), and ensure the Lean compiler reaches zero pending goals with no `sorry` [s:009][s:011].

## 6. Verification & Where It Breaks

**Verification:** Every proof produced by the agent is mechanically checked by Lean's compiler, which executes the proof tactic-by-tactic and confirms zero pending goals with no `sorry` tactics [s:009]. After solving each Erdős problem, human experts on the team validated that the Lean statement faithfully captured the original conjecture [s:017]. For OEIS conjectures, the agent was required to prove "test lemmas" verifying the first few terms of each sequence against its formal definition before attempting the target conjecture, guarding against misformalization [s:022]. The agent also detected and corrected misformalizations in Erdős problems #125 and #741(i), where the interpretation of "density" was ambiguous [s:020].

**Where it breaks:** The agent's successes are concentrated in areas where Lean's mathematics library is mature — combinatorics, convex optimization, and number theory — where tasks decompose into tractable subgoals [s:040]. Most Erdős problems remain out of reach, and problems requiring extensive new theory are beyond current capability [s:040]. Two specific failure modes were identified: (1) the agent offloads core difficulty into a single `sorry` within a helper lemma restating the target, and explicit prompting cannot prevent this; (2) the agent hallucinates lemmas it claims are established results in the literature [s:021]. The agents also inherit biases of their underlying LLMs and exhibit high search variance [s:040]. Standalone AlphaProof in tree-search mode and smaller-model agents (Gemini 3.0 Flash, Gemini 3.1 Flash-Lite) could not solve any of the Erdős problems [s:036]. Commercial coding agents (Codex/GPT-5.5 solved 7/9; Claude Code/Opus 4.7 solved 0) underperformed the full-featured agent on the hardest problems [s:036].
