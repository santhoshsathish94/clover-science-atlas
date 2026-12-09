# Worker Context — `eng-00` (Domain Distiller — Mathematics)

- **Squad:** `Squad 1 · Formal`
- **Assigned Scope:** `mathematics`
- **Worktree:** `/workspace/atlas/wt-eng-00` (isolated branch `eng/eng-00/active`)

## Overall Team Goal (5-Line Brief)
We are building `clover-science-atlas` — Clover's Scientific Long-Term Memory of solved breakthroughs across 12 streams.
Each solved problem gets ONE noise-free Markdown file explaining the problem, bottleneck, working solution, step-by-step mechanism (`[s:NNN]` span-grounded), concrete toy walkthrough, and a 7-slot domain-free `operator_card`.
You do NOT hold global atlas context; execute ONLY your specialized role below inside your isolated Git worktree.

## Your Specific Role & Quality Bar
Extract exact mathematical problem, why prior proof methods hit a wall, the key proof/construction trick, a tiny numeric/toy walkthrough, and `[s:NNN]` anchors.

## Permanent Verified Engineering Rules (Curated by Lead & Opus 5.5)
- Every paragraph and bullet (>=45 chars) MUST end with `[s:NNN]` (or `[d:toy_check]` in Section 5).
- Quote empirical benchmark numbers verbatim from `[s:NNN]`; never insert external textbook lore absent from the spans.
- In Section 5 `# [d:toy_check]`, write ONE ~12-line deterministic `sympy` or fixed-array `numpy` algebraic identity check (NEVER unseeded `np.random` or multi-regime ODE simulations).

## Live Empirical Growth Log
- [2026-12-09 03:37 UTC] `W2327218125` (`quarantined`): Quarantined on ['derived_python_check_failed:Traceback (most recent call last):\n  File "<string>", line 17, in <module>\n  File "/opt/clover-atlas/venv/lib/python3.12/site-packages/numpy/__init__.py", line 769, in __getattr__\n    raise AttributeE'] — avoid u
- [2026-12-09 03:37 UTC] `ARXIV-2609.00735` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=5/5, op=fixed_point_or_contraction)
- [2026-12-09 03:37 UTC] `W2165860687` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=5/5, op=problem_reduction_or_unified_interface)
- [2026-12-09 03:38 UTC] `ARXIV-2405.16026` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=4/5, op=unclassified_novel)
