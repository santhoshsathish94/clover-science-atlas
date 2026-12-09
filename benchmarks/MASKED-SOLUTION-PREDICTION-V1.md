# Post-Cutoff (`2025–2026`) Masked-Solution Prediction Benchmark (`v1`)

- **Methodological Caveat (v1):** `problem_structure` was read from the record's domain-light problem slots (with title, authors, `the_trick`, and `operator_card` masked); `v2` will extract `problem_structure` strictly from pre-method introduction spans only.
- **Purpose:** Evaluates predictive utility (not retrospective explanation) on **post-cutoff `2025–2026` breakthroughs** with title, authors, solution, and operator card completely masked.
- **Input Shown:** Only `problem_structure` (`objects`, `unknown`, `constraints`, `objective`, `regime`) + `failed_attempts`.
- **Arms Compared (Paired Within-Problem, `T = 0`):** `no_atlas` (zero retrieval) vs `with_atlas` (top-5 structurally analogous *other* solved problems retrieved from PostgreSQL `problem_structures` `GIN(fts_struct)`, excluding target).

## Aggregate Results

| Metric | `no_atlas` (Scratch) | `with_atlas` (5-Slot Structural Retrieval) |
|---|---|---|
| **Post-Cutoff Problems (`2025–2026`)** | `30` | `30` |
| **Exact Top-1 Operator Prediction** | `8/30 (26.7%)` | **`16/30 (53.3%)`** |
| **Top-3 Operator Recall** | `21/30 (70.0%)` | **`23/30 (76.7%)`** |
| **Blind Order-Randomized Mechanism Score (`0–5`)** | `2.93 / 5.0` | **`2.9 / 5.0`** |

## Per-Paper Audit Trail

| Post-Cutoff Paper | Ground-Truth Operator | `no_atlas` Top-1 | `with_atlas` Top-1 | `no_atlas` Mech | `with_atlas` Mech |
|---|---|---|---|---:|---:|
| `ARXIV-2501.07018` (2026, `mathematics`) | `convex_or_lagrangian_duality` | `fixed_point_or_contraction` (miss) | `convex_or_lagrangian_duality` (HIT) | 3/5 | 4/5 |
| `ARXIV-2502.16800` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `game_theoretic_or_mechanism_design` (HIT) | `game_theoretic_or_mechanism_design` (HIT) | 2/5 | 1/5 |
| `ARXIV-2502.18984` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `feedback_or_homeostatic_control` (miss) | `game_theoretic_or_mechanism_design` (HIT) | 4/5 | 3/5 |
| `ARXIV-2503.07511` (2026, `engineering`) | `residual_or_identity_reparameterization` | `problem_reduction_or_unified_interface` (miss) | `sparse_or_low_rank_projection` (miss) | 5/5 | 4/5 |
| `ARXIV-2503.08548` (2026, `engineering`) | `dimensional_lifting` | `problem_reduction_or_unified_interface` (miss) | `problem_reduction_or_unified_interface` (miss) | 4/5 | 3/5 |
| `ARXIV-2503.13323` (2026, `mathematics`) | `causal_identification_or_iv` | `problem_reduction_or_unified_interface` (miss) | `causal_identification_or_iv` (HIT) | 5/5 | 4/5 |
| `ARXIV-2503.17387` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `fixed_point_or_contraction` (miss) | `problem_reduction_or_unified_interface` (miss) | 1/5 | 2/5 |
| `ARXIV-2505.09684` (2026, `physics`) | `error_correction_or_channel_polarization` | `error_correction_or_channel_polarization` (HIT) | `error_correction_or_channel_polarization` (HIT) | 2/5 | 2/5 |
| `ARXIV-2505.21357` (2026, `earth-climate`) | `divide_and_conquer_or_multiscale` | `divide_and_conquer_or_multiscale` (HIT) | `divide_and_conquer_or_multiscale` (HIT) | 2/5 | 2/5 |
| `ARXIV-2505.23716` (2025, `computer-science`) | `amortized_neural_inference` | `amortized_neural_inference` (HIT) | `amortized_neural_inference` (HIT) | 0/5 | 0/5 |
| `ARXIV-2506.04493` (2025, `chemistry`) | `feedback_or_homeostatic_control` | `catalytic_or_intermediate_relay` (miss) | `catalytic_or_intermediate_relay` (miss) | 5/5 | 4/5 |
| `ARXIV-2506.07044` (2026, `computer-science`) | `divide_and_conquer_or_multiscale` | `problem_reduction_or_unified_interface` (miss) | `problem_reduction_or_unified_interface` (miss) | 3/5 | 3/5 |
| `ARXIV-2506.12448` (2025, `chemistry`) | `variational_or_energy_minimization` | `variational_or_energy_minimization` (HIT) | `variational_or_energy_minimization` (HIT) | 2/5 | 2/5 |
| `ARXIV-2507.17294` (2026, `engineering`) | `divide_and_conquer_or_multiscale` | `problem_reduction_or_unified_interface` (miss) | `problem_reduction_or_unified_interface` (miss) | 3/5 | 5/5 |
| `ARXIV-2508.10724` (2025, `engineering`) | `game_theoretic_or_mechanism_design` | `game_theoretic_or_mechanism_design` (HIT) | `game_theoretic_or_mechanism_design` (HIT) | 4/5 | 3/5 |
| `ARXIV-2508.18269` (2026, `engineering`) | `divide_and_conquer_or_multiscale` | `problem_reduction_or_unified_interface` (miss) | `problem_reduction_or_unified_interface` (miss) | 4/5 | 4/5 |
| `ARXIV-2510.18414` (2025, `mathematics`) | `divide_and_conquer_or_multiscale` | `spectral_or_eigen_relaxation` (miss) | `spectral_or_eigen_relaxation` (miss) | 2/5 | 1/5 |
| `ARXIV-2510.20606` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `change_of_representation` (miss) | `game_theoretic_or_mechanism_design` (HIT) | 5/5 | 4/5 |
| `ARXIV-2510.25513` (2025, `engineering`) | `convex_or_lagrangian_duality` | `variational_or_energy_minimization` (miss) | `variational_or_energy_minimization` (miss) | 1/5 | 2/5 |
| `ARXIV-2511.11157` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `game_theoretic_or_mechanism_design` (HIT) | `game_theoretic_or_mechanism_design` (HIT) | 3/5 | 1/5 |
| `ARXIV-2511.14593` (2026, `physics`) | `interferometric_differential_sensing` | `precision_instrumentation_or_calibration` (miss) | `precision_instrumentation_or_calibration` (miss) | 4/5 | 2/5 |
| `ARXIV-2511.19398` (2025, `computer-science`) | `probabilistic_method_or_concentration` | `spectral_or_eigen_relaxation` (miss) | `probabilistic_method_or_concentration` (HIT) | 1/5 | 4/5 |
| `ARXIV-2511.19828` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `variational_or_energy_minimization` (miss) | `game_theoretic_or_mechanism_design` (HIT) | 3/5 | 5/5 |
| `ARXIV-2512.06624` (2025, `chemistry`) | `divide_and_conquer_or_multiscale` | `renormalization_or_coarse_graining` (miss) | `renormalization_or_coarse_graining` (miss) | 4/5 | 4/5 |
| `ARXIV-2512.19405` (2025, `economics`) | `game_theoretic_or_mechanism_design` | `convex_or_lagrangian_duality` (miss) | `game_theoretic_or_mechanism_design` (HIT) | 4/5 | 3/5 |
| `ARXIV-2601.14559` (2026, `physics`) | `orthogonalization_or_nuisance_cancellation` | `partialling_out` (miss) | `problem_reduction_or_unified_interface` (miss) | 4/5 | 5/5 |
| `ARXIV-2602.05083` (2026, `earth-climate`) | `probabilistic_method_or_concentration` | `density_increment` (miss) | `divide_and_conquer_or_multiscale` (miss) | 4/5 | 5/5 |
| `ARXIV-2602.09490` (2026, `economics`) | `game_theoretic_or_mechanism_design` | `game_theoretic_or_mechanism_design` (HIT) | `game_theoretic_or_mechanism_design` (HIT) | 2/5 | 2/5 |
| `ARXIV-2602.12224` (2026, `economics`) | `game_theoretic_or_mechanism_design` | `equivariant_message_passing` (miss) | `game_theoretic_or_mechanism_design` (HIT) | 2/5 | 3/5 |
| `ARXIV-2603.02594` (2026, `computer-science`) | `probabilistic_method_or_concentration` | `spectral_or_eigen_relaxation` (miss) | `sparse_or_low_rank_projection` (miss) | 0/5 | 0/5 |
