# Clover Science Atlas — Canonical `SCHEMA.md` (Single Source of Truth for All 5 Squads)

Every Engineer (`eng-00 .. eng-19`), the `0B` Deterministic Verifier (`tools/verify_distillation_0b.py`), `k3`'s Git `pre-receive` hook, and Final Reviewer (`Claude Opus 5.5`) enforce **this exact contract**. Any commit violating `SCHEMA.md` is automatically rejected before reaching `main`.

---

## Contract A — Solved Breakthrough Context File (`streams/<stream>/solved/<year>-<slug>-<id>.md`)

### 1. Required YAML Frontmatter (Exact Keys & Types)
```yaml
---
id: "<CANONICAL_ID>"                  # e.g. ARXIV-2210.04860, PMC-8371605, W2741809807
kind: "solved_problem"
title: "<Exact Breakthrough Title>"
year: 2022                            # Integer publication/breakthrough year
streams: ["<primary-stream>"]         # 1+ of the 12 canonical stream slugs
solved_by: "Human"                    # "Human" | "AI+Human" | "Human+Verifier"
epistemic_status: "verified_open_source"
verification_status: "peer_proved_or_replicated" # formally_verified | peer_proved | replicated | benchmark | clinical_rct
source_tier: "A"                      # "A" (primary OA .tex/XML/PDF) | "B" (Nobel/Fields/Abel/Turing lecture)
sources:
  - id: "<CANONICAL_ID>"
    title: "<Paper Title>"
    url: "<Direct Open-Access URL>"
solves: ["P-<PROBLEM_SLUG>"]
uses: ["<mechanism-slug-1>", "<mechanism-slug-2>"]
breaks_obstacle: ["<obstacle-slug>"]
depends_on: []                        # Optional [{id: "...", reason: "..."}] -> triggers depth<=2 prerequisite fetch
combines_with: []                     # Companion papers/mechanisms required for the full working solution
operator_card:                        # DOMAIN-NOUN-FREE (no field jargon — pure structural move!)
  before_state: "<input objects, constraints, and scale hierarchy>"
  obstacle: "<exact formal barrier: combinatorial_blowup | ill_conditioning | missing_invariant | sequential_bottleneck | measurement_noise | non_identifiability>"
  transformation: "<what structure was mapped/lifted/factored into what>"
  invariant_exploited: "<symmetry, conservation law, sparsity, triangle inequality, or 0B verifier exploited>"
  cost_paid: "<tradeoff, asymptotic constant, or regime restriction paid>"
  preconditions: "<structural conditions that MUST hold for this move to work>"
  failure_modes: "<exact conditions where this move fails>"
---
```

### 2. Required 6 Plain-English Sections (Exact Headings, Zero Academic Fog, `[s:NNN]` Grounded)
1. `## 1. What Was the Problem?` — Plain, vivid statement of what could not be computed, proved, built, or cured (understandable outside the field), citing `[s:NNN]`.
2. `## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)` — The exact structural wall or hidden assumption that blocked earlier attempts, citing `[s:NNN]`.
3. `## 3. What Solution Worked` — Crisp 1–2 paragraph statement of the winning move, citing `[s:NNN]`.
4. `## 4. How & Why It Worked (Step-by-Step, Zero Noise)` — Numbered causal steps stripped of academic filler; every step MUST cite `[s:NNN]`.
5. `## 5. Concrete Walkthrough / Core Equation` — A tiny concrete walkthrough (small numbers, 3-node graph, 1 molecule, or core equation with every symbol explained in plain words), citing `[s:NNN]`.
6. `## 6. Verification & Where It Breaks` — How it was proven/replicated + exact boundary conditions where it fails, citing `[s:NNN]`.

---

## Contract B — Stage Handoff Schemas Between the 5 Specialized Squads
- **Squads 1–3 (`Domain Specialists` `eng-00..07, 12..15`):** Emit Technical Mechanism Drafts covering Sections 1–6 with strict `[s:NNN]` span citations.
- **Squad 4 (`Simplifiers & Operator/Graph Specialists` `eng-08..11`):** Convert the technical draft into Contract A (`SCHEMA.md`) plain English + 7-slot domain-free `operator_card` + `depends_on` / `combines_with` graph links.
- **Squad 5 (`Independent Blind QA & Pattern Scouts` `eng-16..19`):**
  - `eng-16..18` return strict JSON `{"clarity_score": 1..5, "reconstructed_core_move": "...", "verdict": "PASS|REVISE", "fix_needed": "..."}` from the anonymized text (score `< 4` forces revision).
  - `eng-19` emits `patterns/candidates/<slug>.md` ONLY for operators spanning **>= 3 distinct streams**.
