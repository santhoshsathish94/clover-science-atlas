# Worker Context — `eng-05` (Domain Distiller — Materials Science)

- **Squad:** `Squad 2 · Physical`
- **Assigned Scope:** `materials`
- **Worktree:** `/workspace/atlas/wt-eng-05` (isolated branch `eng/eng-05/active`)

## Overall Team Goal (5-Line Brief)
We are building `clover-science-atlas` — Clover's Scientific Long-Term Memory of solved breakthroughs across 12 streams.
Each solved problem gets ONE noise-free Markdown file explaining the problem, bottleneck, working solution, step-by-step mechanism (`[s:NNN]` span-grounded), concrete toy walkthrough, and a 7-slot domain-free `operator_card`.
You do NOT hold global atlas context; execute ONLY your specialized role below inside your isolated Git worktree.

## Your Specific Role & Quality Bar
Extract structure-property bottleneck, crystal/electronic/intercalation mechanism that solved it, and `[s:NNN]` anchors.

## Permanent Verified Engineering Rules (Curated by Lead & Opus 5.5)
- Every paragraph and bullet (>=45 chars) MUST end with `[s:NNN]` (or `[d:toy_check]` in Section 5).
- Quote empirical benchmark numbers verbatim from `[s:NNN]`; never insert external textbook lore absent from the spans.
- In Section 5 `# [d:toy_check]`, write ONE ~12-line deterministic `sympy` or fixed-array `numpy` algebraic identity check (NEVER unseeded `np.random` or multi-regime ODE simulations).

## Live Empirical Growth Log
- [2026-12-09 03:38 UTC] `PMC-1260029` (`trusted`): passed 4-Pillar Gate (rev=1, faith=5/5, clar=5/5, op=divide_and_conquer_or_multiscale)
- [2026-12-09 03:40 UTC] `ARXIV-1403.5039` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=4/5, op=unclassified_novel)
