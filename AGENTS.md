# Clover Science Atlas — 3-Role Team Operating Specification (`AGENTS.md`)

Governed by the Clover Cycle (**`Context -> Direction -> Execution -> Outcome -> Growth`**).

## 1. Mission
Distill humanity's and AI's solved scientific & mathematical breakthroughs into **noise-free, crystal-clear Context Files** and compile them into **Clover's Scientific Long-Term Memory Graph** (`science_graph.sqlite3`) to discover **domain-independent solution operators** across all 12 streams.

## 2. Non-Negotiable Rules
1. **3-Role Team Only (Never Solo):**
   - **Lead (`Copilot`):** Owns `CONTEXT.md`/`TODO.md`, stream balancing, fleet orchestration, and cross-stream operator synthesis.
   - **Engineers (`16+ Qwen4-35B-A3B-HG4` Clover Workers across `N × 4×RTX 3090`):** Each Engineer works in its **own isolated Git worktree (`wt-eng-XX`)** on disjoint leased IDs; a **Cross-Box Blind Feynman Critic** (on a *different* server) must reconstruct how the solution works from the distilled file alone *before* checking source span fidelity.
   - **Final Reviewer (`Claude Opus 5.5`):** Locks calibration standards, audits disagreements & stratified samples, and signs off on Phase-2 Cross-Stream Operators & Retrodiction Proofs.
2. **Zero Academic Noise, Maximum Clarity:**
   - Every file explains in plain, vivid language: *(1) What was the exact problem? (2) Why was everyone stuck (the real bottleneck)? (3) What solution worked? (4) How & why did it work step-by-step? (5) Concrete toy walkthrough / core equation, and (6) Verification & limits.*
3. **100% Span-Grounded (`Zero Hallucination from Model Weights`):**
   - Every mechanism claim MUST cite `[s:NNN]` spans from legally ingested open-access text (`Tier A` arXiv `.tex` / PMC OA / Unpaywall OA / public domain, or `Tier B` official Nobel/Fields/Abel/Turing lectures). Any paper lacking legal open text is logged `pending_source`, never guessed from weights.
4. **Domain-Free 7-Slot Operator Card (Labels Come LAST):**
   - Every solved file emits a domain-noun-free `operator_card` (`before_state`, `obstacle`, `transformation`, `invariant_exploited`, `cost_paid`, `preconditions`, `failure_modes`). Cross-stream operator names are assigned *only after* clustering across >=3 citation-distant streams and passing held-out Retrodiction Proof.
5. **Zero-Conflict Sharded Git Layout:**
   - Workers write ONLY leased `problems/<stream>/<id>.md`, `papers/<h1>/<h2>/<id>.md`, content-addressed `edges/<h1>/<sha256>.md`, and `queue/requests/<target_id>/<eng>.json` — never shared append-only index files.
