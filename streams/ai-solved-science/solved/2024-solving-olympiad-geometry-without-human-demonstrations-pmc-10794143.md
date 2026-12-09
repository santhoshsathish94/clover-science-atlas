---
schema_version: '2.1'
id: PMC-10794143
kind: solved_problem
title: Solving olympiad geometry without human demonstrations
year: 2024
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 509813dfce2857623bc826352f4b294d8cd86cc43e1d65bca3a89284ffaf618d
raw_observation:
  what_was_getting_in_the_way: Training data of human proofs translated into machine-verifiable languages
    are scarce in geometry because geometry-specific languages are narrowly defined and unable to express
    many human proofs that use tools beyond their scope, such as complex numbers, creating a data bottleneck
    that caused geometry to lag behind recent progress using human demonstrations [s:004].
  what_changed: The authors generated approximately 100 million synthetic theorems and proofs from randomly
    sampled premises using a symbolic deduction engine, sidestepping the need for translating human-provided
    proof examples, and introduced the concept of dependency difference to produce nearly 10 million synthetic
    proof steps that construct auxiliary points [s:005].
  what_moved: AlphaGeometry solved 25 problems on the IMO-AG-30 benchmark, compared to 10 for the previous
    state of the art (Wu's method) and 18 for the strongest baseline (DD + AR + human-designed heuristics),
    surpassing the performance of the average IMO contestant [s:021][s:027].
one_sentence_insight: By generating synthetic proofs from random premises and training a language model
  to perform only auxiliary construction while delegating deduction to a symbolic engine, one can reach
  olympiad-level geometry proving without any human proof.
the_trick: 'The dependency difference between a conclusion''s premises and its conclusion objects is moved
  into the proof itself, so a generative model learns to construct auxiliary points—the key exogenous
  term generation challenge—while a symbolic engine handles all pure deduction steps [s:011][s:013]. During
  proof search the language model and symbolic engine take turns: the model proposes auxiliary constructions
  and the engine expands its deduction closure after each one, with beam search exploring the top-k constructions
  until the conclusion is found [s:013].'
counterfactual: Without the synthetic data generation pipeline, the data bottleneck from scarce human-annotated
  geometry proofs would have persisted, leaving geometry behind other olympiad domains in learning-based
  progress [s:004]. Without the dependency-difference mechanism, the model would have no signal for learning
  auxiliary construction—the infinite branching challenge that human-designed heuristics failed to tame
  [s:011].
enabling_conditions:
- A symbolic deduction engine (DD + AR) capable of computing deduction closures from arbitrary premise
  sets, providing ground-truth proof traces for synthetic data generation [s:010]
- A constructive diagram builder language that creates one geometric object at a time, guaranteeing self-consistent
  premises for sampling nearly 1 billion random theorem configurations [s:008][s:029]
- The dependency difference concept that cleanly separates what the symbolic engine can deduce from what
  requires creative auxiliary construction, giving the language model a well-defined learning target [s:011]
problem_structure:
  objects: Euclidean plane geometry objects—points, lines, circles, angles, ratios, and distances—represented
    in a constructive diagram builder language where each object is created one at a time from previously
    constructed objects [s:008][s:029].
  unknown: A sequence of auxiliary point constructions (exogenous terms) that, when added to the initial
    premises, allows the symbolic deduction engine to reach the target conclusion [s:011][s:013].
  constraints: All constructions must be geometrically valid (non-degenerate, self-consistent); the proof
    must use only the specialized geometry toolkit's deduction rules (angle chasing, ratio chasing, distance
    chasing via DD + AR); auxiliary constructions introduce infinite branching points in the search tree
    [s:011][s:015][s:016].
  objective: Produce a complete formal proof—premises, auxiliary constructions, and deduction chain—that
    establishes the geometric conclusion, verified by the symbolic engine [s:013][s:014].
  regime: Olympiad-level Euclidean plane geometry theorem proving, where problems require creative auxiliary
    constructions beyond what purely symbolic search or purely algebraic methods can find within practical
    time and memory bounds [s:004][s:015][s:016].
  invariants: The deduction closure computed by DD + AR is deterministic given a premise set; the dependency
    difference between premises and conclusion is invariant under the choice of proof path; the algebraic
    reasoning equalities (a − b = c − d form) are preserved under Gaussian elimination on coefficient
    matrices [s:010][s:011][s:032][s:033].
failed_attempts:
- approach: Computer algebra methods (Gröbner bases, Wu's method) treating geometry statements as polynomial
    equations
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: These methods have theoretical guarantees but often suffer from large time and memory
    complexity, making them impractical for olympiad-level problems that require creative auxiliary constructions
    beyond polynomial equation solving [s:015][s:016].
  span: s:015
- approach: Search/axiomatic methods with human-designed heuristics (DD + AR with 18 heuristics by Chou
    et al.)
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Auxiliary construction introduces infinite branching points to the search tree, and the
    18 human-designed heuristics for pruning this branching were limited, solving only 18 of 30 problems
    on IMO-AG-30 [s:011][s:021].
  span: s:011
- approach: Large language models (GPT-4) producing full natural-language geometry proofs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: GPT-4 achieved a 0% success rate on IMO-AG-30, often making syntactic and semantic errors
    throughout its outputs, showing little understanding of geometry knowledge [s:016].
  span: s:016
operator_interface:
  requires:
  - A formal domain language with a complete symbolic deduction engine capable of computing deduction
    closures from arbitrary premise sets
  - A constructive diagram/premise builder that generates syntactically valid (non-self-contradicting)
    random premises one object at a time
  - A well-defined notion of dependency difference (terms in premises that a conclusion is independent
    of) to isolate the auxiliary-construction sub-problem
  produces:
  - A neuro-symbolic prover where a neural model generates only auxiliary constructions while a symbolic
    engine handles all pure deduction, achieving olympiad-level performance without human proof demonstrations
  - A synthetic training corpus of premise-conclusion-proof triples minted at scale from random premises,
    bypassing the need for human-annotated examples
  conflicts_with:
  - Domains where the symbolic deduction engine is incomplete or cannot express the full proof language
    needed (e.g., domains requiring tools outside the engine's scope)
  - Problems where the constructive diagram builder cannot generate premises covering the required object
    types or geometric configurations
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: synthetic_deduction_closure_data_minting
  abstract_form: 'Generate massive synthetic training data by randomly sampling premises, running a complete
    symbolic deduction engine to compute full deduction closures, extracting minimal proof triples via
    traceback, and isolating the irreducible auxiliary-construction sub-problem via dependency difference
    so a neural model learns only the exogenous term generation while deduction is delegated to the symbolic
    engine.

    '
  before_state: 'A formal domain where a symbolic deduction engine exists and can compute deduction closures,
    but human-annotated proof examples in the machine-verifiable language are extremely scarce because
    the domain-specific language is too narrow to express many human proof strategies, creating a data
    bottleneck that blocks learning-based approaches.

    '
  obstacle: 'The key challenge (auxiliary construction) introduces infinite branching in the search tree,
    and the only available training signal—human proofs translated into the formal language—is bottlenecked
    by the translation gap: the formal language cannot express many human proof techniques, so the scarce
    examples systematically underrepresent the hardest reasoning steps.

    '
  transformation: '(1) Sample ~10^9 random valid premises via a constructive builder. (2) Run the symbolic
    deduction engine on each to obtain a DAG of all reachable conclusions. (3) Traceback each node to
    extract minimal (premises, conclusion, proof) triples. (4) Compute the dependency difference—terms
    in premises that the conclusion does not depend on—and move them into the proof, converting the problem
    into a pure auxiliary-construction task. (5) Pretrain a neural model on all synthetic proofs, then
    fine-tune on the subset requiring auxiliary construction. (6) At test time, interleave neural auxiliary-construction
    proposals with symbolic deduction-closure expansion in a beam search.

    '
  invariant_exploited: 'The symbolic deduction engine is sound and complete within its language, so any
    valid deduction closure computed from random premises is a correct proof; the dependency difference
    is a well-defined algebraic property of the premise-conclusion DAG that cleanly separates deduction
    (engine''s job) from construction (model''s job), allowing the neural model to focus its capacity
    on the single hardest sub-problem.

    '
  cost_paid: '~10^9 random premise samples and ~10^8 deduction-closure computations to mint ~10^8 training
    examples; ~10^7 examples requiring fine-tuning for auxiliary construction; beam search at test time
    with large beam width (512) for thorough exploration; the formal language''s limited expressiveness
    restricts coverage to problems representable within it.

    '
  preconditions:
  - A sound and complete symbolic deduction engine exists for the target formal domain
  - A constructive premise builder can generate valid random premises without self-contradiction
  - The target problem class is fully expressible in the formal language (no tools needed beyond the engine's
    scope)
  - The dependency difference between premises and conclusion is computable from the deduction DAG
  failure_modes:
  - Problem classes outside the formal language's expressiveness (e.g., requiring complex numbers, inequalities,
    or combinatorial reasoning) cannot be represented or solved
  - Random premise sampling may fail to cover rare or structured configurations needed for specific problem
    classes
  - The symbolic engine's incompleteness within its own language creates blind spots that neither the
    neural model nor the engine can fill
  - Proof readability is limited because the system operates with a lower-level toolkit than human provers
sources:
- id: PMC-10794143
  title: Solving olympiad geometry without human demonstrations
  url: https://doi.org/10.1038/s41586-023-06747-5
solves:
- P-solving-olympiad-geometry-without-human-demonstrations
uses:
- synthetic-deduction-closure-data-minting
- neuro-symbolic-deduction-delegation
breaks_obstacle:
- human-demonstration-data-scarcity-in-formal-domain
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 52d4ec7b4301
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 59.28
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Training data of human proofs translated into machine-verifiable languages are scarce in geometry because geometry-specific languages are narrowly defined and unable to express many human proofs that use tools beyond their scope, such as complex numbers, creating a data bottleneck that caused geometry to lag behind recent progress using human demonstrations [s:004].
- **What Changed:** The authors generated approximately 100 million synthetic theorems and proofs from randomly sampled premises using a symbolic deduction engine, sidestepping the need for translating human-provided proof examples, and introduced the concept of dependency difference to produce nearly 10 million synthetic proof steps that construct auxiliary points [s:005].
- **What Moved:** AlphaGeometry solved 25 problems on the IMO-AG-30 benchmark, compared to 10 for the previous state of the art (Wu's method) and 18 for the strongest baseline (DD + AR + human-designed heuristics), surpassing the performance of the average IMO contestant [s:021][s:027].
- **One-Sentence Insight:** By generating synthetic proofs from random premises and training a language model to perform only auxiliary construction while delegating deduction to a symbolic engine, one can reach olympiad-level geometry proving without any human proof demonstrations [s:005][s:006].
- **The Trick:** The dependency difference between a conclusion's premises and its conclusion objects is moved into the proof itself, so a generative model learns to construct auxiliary points—the key exogenous term generation challenge—while a symbolic engine handles all pure deduction steps [s:011][s:013].
- **Counterfactual:** Without the synthetic data generation pipeline, the data bottleneck from scarce human-annotated geometry proofs would have persisted, leaving geometry behind other olympiad domains in learning-based progress [s:004].

## 1. What Was the Problem?
Euclidean plane geometry theorem proving at the olympiad level is difficult for learning-based methods because training data of human proofs translated into machine-verifiable languages are scarce [s:004]. Geometry has very few proof examples in general-purpose mathematical languages such as Lean owing to translation difficulties unique to geometry [s:004]. Geometry-specific languages are narrowly defined and unable to express many human proofs that use tools beyond their scope, such as complex numbers [s:004]. This creates a data bottleneck causing geometry to lag behind recent progress that uses human demonstrations [s:004]. Current approaches to geometry therefore still primarily rely on symbolic methods and human-designed, hard-coded search heuristics [s:004]. The goal is to match top human performances at the olympiad level, a notable milestone of AI research [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Geometry theorem provers in the literature fall into two categories: computer algebra methods (Gröbner bases, Wu's method) which treat geometry statements as polynomial equations and have theoretical guarantees but often large time and memory complexity, and search/axiomatic methods which treat theorem proving as step-by-step search using geometry axioms [s:015][s:016]. The strongest search baseline used DD + AR with 18 human-designed heuristics by Chou et al. and solved 18 problems on IMO-AG-30 [s:021]. Large language models like GPT-4 have a success rate of 0% when producing full natural-language proofs on IMO-AG-30, often making syntactic and semantic errors throughout their outputs, showing little understanding of geometry knowledge [s:016]. The fundamental bottleneck is that auxiliary construction—the key challenge in theorem proving—introduces infinite branching points to the search tree, and human-designed heuristics for this task are limited [s:011].

## 3. What Solution Worked
AlphaGeometry uses a neuro-symbolic approach: a transformer language model is pretrained on 100 million synthetically generated proofs and fine-tuned on roughly 9 million proofs requiring auxiliary constructions [s:018]. The synthetic data generation samples nearly 1 billion random theorem premises, runs a symbolic deduction engine (DD + AR) to obtain deduction closures, and extracts minimal premise-conclusion-proof triples via traceback [s:008][s:009]. The key innovation is the dependency difference concept: terms in the premises that the conclusion is independent of are moved into the proof, allowing the language model to learn auxiliary construction [s:011]. During proof search, the language model and symbolic engine take turns—the model generates auxiliary constructions while the engine expands its deduction closure [s:013]. The symbolic engine combines deductive database (DD) with algebraic reasoning (AR) for angle, ratio, and distance chasing, representing a new state of the art in symbolic geometry reasoning [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Sample nearly 1 billion random theorem premises using a constructive diagram builder language that creates one object at a time to avoid self-contradicting premises [s:008][s:029].
2. Run the symbolic deduction engine (DD + AR) on each premise set to obtain a directed acyclic graph of all reachable conclusions [s:009][s:010].
3. For each node in the DAG, perform traceback to find its minimal set of necessary premises and dependency deductions, yielding synthetic training examples (premises, conclusion, proof) [s:009].
4. Identify the dependency difference—terms in premises that the conclusion is independent of—and move them into the proof so the model learns auxiliary construction [s:011].
5. Serialize each example as '<premises><conclusion><proof>' and pretrain a transformer language model on all 100 million synthetic proofs [s:012][s:018].
6. Fine-tune the model on the subset of roughly 9 million proofs requiring auxiliary constructions to focus on its assigned task during proof search [s:018].
7. During test-time proof search, seed the model with the problem statement and let it generate auxiliary constructions one at a time, with the symbolic engine expanding its deduction closure after each construction [s:013].
8. Use beam search to explore the top k constructions, with the search terminating when the conclusion is found or maximum iterations are reached [s:013].
9. The algebraic reasoning component uses Gaussian elimination on coefficient matrices to deduce new equalities, with traceback via mixed-integer linear programming to find minimal premise sets [s:032][s:033][s:039].
10. Apply exhaustive trial-and-error proof pruning during both data generation and test time to remove vacuous auxiliary constructions [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider the algebraic reasoning step where equalities of the form a − b = c − d are converted to a − b − c + d = 0 and represented as rows in a coefficient matrix [s:032]. Given three input equalities 'a − b = b − c', 'd − c = a − d', and 'b − c = c − e', Gaussian elimination produces a reduced matrix from which new equalities can be deduced by checking permutations [s:033]. The paper shows that from these three equalities, AR deduces b = d [s:034]. The coefficient matrix has entries +1, −1, −1, +1 at columns corresponding to variables a, b, c, d for each equality of the form a − b − c + d = 0 [s:033].

```python
# [d:toy_check]
import numpy as np

# Three equalities: a-b=b-c, d-c=a-d, b-c=c-e
# Rewritten as: a-2b+c=0, -a+b-c+d=0, b-2c+e=0
# Coefficient matrix with columns [a, b, c, d, e]
A = np.array([
    [ 1, -2,  1,  0,  0],  # a - 2b + c = 0
    [-1,  0, -1,  2,  0],  # -a + b - c + d = 0  (from d-c=a-d => -a+b-c+d=0)
    [ 0,  1, -2,  0,  1],  # b - 2c + e = 0
], dtype=float)

# Gaussian elimination to reduced row echelon form
from numpy.linalg import matrix_rank
rref_matrix = A.copy()
rows, cols = rref_matrix.shape
pivot_row = 0
for col in range(cols):
    if pivot_row >= rows:
        break
    col_above = rref_matrix[pivot_row:, col]
    pivot_in_col = np.argmax(np.abs(col_above))
    rref_matrix[[pivot_row, pivot_row + pivot_in_col]] = rref_matrix[[pivot_row + pivot_in_col, pivot_row]]
    if rref_matrix[pivot_row, col] != 0:
        rref_matrix[pivot_row] /= rref_matrix[pivot_row, col]
        for row in range(rows):
            if row != pivot_row:
                rref_matrix[row] -= rref_matrix[row, col] * rref_matrix[pivot_row]
    pivot_row += 1

# From the RREF, verify that b = d is deducible
# The paper's example shows b expressed as combination, and checking permutations
# b - d = 0 should be derivable
# From RREF rows, extract coefficients for b and d
b_coeffs = rref_matrix[:, 1]
d_coeffs = rref_matrix[:, 3]
# Check if b and d have the same relationship (b - d = 0 is implied)
# The paper states b = d is deduced; verify by checking if the difference
# of b and d columns is in the row space
diff = np.zeros(5)
diff[1] = 1  # b
diff[3] = -1  # -d
# Check if diff is in the row space of A (i.e., diff = c^T A for some c)
# Solve A^T c = diff
coeffs, _, _, _ = np.linalg.lstsq(A.T, diff, rcond=None)
reconstruction = coeffs @ A
assert np.allclose(reconstruction, diff, atol=1e-10), "b = d should be deducible from the three input equalities"
```
[d:toy_check]

## 6. Verification & Where It Breaks
AlphaGeometry was evaluated on IMO-AG-30, a test set of 30 classical geometry problems translated from IMO competitions since 2000, where 75% of all non-combinatorial geometry problems can be represented [s:014][s:028]. The system solved 25 problems, with human performance estimated by rescaling IMO contest scores [s:007][s:021]. On a larger test set of 231 geometry problems covering textbook exercises, regional olympiads, and famous theorems, AlphaGeometry solved 98.7% of problems [s:022]. Using only 20% of training data, AlphaGeometry still achieves state-of-the-art results with 21 problems solved, and using less than 2% of the search budget (beam size 8 versus 512), it still solves 21 problems [s:022]. The system operates with a much lower-level toolkit for proving than humans do, limiting coverage of synthetic data, test-time performance, and proof readability [s:023]. Geometric inequality and combinatorial geometry cannot be translated to the specialized environment and are excluded from the benchmark [s:014][s:028].
