# Clover Science Atlas — Authoritative Distillation & Discovery Schema (`v2.1`)

Single machine-readable source of truth: [`schema.json`](./schema.json). All verifiers (`tools/verify_distillation_0b.py`, `tools/verify_trusted_gate.py`) and the graph compiler (`tools/compile_science_graph.py`) load `schema.json` directly and are locked by `tools/test_schema_sync.py`.

## 1. Two-Zone Pipeline & 4-Pillar Trusted Knowledge Graph Gate
- **Zone 1 (`staging` branch & per-engineer forks):** All 20 `Qwen4-35B` engineers collect and distill asynchronously (`distillation_status: staged`) with zero wave barriers.
- **Zone 2 (`main` branch & `science_graph.sqlite3`):** Every file must pass all **4 Pillars** (`Identity`, `Original Source`, `Findings`, `Technical Explanation`) in `tools/verify_trusted_gate.py`, which writes `gates/<id>.gate.json` sealing `(md_sha256, source_sha256)`. Any edit to the `.md` file invalidates its seal. `compile_science_graph.py` admits **only** sealed `trusted` files.

## 2. Required YAML Front-Matter (`schema_version: "2.1"`)
- `id`, `kind` (`solved_problem`), `title` (from canonical API metadata, never hand-typed), `year`, `streams`, `solved_by`
- `epistemic_status`: `proved | replicated | clinical_consensus | benchmark | theoretical | retracted`
- `distillation_status`: `staged | trusted | quarantined`
- `source_tier` (`A | B`), `license`, `source_sha256`, `sources`, `provenance` (`role`, `exec_role`, `gpu_box`, `gpu_port`)
- `one_sentence_insight` (complete sentence, `<= 35` words, never character-sliced), `the_trick`, `counterfactual`, `enabling_conditions`
- **Clover 8-Step Discovery Structures:**
  - **Step 1–2 (`problem_structure`):** `{objects, unknown, constraints, objective, regime, invariants}`
  - **Step 3 (`operator_card`):** 24-class `operator_class` + `{abstract_form, before_state, obstacle, transformation, invariant_exploited, cost_paid, preconditions, failure_modes}`
  - **Step 4 (`failed_attempts`):** `[{approach, operator_class, failure_class, why_it_failed, span}]`
  - **Step 5 (`operator_interface`):** `{requires, produces, conflicts_with}`
  - **Step 6–8 (`hypotheses` & `tests` in SQLite):** Shared labels generate `candidate_analogy` rows (never trusted `edges`) until slot-by-slot alignment, executable math/simulation testing, and prior-art/triviality checks promote them to `confirmed`.

## 3. Grounding & Executable Verification Tags in Body (`## 0.` .. `## 6.`)
- Every factual sentence from the paper MUST carry `[s:NNN]` resolving to `/mnt/nvme1/atlas-sources/items/<id>.json`.
- Constructed toy examples or algebraic checks in `## 5.` MUST carry `[d:check_id]` accompanied by an executable ````python\n# [d:check_id]\n...```` block using `numpy` or `sympy` with `assert` statements executed deterministically by `verify_trusted_gate.py`.
- Structured agent outputs MUST use **YAML literal block scalars (`|`)**, never raw JSON with unescaped LaTeX backslashes.

- Additional precision epistemic statuses: `preclinical_in_vivo`, `in_vitro_or_cellular`; additional operator classes: `catalytic_or_intermediate_relay`, `precision_instrumentation_or_calibration`.
