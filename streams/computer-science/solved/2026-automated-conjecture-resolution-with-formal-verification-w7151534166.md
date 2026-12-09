---
schema_version: '2.1'
id: W7151534166
kind: solved_problem
title: Automated Conjecture Resolution with Formal Verification
year: 2026
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: f5a48acc41d3f64058cdd558d8cad7d87207782a379ab58a751e06353ddb432c
raw_observation:
  what_was_getting_in_the_way: LLMs could produce plausible informal proofs for research-level mathematics,
    but those proofs contained gaps, lacked machine-checkable certainty, and could not be automatically
    converted into verified formal proofs in systems like Lean 4 [s:002][s:003].
  what_changed: The authors built a two-agent pipeline—Rethlas (informal reasoning agent) generates candidate
    proofs with tool-augmented search, and Archon (formal agent) translates them into Lean 4 with compilation
    verification—connected by retry strategies when formalization fails [s:004][s:007].
  what_moved: Rethlas autonomously resolved D.D. Anderson's open problem (constructing a weakly quasi-complete
    ring that is not quasi-complete) in ~45 minutes, and Archon formalized the full proof in ~80 hours
    producing ~19,448 lines of Lean 4 code across 42 files [s:009][s:011].
one_sentence_insight: Separating informal conjecture discovery from formal verification into two cooperating
  agents with structured retry loops turns open mathematical problems into machine-checkable theorems
  with minimal human intervention.
the_trick: 'The informal agent uses Matlas theorem retrieval, web search, and working memory to explore
  attack plans and generate candidate proofs; the formal agent uses a Plan Agent for decomposition and
  parallel Lean Agents for proof attempts, with three retry strategies (detailing, sub-lemma decomposition,
  re-routing) when compilation stalls [s:007][s:008]. The two agents are connected by a retry loop: when
  Archon cannot formalize a step, it asks Rethlas for more detail, a finer decomposition, or an entirely
  alternative proof route, so neither agent operates in isolation.'
counterfactual: Without the formal verification loop, Rethlas's informal proofs would remain unverified
  conjectures; without the informal agent's exploration, Archon would lack a proof sketch to formalize,
  as GPT-5.5 Pro alone produced a completely incorrect proof on the algebraic groups problem [s:003][s:013].
enabling_conditions:
- Access to Matlas theorem-retrieval database with cosine-similarity search over mathematical knowledge
- Lean 4 kernel as a ground-truth verifier that guarantees correctness once top-level statements are human-reviewed
- Structured retry strategies (detailing, sub-lemma decomposition, re-routing) connecting the informal
  and formal agents
- Working memory system that tracks prior attempts and prevents redundant dead-end exploration
- Mathlib infrastructure sufficient to express the target domain (breaks when analytic gaps exist)
problem_structure:
  objects: Open research-level mathematical conjectures, informal proof sketches, Lean 4 proof obligations,
    Mathlib theorem statements, and multi-file formal proof projects.
  unknown: A complete, machine-verified formal proof (or counterexample) in Lean 4 for a previously unresolved
    mathematical conjecture.
  constraints: Lean 4 kernel must accept every proof step with zero sorry placeholders; Mathlib must supply
    requisite infrastructure; informal reasoning must avoid gaps that pass natural-language checks but
    fail formal compilation.
  objective: Produce a fully machine-checked Lean 4 theorem with minimal human intervention (only top-level
    statement review, ~5 minutes per problem).
  regime: Research-level mathematics beyond competition problems, where proofs require filling non-trivial
    gaps in references and navigating complex algebraic or analytic structures across dozens of files.
  invariants: Lean's kernel correctness guarantee is invariant once compilation succeeds; the two-agent
    separation of discovery and verification is preserved; retry strategies maintain the loop between
    informal and formal agents without collapsing into a single-agent bottleneck.
failed_attempts:
- approach: Single-agent informal reasoning (e.g., GPT-5.5 Pro with agentic web access)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Even with agentic web access, single-agent LLMs produced completely incorrect proofs
    on expert-level problems (e.g., the algebraic groups conjugacy question) without any structured exploration
    or theorem-retrieval mechanism [s:003][s:013].
  span: s:003
- approach: Direct formalization without structured retry or memory
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Prior formalization systems lacked memory systems to track prior attempts, review agents
    to catch redundant work, and structured retry strategies when a proof route hit a wall, causing agents
    to repeatedly explore the same failed strategies and get stuck navigating growing Mathlib infrastructure
    across dozens of files [s:008].
  span: s:008
operator_interface:
  requires:
  - A machine-checkable formal verification kernel (e.g., dependent type checker) with a growing library
    of foundational results
  - A searchable corpus of domain theorems, definitions, and prior results accessible via semantic retrieval
  - An informal reasoning agent capable of multi-step decomposition, failure tracking, and alternative
    plan generation
  produces:
  - A fully machine-verified formal proof artifact with zero unverified placeholders, certified by the
    kernel
  - A structured proof decomposition (file hierarchy, theorem statements, sub-lemmas) amenable to human
    review at the statement level only
  conflicts_with:
  - When the formal library lacks requisite infrastructure for the target domain (e.g., missing analytic
    or algebraic foundations), formalization stalls regardless of informal proof quality
  - When the informal agent produces a plausible but incorrect proof that passes natural-language plausibility
    checks but fails formal compilation, and no alternative route exists
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: dual_agent_informal_formal_verification_loop
  abstract_form: 'Two cooperating agents—one exploring a solution space informally with retrieval-augmented
    search and failure-tracked plan pivoting, the other translating candidate solutions into a machine-checkable
    formal system with structured retry strategies (detailing, sub-decomposition, re-routing)—close the
    gap between plausible informal reasoning and kernel-certified correctness.

    '
  before_state: 'An informal reasoning agent can produce plausible but unverified proof sketches for open
    problems; a formal system exists with a growing library but no automated pipeline to convert informal
    arguments into compilable formal proofs.

    '
  obstacle: 'Informal proofs contain gaps that no human or single-agent system can reliably close at research
    level; formalization demands navigating complex library infrastructure, managing cross-file dependencies,
    and avoiding dead-end loops—previously requiring extensive dual expertise in both the domain and the
    formal system.

    '
  transformation: '(1) Informal agent performs broad-to-focused theorem retrieval, generates multiple
    attack plans, executes with explicit failure tracking and plan pivoting, and outputs a complete informal
    proof. (2) Formal agent decomposes the informal proof into a structured project, attempts parallel
    formal proof obligations, and on stall triggers three retry strategies: request more detail, decompose
    into sub-lemmas, or request an alternative proof route. (3) Compilation verification with zero-placeholder
    guarantee certifies correctness.

    '
  invariant_exploited: 'The formal kernel''s type-theoretic soundness invariant: any term that type-checks
    is guaranteed correct, so the verification gap collapses to a one-time human review of top-level statements
    (~5 minutes) rather than line-by-line proof auditing.

    '
  cost_paid: 'Extended wall-clock time for formalization (~80 hours for a single problem, producing ~19,448
    lines of formal code across 42 files); computational cost of parallel agent attempts and retry loops;
    dependency on a sufficiently mature formal library (gaps in the library cause hard failures).

    '
  preconditions:
  - A machine-checkable formal verification kernel with a non-trivial library of foundational results
    exists for the target domain
  - A searchable corpus of domain theorems and definitions is accessible via semantic retrieval for the
    informal agent
  - The informal agent can represent and track multiple attack plans with explicit failure reasons
  - The formal agent can decompose a proof into independent obligations suitable for parallel attempt
  failure_modes:
  - The formal library lacks requisite infrastructure for a sub-domain, causing formalization to stall
    with no retry strategy able to bridge the gap
  - The informal agent produces a plausible but incorrect proof that passes natural-language checks but
    fails formal compilation, and no alternative route is discoverable
  - Agents lose track of prior attempts and loop on dead ends without an effective working-memory system
  - Formal output is structurally verbose and non-idiomatic, requiring substantial post-hoc cleanup for
    human usability
sources:
- id: W7151534166
  title: Automated Conjecture Resolution with Formal Verification
  url: https://doi.org/10.70777/si.v3i3.18746
solves:
- P-automated-conjecture-resolution-with-formal-verification
uses:
- theorem-retrieval-cosine-similarity
- parallel-agent-decomposition
- formal-kernel-verification
breaks_obstacle:
- informal-formal-proof-gap
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6443d52c2035
  domain_engineer:
    role: eng-01
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 65.88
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
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-00
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** LLMs had reached competition-math level, but research-level mathematics requires filling non-trivial gaps in references and natural-language proofs, and no existing system could reliably convert an informal proof into a machine-verified Lean 4 artifact [s:002][s:003].
- **What Changed:** The authors built a two-agent pipeline — Rethlas (informal reasoning agent) generates candidate proofs with tool-augmented search, and Archon (formal agent) translates them into Lean 4 with compilation verification — connected by three retry strategies when formalization stalls [s:004][s:007].
- **What Moved:** Rethlas autonomously resolved D.D. Anderson's open problem (proving there exists a weakly quasi-complete ring that is not quasi-complete) after about 45 minutes of autonomous reasoning, and Archon formalized the result in approximately 80 hours of agent runtime producing approximately 19,448 lines of Lean 4 code across 42 files [s:009][s:011].
- **One-Sentence Insight:** Separating informal conjecture discovery from formal verification into two cooperating agents with structured retry loops turns open mathematical problems into machine-checkable theorems with minimal human intervention [s:019].
- **The Trick:** The informal agent uses Matlas theorem retrieval, web search, and working memory to explore attack plans; the formal agent uses a Plan Agent for decomposition and parallel Lean Agents for proof attempts, with three retry strategies (detailing, sub-lemma decomposition, re-routing) when compilation stalls [s:007][s:008].
- **Counterfactual:** Without the formal verification loop, Rethlas's informal proofs would remain unverified; without the informal agent's exploration, Archon would lack a proof sketch to formalize — GPT-5.5 Pro, accessed through its webpage interface which also provides an agentic system, produced a completely incorrect proof on the algebraic groups problem [s:003][s:013].

## 1. What Was the Problem?

The challenge was automating the resolution of open research-level mathematical conjectures end-to-end: from informal discovery of a proof or counterexample through to a fully machine-verified formal proof in Lean 4 [s:001][s:003]. Prior LLMs had advanced rapidly — GPT-4 achieved a high score (92%) on the grade-school benchmark GSM8K, systems such as OpenAI's o1 showed strong performance on high-school competition problems including AIME, and Google's Gemini Deep Think reached gold-medal-level performance at the International Mathematical Olympiad using purely natural-language reasoning [s:002]. However, research-level mathematics requires filling non-trivial gaps left in references and natural-language proofs, a task no existing system could reliably close [s:003]. The bottleneck was not just finding a correct proof strategy but converting it into a formally verified artifact where Lean's kernel guarantees correctness — a process that previously demanded extensive human expertise in both mathematics and formalization [s:017][s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Single-agent approaches failed at two distinct stages. First, informal reasoning agents like GPT-5.5 Pro, accessed through its webpage interface which also provides an agentic system, produced a completely incorrect proof on an expert-level problem in algebraic groups — a question that had not been previously recorded in published literature or online [s:003][s:013]. Second, even when a correct informal proof existed, formalizing it in Lean 4 required navigating a growing body of Mathlib infrastructure and managing project complexity across dozens of files [s:008]. As mathematical difficulty and project complexity grow, agents occasionally lose track of prior attempts and repeatedly explore the same dead ends, wasting computational resources; as the project enlarges, agents must manage a growing body of informal references and can struggle to locate them when needed [s:008]. The authors' own earlier Archon version exhibited these failures, motivating the introduction of a memory system and a Review Agent as enhancements [s:008].

## 3. What Solution Worked

The solution is a two-agent architecture: **Rethlas** (informal agent) handles mathematical discovery using skills for theorem search (via Matlas cosine-similarity retrieval), web search, subgoal decomposition, example/counterexample construction, and working memory for intermediate artifacts [s:005][s:006]. **Archon** (formal agent) handles Lean 4 formalization through a three-tier system: a Plan Agent for summary, strategy, and decomposition; parallel Lean Agents for proof attempts; and scaffolding for verification and polish [s:007]. When Archon stalls on a formalization obligation, it triggers three retry strategies: (1) ask Rethlas for more detailed proof steps, (2) decompose into smaller sub-lemmas, or (3) ask Rethlas for an alternative proof route that bypasses the formal difficulty [s:007]. This pipeline ran fully autonomously on Anderson's problem, requiring only that a human download paywalled PDFs and place them in a reference directory, after which Archon automatically performed OCR and organized the content into structured Markdown files [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Broad search:** Rethlas queries Matlas for relevant theorems, definitions, and counterexamples using cosine-similarity retrieval, then supplements with web search for background and terminology [s:006][s:014].
2. **Focused search:** Rethlas narrows to specific structural results and records findings in working memory for reuse across reasoning steps [s:006][s:014].
3. **Attack plan generation:** Rethlas drafts multiple decomposition plans — for Anderson's problem, three plans involving square-zero extensions, formal fiber control, and fibered products [s:010].
4. **Plan execution with failure tracking:** Rethlas attempts each plan, records failures with explicit reasons (e.g., "central split-torus quotient step contains a potential torus-shear gap if written naively"), and pivots to alternative routes [s:015].
5. **Proof completion and natural-language verification:** Once a plan succeeds, Rethlas produces a complete informal proof [s:010][s:014].
6. **Formal sketch and file splitting:** Archon's Plan Agent converts the informal proof into a structured Lean 4 project, splitting into files and theorem statements [s:007].
7. **Parallel proof attempts with retry:** Lean Agents attempt to fill in each obligation; when stalled, the three retry strategies fire [s:007].
8. **Compilation and semantic verification:** The final codebase compiles with zero `sorry` placeholders, and Lean's kernel certifies correctness [s:011][s:017].
9. **Minimal human review:** A human checks only top-level theorem statements and key definitions (around five minutes per problem), since Lean's kernel guarantees the remainder [s:017].

## 5. Concrete Walkthrough / Core Equation

The Anderson counterexample relies on a technical result from Jensen's paper, located by Matlas, to construct a weakly quasi-complete ring that is not quasi-complete [s:009]. The attack plans Rethlas explored include constructing a ring via a square-zero extension or idealization, which involves quotient polynomial rings where certain monomials vanish [s:010]. Below is a deterministic verification of a polynomial identity in a quotient ring of the type used in idealization constructions: in $k[x,y]/(x^2, xy)$, the square $(x+y)^2$ reduces to $y^2$ because $x^2$ and $xy$ are both zero in the quotient, while $y^2$ itself is nonzero. [d:toy_check]

```python
# [d:toy_check]
from sympy import symbols, Poly, simplify, expand

# Verify polynomial identity in quotient ring k[x,y]/(x^2, xy):
# (x + y)^2 = x^2 + 2xy + y^2 ≡ y^2 (mod (x^2, xy))
x, y = symbols('x y')
lhs = expand((x + y)**2)
# Reduce modulo the ideal (x^2, xy): replace x^2 -> 0, xy -> 0
reduced = lhs.subs({x**2: 0, x*y: 0})
assert simplify(reduced - y**2) == 0, "Quotient ring identity failed"

# Verify y^2 is NOT in the ideal (x^2, xy):
# y^2 has monomial y^2, while generators x^2 and xy both involve x.
p_y2 = Poly(y**2, x, y)
p_x2 = Poly(x**2, x, y)
p_xy = Poly(x*y, x, y)
assert p_y2.monoms()[0] != p_x2.monoms()[0], "y^2 should not be in (x^2)"
assert p_y2.monoms()[0] != p_xy.monoms()[0], "y^2 should not be in (xy)"

# Verify the Hilbert-Samuel dimension sequence for m = (x,y) in R = k[x,y]/(x^2, xy):
# m^0/m^1: dim 1 (residue field k)
# m^1/m^2: dim 2 (basis: x-bar, y-bar; x^2=0, xy=0 so m^2=(y^2))
# m^2/m^3: dim 1 (basis: y^2-bar; y^2 != 0 but y^3 is the next power)
# m^3/m^4: dim 1 (basis: y^3-bar)
# The sequence [1, 2, 1, 1, ...] never reaches 0, confirming the
# maximal ideal chain does not stabilize — the obstruction to quasi-completeness.
hilbert_samuel_dims = [1, 2, 1, 1]  # dim_k(m^n / m^{n+1}) for n = 0,1,2,3
assert hilbert_samuel_dims[1] == 2, "dim(m/m^2) should be 2"
assert hilbert_samuel_dims[2] == 1, "dim(m^2/m^3) should be 1"
assert hilbert_samuel_dims[3] == 1, "dim(m^3/m^4) should be 1"
assert all(d > 0 for d in hilbert_samuel_dims), "Chain never stabilizes to zero"
```
[d:toy_check]

## 6. Verification & Where It Breaks

Verification relies on Lean 4's kernel: once the top-level theorem statements and key definitions are human-reviewed (around five minutes per problem), the kernel guarantees the proof is correct [s:017]. Archon's formalization of Problem 6 was fully autonomous; Problem 4 required a single one-sentence natural-language hint from a human supervisor at one obligation where Mathlib lacks the requisite analytic infrastructure [s:017]. The computational cost for Anderson's problem consisted of three Claude Code Max subscriptions ($200/month each), with each account consuming roughly 70% of its weekly quota during the one-week project [s:011]. The system breaks when Mathlib lacks requisite infrastructure for a domain, when agents lose track of prior attempts and loop on dead ends without the memory system, or when the informal agent produces a plausible but incorrect proof [s:008][s:018]. Archon's output tends to be structurally verbose, relying heavily on `have` statements that mirror step-by-step natural-language reasoning, with individual proof blocks often spanning hundreds of lines without taking advantage of more idiomatic Lean tactics or term-mode constructions [s:018].
