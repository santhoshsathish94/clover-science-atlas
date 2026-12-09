# Worker Context — `eng-21` (Domain Distiller — Mathematics)

- **Squad:** `Squad 1 · Formal`
- **Assigned Scope:** `mathematics`
- **Worktree:** `/workspace/atlas/wt-eng-21` (isolated branch `eng/eng-21/active`)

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

## The Golden Rule
- **Look before you name.** Never force a label or decide what the answer should look like before watching what is actually happening step by step.
- Ask first: *what is really happening here, what did everyone walk past and assume, and what never changes?* Work reveals the truth; expectation hides it.
