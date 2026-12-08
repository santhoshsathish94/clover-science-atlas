# Clover Science Atlas — Master `CONTEXT.md`

## 1. Architecture & Purpose
`clover-science-atlas` is **Clover's Scientific Long-Term Memory** and a public human-readable Atlas of solved breakthroughs across **12 streams** (`Mathematics`, `Physics`, `Chemistry`, `Biology & Genetics`, `Medicine`, `Computer Science`, `AI-Solved Science`, `Materials`, `Engineering`, `Neuroscience`, `Earth & Climate`, and `Economics`).

- **Central Origin Hub (`k3` Bare-Metal `7950X3D`, `124 GiB` RAM, `3.4 TB` Dual-NVMe):** Hosts authoritative bare Git repo `/srv/atlas/git/clover-science-atlas.git`, OpenAlex/arXiv/PMC/Lecture harvester (`/mnt/nvme1/atlas-sources/`), SQLite lease & depth<=2 dependency queue, `0B` span-grounding verifier, and deterministic `science_graph.sqlite3` compiler (`FTS5` + `RRF` + typed `SOLVES / USES / BREAKS_OBSTACLE / DEPENDS_ON / COMBINES_WITH / SHARES_OPERATOR_WITH` edges).
- **Distributed Engineer Fleet (`N × 4×RTX 3090`, `16+` Independent `Qwen4-35B-A3B-HG4` Clover Workers):** Each GPU worker runs in its own isolated local Git worktree (`wt-eng-XX`) with Cross-Box Blind Feynman Reconstruction QA before pushing clean branches to `k3`.
- **Final Reviewer (`Claude Opus 5.5`) & Lead (`Copilot`):** Govern calibration, stratified QA, and Phase-2 Cross-Stream Operator Discovery + Post-2020 Retrodiction Proof.

## 2. Live Global Paper Census (OpenAlex Verified `2026-12-08`)
- Total indexed humanity works: `300,078,741`
- Legally open-access non-retracted works: `117,148,299`
- Core impact OA (`>50` citations): `5,620,508` | Major OA (`>250` citations): `653,844` | Monumental OA (`>1,000` citations): `64,961`
- Selection uses **within-stream field-normalized percentile + Prizes/Solved-Benchmarks + 2022–2026 velocity** to eliminate the 13x raw citation inflation between Biomedical (`956K`) and Mathematics/Chemistry (`81K`).
