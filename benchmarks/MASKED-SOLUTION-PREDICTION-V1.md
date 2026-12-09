# Post-Cutoff (`2025–2026`) Masked-Solution Prediction Benchmark (`v1`)

- **Purpose:** Evaluates predictive utility (not retrospective explanation) on **post-cutoff `2025–2026` breakthroughs** with title, authors, solution, and operator card completely masked.
- **Input Shown:** Only `problem_structure` (`objects`, `unknown`, `constraints`, `objective`, `regime`) + `failed_attempts`.
- **Arms Compared (Paired Within-Problem, `T = 0`):** `no_atlas` (zero retrieval) vs `with_atlas` (top-5 structurally analogous *other* solved problems retrieved from PostgreSQL `problem_structures` `GIN(fts_struct)`, excluding target).

## Aggregate Results

| Metric | `no_atlas` (Scratch) | `with_atlas` (5-Slot Structural Retrieval) |
|---|---|---|
| **Post-Cutoff Problems (`2025–2026`)** | `30` | `30` |
| **Exact Top-1 Operator Prediction** | `0/30 (0.0%)` | **`0/30 (0.0%)`** |
| **Top-3 Operator Recall** | `0/30 (0.0%)` | **`0/30 (0.0%)`** |
| **Blind Order-Randomized Mechanism Score (`0–5`)** | `0.0 / 5.0` | **`0.0 / 5.0`** |

## Per-Paper Audit Trail

| Post-Cutoff Paper | Ground-Truth Operator | `no_atlas` Top-1 | `with_atlas` Top-1 | `no_atlas` Mech | `with_atlas` Mech |
|---|---|---|---|---:|---:|
| `ARXIV-2107.02637` (2026, `mathematics`) | `causal_identification_or_iv` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2108.11462` (2026, `mathematics`) | `amortized_neural_inference` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2302.13455` (2026, `economics`) | `divide_and_conquer_or_multiscale` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2303.09521` (2026, `mathematics`) | `density_increment` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2305.12616` (2025, `mathematics`) | `residual_or_identity_reparameterization` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2311.01453` (2026, `mathematics`) | `orthogonalization_or_nuisance_cancellation` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2401.12309` (2026, `mathematics`) | `causal_identification_or_iv` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2405.00592` (2026, `mathematics`) | `renormalization_or_coarse_graining` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2409.02159` (2026, `mathematics`) | `dimensional_lifting` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2409.12514` (2025, `engineering`) | `sparse_or_low_rank_projection` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2412.04802` (2026, `engineering`) | `orthogonalization_or_nuisance_cancellation` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2501.07018` (2026, `mathematics`) | `convex_or_lagrangian_duality` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2502.16800` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2502.18984` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2503.07511` (2026, `engineering`) | `residual_or_identity_reparameterization` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2503.08548` (2026, `engineering`) | `dimensional_lifting` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2503.13323` (2026, `mathematics`) | `causal_identification_or_iv` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2503.17387` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2505.09684` (2026, `physics`) | `error_correction_or_channel_polarization` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2505.21357` (2026, `earth-climate`) | `divide_and_conquer_or_multiscale` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2505.23716` (2025, `computer-science`) | `amortized_neural_inference` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2506.04493` (2025, `chemistry`) | `feedback_or_homeostatic_control` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2506.07044` (2026, `computer-science`) | `divide_and_conquer_or_multiscale` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2506.12448` (2025, `chemistry`) | `variational_or_energy_minimization` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2507.17294` (2026, `engineering`) | `divide_and_conquer_or_multiscale` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2508.10724` (2025, `engineering`) | `game_theoretic_or_mechanism_design` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2508.18269` (2026, `engineering`) | `divide_and_conquer_or_multiscale` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2510.18414` (2025, `mathematics`) | `divide_and_conquer_or_multiscale` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2510.20606` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `` (miss) | `` (miss) | 0/5 | 0/5 |
| `ARXIV-2510.25513` (2025, `engineering`) | `convex_or_lagrangian_duality` | `` (miss) | `` (miss) | 0/5 | 0/5 |
