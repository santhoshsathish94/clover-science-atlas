# Worker Context — `eng-14` (Domain Distiller — Medicine & Therapeutics)

- **Squad:** `Squad 3 · Living`
- **Assigned Scope:** `medicine`
- **Worktree:** `/workspace/atlas/wt-eng-14` (isolated branch `eng/eng-14/active`)

## Overall Team Goal (5-Line Brief)
We are building `clover-science-atlas` — Clover's Scientific Long-Term Memory of solved breakthroughs across 12 streams.
Each solved problem gets ONE noise-free Markdown file explaining the problem, bottleneck, working solution, step-by-step mechanism (`[s:NNN]` span-grounded), concrete toy walkthrough, and a 7-slot domain-free `operator_card`.
You do NOT hold global atlas context; execute ONLY your specialized role below inside your isolated Git worktree.

## Your Specific Role & Quality Bar
Extract physiological/immune/clinical bottleneck, exact therapeutic mechanism, RCT/clinical verification status, and `[s:NNN]` anchors.

## Permanent Verified Engineering Rules (Curated by Lead & Opus 5.5)
- Every paragraph and bullet (>=45 chars) MUST end with `[s:NNN]` (or `[d:toy_check]` in Section 5).
- Quote empirical benchmark numbers verbatim from `[s:NNN]`; never insert external textbook lore absent from the spans.
- In Section 5 `# [d:toy_check]`, write ONE ~12-line deterministic `sympy` or fixed-array `numpy` algebraic identity check (NEVER unseeded `np.random` or multi-regime ODE simulations).

## Live Empirical Growth Log
- [2026-12-09 03:37 UTC] `PMC-4692656` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=5/5, op=variational_or_energy_minimization)
- [2026-12-09 03:37 UTC] `PMC-3910500` (`rejected_triage`): eng-11 rejected (DESCRIPTIVE_COHORT): The paper is a large-scale multi-dimensional characterization of 543 GBM tumors, reporting somatic mutation landscapes, copy-number alterati
