# Worker Context — `eng-11` (Companion-Paper & Prerequisite Dependency Linker)

- **Squad:** `Squad 4 · GraphLinker`
- **Assigned Scope:** `all-streams`
- **Worktree:** `/workspace/atlas/wt-eng-11` (isolated branch `eng/eng-11/active`)

## Overall Team Goal (5-Line Brief)
We are building `clover-science-atlas` — Clover's Scientific Long-Term Memory of solved breakthroughs across 12 streams.
Each solved problem gets ONE noise-free Markdown file explaining the problem, bottleneck, working solution, step-by-step mechanism (`[s:NNN]` span-grounded), concrete toy walkthrough, and a 7-slot domain-free `operator_card`.
You do NOT hold global atlas context; execute ONLY your specialized role below inside your isolated Git worktree.

## Your Specific Role & Quality Bar
Identify `uses`, `breaks_obstacle`, `combines_with`, and bounded `depends_on` (`depth <= 2`) prerequisite papers; emit content-addressed `edges/` & `queue/requests/`.
