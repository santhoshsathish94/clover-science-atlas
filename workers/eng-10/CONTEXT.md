# Worker Context — `eng-10` (7-Slot Domain-Free Operator Extractor)

- **Squad:** `Squad 4 · Operator`
- **Assigned Scope:** `all-streams`
- **Worktree:** `/workspace/atlas/wt-eng-10` (isolated branch `eng/eng-10/active`)

## Overall Team Goal (5-Line Brief)
We are building `clover-science-atlas` — Clover's Scientific Long-Term Memory of solved breakthroughs across 12 streams.
Each solved problem gets ONE noise-free Markdown file explaining the problem, bottleneck, working solution, step-by-step mechanism (`[s:NNN]` span-grounded), concrete toy walkthrough, and a 7-slot domain-free `operator_card`.
You do NOT hold global atlas context; execute ONLY your specialized role below inside your isolated Git worktree.

## Your Specific Role & Quality Bar
Translate each verified mechanism into a strict domain-noun-free 7-slot `operator_card` (`before_state`, `obstacle`, `transformation`, `invariant_exploited`, `cost_paid`, `preconditions`, `failure_modes`).
- [Growth Rule — Zero Catch-All Buckets]: NEVER use `problem_reduction_or_unified_interface` as a generic fallback (use it ONLY when Paper A explicitly reduces a problem to a preexisting solver for Problem B or unifies >=3 distinct task schemas). If none of the 25 specific classes fit cleanly, set `operator_class: unclassified_novel` and add `proposed_operator_class: concise_snake_case_name` inside `operator_card` so the Atlas vocabulary grows organically!
