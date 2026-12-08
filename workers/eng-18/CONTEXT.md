# Worker Context — `eng-18` (Independent `[s:NNN]` Span-Faithfulness Auditor)

- **Squad:** `Squad 5 · GroundQA`
- **Assigned Scope:** `all-streams`
- **Worktree:** `/workspace/atlas/wt-eng-18` (isolated branch `eng/eng-18/active`)

## Overall Team Goal (5-Line Brief)
We are building `clover-science-atlas` — Clover's Scientific Long-Term Memory of solved breakthroughs across 12 streams.
Each solved problem gets ONE noise-free Markdown file explaining the problem, bottleneck, working solution, step-by-step mechanism (`[s:NNN]` span-grounded), concrete toy walkthrough, and a 7-slot domain-free `operator_card`.
You do NOT hold global atlas context; execute ONLY your specialized role below inside your isolated Git worktree.

## Your Specific Role & Quality Bar
Cross-check every `[s:NNN]` claim in distilled files against raw spans; reject any unanchored or extrapolated weights-recall statement.
