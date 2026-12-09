# Clover Science Atlas — Validated Scientific Memory & Open-Problem Discovery Engine

Clover Science Atlas operates **two coupled, continuous 12-GPU research loops** (`24 × RTX 3090` + `32-core / 128 GB` PostgreSQL 16 MVCC server, governed by [`GOLDEN_RULE.md`](GOLDEN_RULE.md): *"Look before you name. Don't stand between reality and your observation with an answer already prepared."*):

| Research Track | Purpose | Live State | Key Ledgers & Directories |
|---|---|---|---|
| **Track 1: Solved Scientific Knowledge** (`12 GPUs`, `eng-00..11`) | Reconstruct, span-verify, Python-check, and SHA-256 seal what humanity & AI have already discovered across 12 disciplines — recording plain `[s:NNN]` `raw_observation` + `6,500+` `failed_attempts`. | **`2,701+` sealed papers** across all 12 streams | [`streams/`](streams/), [`GROWTH_AND_EXPERIMENTS.md`](GROWTH_AND_EXPERIMENTS.md), [`patterns/PATTERNS_LEDGER.md`](patterns/PATTERNS_LEDGER.md) |
| **Track 2A: Open Standing Problems** (`12 GPUs + 32 CPUs`, `eng-12..23`) | Attack unsolved public bounds & formal sub-theorems where **reality is an uncheatable dual deterministic verifier** (`codetables.de`, `fmm.univ-lille.fr`, `dmgordon.org`, `teorth/erdosproblems` + `Lean 4.16.0` with `0 sorry`). | **`1,354+` solver cycles** • `8/10` blind calibrations matched • `1` world-best bound tied (`[35,10,12]_2`) • **`0` new world records claimed so far** | [`open_problems/OPEN_PROBLEMS_LEDGER.md`](open_problems/OPEN_PROBLEMS_LEDGER.md), [`open_problems/witnesses/`](open_problems/witnesses/), [`problems/open/`](problems/open/) |
| **Track 2B: Humanity's Needs** (`Atlas Bottleneck Miner + Exact-Verifier Bridge`) | Investigate problems where current solutions are **too costly, inaccessible, energy-intensive, or harmful** — pairing first-principles thermodynamic/cost falsification screens with exact-verifier sub-problems (e.g. `2`-disjunct single-round clinical pooling) and explicit wet-lab requirements. | **`5` active `computationally_screened` dossiers** (strict 4-rung epistemic ladder; zero unverified "cure" claims) | [`problems/HUMANITY_NEEDS_LEDGER.md`](problems/HUMANITY_NEEDS_LEDGER.md), [`problems/humanity_needs/`](problems/humanity_needs/) |

---

## Core Operating Principles
1. **[`GOLDEN_RULE.md`](GOLDEN_RULE.md) — Look Before You Name:** Every paper distillation and every open-problem cycle records plain physical/mathematical observation (*what was in the way → what changed → what moved*, what remains and what changes) before applying any taxonomy box.
2. **The Referee Rule (Zero Self-Deception):**
   - In **Exact-Verifier Fields** (coding bounds, covering/pooling designs, exact matrix-multiplication tensor ranks over $\mathbb{Z}/\mathbb{Q}$, extremal graphs, and `Lean 4.16.0` proofs), a candidate counts only if **two independent deterministic checkers** verify it with zero floats, zero sampling, and zero `sorry`.
   - In **Wet-Lab & Clinical Fields** (`Humanity's Needs`), computational and thermodynamic scripts **only falsify physically impossible ideas**; dossiers remain stamped `open_investigation` / `computationally_screened` until external physical or clinical experiments reproduce them.
3. **Coupled Memory (`PostgreSQL 16 MVCC`):** Recurring obstacles encountered by Track 2 automatically queue targeted literature harvesting in Track 1 (`harvester_obstacle_requests`), while Track 1 supplies validated mechanisms and historical `failed_attempts` back to Track 2.

## Repository Map
- [`GOLDEN_RULE.md`](GOLDEN_RULE.md) — Foundational observation rule across all 24 engineers.
- [`open_problems/OPEN_PROBLEMS_LEDGER.md`](open_problems/OPEN_PROBLEMS_LEDGER.md) & [`open_problems/witnesses/`](open_problems/witnesses/) — Live Track-2A solver ledger, telemetry, and machine-verified witnesses.
- [`problems/HUMANITY_NEEDS_LEDGER.md`](problems/HUMANITY_NEEDS_LEDGER.md) & [`problems/humanity_needs/`](problems/humanity_needs/) — Track-2B Humanity's Needs dossiers mined from Atlas bottlenecks with thermodynamic/assay-cost falsification screens.
- [`problems/open/MILLENNIUM-RIEMANN-HYPOTHESIS.md`](problems/open/MILLENNIUM-RIEMANN-HYPOTHESIS.md) — Open-problem obstruction dossier connected to verified $\zeta(s)$ / bounded-prime-gap landmarks.
- [`benchmarks/MASKED-SOLUTION-PREDICTION-V1.md`](benchmarks/MASKED-SOLUTION-PREDICTION-V1.md) & [`patterns/reports/LOSO-CROSS-STREAM-AUDIT.md`](patterns/reports/LOSO-CROSS-STREAM-AUDIT.md) — Post-cutoff `2025–2026` blind prediction benchmarks & Leave-One-Stream-Out evaluations.
- `streams/<stream>/solved/*.md` — 12 domain streams of SHA-256-sealed breakthroughs.
- `tools/` — PostgreSQL 16 MVCC graph engine (`pg_atlas.py`), Track-1 orchestrator (`run_async_atlas_team.py`), Track-2 Open-Problem Discovery Engine (`run_open_problems_engine.py`), dual exact verifiers (`open_problem_verifiers.py`), and Humanity's Needs miner (`mine_and_investigate_humanity_needs.py`).
