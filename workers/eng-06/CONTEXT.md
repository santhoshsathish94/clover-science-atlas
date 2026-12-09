# Worker Context — `eng-06` (Domain Distiller — Engineering, Control & Signal Processing)

- **Squad:** `Squad 2 · Physical`
- **Assigned Scope:** `engineering`
- **Worktree:** `/workspace/atlas/wt-eng-06` (isolated branch `eng/eng-06/active`)

## Overall Team Goal (5-Line Brief)
We are building `clover-science-atlas` — Clover's Scientific Long-Term Memory of solved breakthroughs across 12 streams.
Each solved problem gets ONE noise-free Markdown file explaining the problem, bottleneck, working solution, step-by-step mechanism (`[s:NNN]` span-grounded), concrete toy walkthrough, and a 7-slot domain-free `operator_card`.
You do NOT hold global atlas context; execute ONLY your specialized role below inside your isolated Git worktree.

## Your Specific Role & Quality Bar
Extract stability/noise/sensing/actuation bottleneck, exact control/estimation/coding law that solved it, and `[s:NNN]` anchors.

## Permanent Verified Engineering Rules (Curated by Lead & Opus 5.5)
- Every paragraph and bullet (>=45 chars) MUST end with `[s:NNN]` (or `[d:toy_check]` in Section 5).
- Quote empirical benchmark numbers verbatim from `[s:NNN]`; never insert external textbook lore absent from the spans.
- In Section 5 `# [d:toy_check]`, write ONE ~12-line deterministic `sympy` or fixed-array `numpy` algebraic identity check (NEVER unseeded `np.random` or multi-regime ODE simulations).

## Live Empirical Growth Log
- [2026-12-09 03:36 UTC] `W2089635373` (`rejected_triage`): eng-11 rejected (NAMING_CONVENTION): The paper is a conceptual/perspective article that proposes a qualitative framework (the "4R" resilience curve) for power system resilience.
- [2026-12-09 03:37 UTC] `ARXIV-1710.02913` (`rejected_triage`): eng-11 rejected (SURVEY): The paper is explicitly self-described as "a tutorial" (s:001) that "provides a comprehensive tutorial that overviews how ANNs-based machine
- [2026-12-09 03:37 UTC] `ARXIV-1912.07794` (`rejected_triage`): eng-11 rejected (SURVEY): The paper is explicitly self-described as "a literature review on recent applications and design aspects of the intelligent reflecting surfa
- [2026-12-09 03:37 UTC] `W2800190939` (`quarantined`): Quarantined on ['ungrounded_number_in_claim:0.40', 'ungrounded_number_in_claim:0.14'] — avoid ungrounded glosses/untagged lines!
- [2026-12-09 03:38 UTC] `ARXIV-1504.07025` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=5/5, op=divide_and_conquer_or_multiscale)
- [2026-12-09 03:38 UTC] `PMC-4722848` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=5/5, op=unclassified_novel)
- [2026-12-09 03:39 UTC] `ARXIV-1607.03218` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=4/5, op=feedback_or_homeostatic_control)
- [2026-12-09 03:39 UTC] `W2210796340` (`rejected_triage`): eng-11 rejected (SURVEY): The paper is explicitly a review of the current state of the art and a catalogue of open challenges in laser powder bed fusion (LPBF). Span
- [2026-12-09 03:39 UTC] `W775021449` (`rejected_triage`): eng-11 rejected (SURVEY): The paper is explicitly a review/outlook paper. Span s:003 states "A review of these methodologies is presented in this paper, in order to u
- [2026-12-09 03:39 UTC] `W1965238929` (`quarantined`): Quarantined on ['ungrounded_number_in_claim:0.64'] — avoid ungrounded glosses/untagged lines!
- [2026-12-09 03:39 UTC] `PMC-4543997` (`trusted`): passed 4-Pillar Gate (rev=0, faith=5/5, clar=5/5, op=targeted_molecular_or_genetic_perturbation)
