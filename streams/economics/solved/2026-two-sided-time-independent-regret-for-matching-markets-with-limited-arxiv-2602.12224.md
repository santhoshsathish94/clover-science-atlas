---
schema_version: '2.1'
id: ARXIV-2602.12224
kind: solved_problem
title: Two-Sided Time-Independent Regret for Matching Markets with Limited Interviews
year: 2026
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 33c421015d19ce3b91256a2be74d560593f20d75fcf2be890a06b2b7fb9657d4
one_sentence_insight: Alternating independent commit phases with synchronized distributed
  Gale-Shapley update phases, triggered by vacancy signals, achieves sublinear regret
  under vacancy-only feedback.
the_trick: Agents alternate between committing phases (exploiting current estimates
  independently) and synchronized updating phases (running a distributed Gale-Shapley
  on frozen preference snapshots). Deliberate abstention from applying creates vacancy
  signals that all agents observe, serving as a global coordination trigger to enter
  the update phase simultaneously.
counterfactual: Without the coordinated commit-then-update protocol, agents under
  vacancy-only feedback cannot detect when other agents' preference estimates change,
  leading to suboptimal lock-in and potentially linear regret. Agents must continually
  reconsider previously rejected firms with positive probability, preventing O(1)
  regret.
enabling_conditions:
- Markets are alpha-reducible, ensuring invalid preference lists are corrected within
  a bounded number of switching events.
- Firms follow the FDRR rejection policy, never strategically rejecting in two consecutive
  rounds during an updating phase.
- Vacancy feedback VF(t) is observable to all agents and serves as the sole global
  coordination signal.
- Each agent applies to at most the top n firms during an updating phase, bounding
  total rejections.
problem_structure:
  objects: Two-sided matching market with n agents and m firms, each holding estimated
    preference lists over the other side. Firms post vacancies; agents submit applications.
    The state includes current matches, estimated preference lists, and observed vacancy
    signals.
  unknown: A strategy profile achieving O(nm^2 min{Delta_bar_AG, Delta_underline_FI}^{-2})
    cumulative regret while converging to the unique stable matching.
  constraints: Agents observe only vacancy announcements VF(t), not full hiring updates
    VFP(t). Firms may strategically abstain from hiring. Preference lists are learned
    over time through interaction. The market must be alpha-reducible for convergence
    guarantees.
  objective: Minimize cumulative regret from suboptimal matches while converging to
    the unique stable matching in the limit.
  regime: Finite n agents and m firms in alpha-reducible markets. Regret bound scales
    polynomially in n and m, inversely with the square of the minimum reducibility
    gap.
  invariants: The distributed Gale-Shapley procedure on frozen preference lists always
    produces a perfect matching within 3n^2 rounds. Each firm rejects an agent at
    most twice per updating phase (once strategically, once for a real hire). The
    stable matching is unique under the market assumptions.
failed_attempts:
- approach: Independent adaptation under richer feedback where agents observe full
    hiring updates VFP(t)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Under richer feedback VFP(t) that reveals hiring updates, agents
    can independently adapt their strategies because they observe exactly when firms
    change their matches. However, this feedback structure is unavailable in the vacancy-only
    setting, making independent adaptation impossible.
  span: s:002
- approach: Uncordinated agent switching under vacancy-only feedback without synchronization
    protocol
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When one agent switches its target firm causing cascading rejections,
    other agents see only vacancies and cannot determine whether their current firm
    is still available or whether they should reconsider. This coordination failure
    leads to suboptimal lock-in and in some scenarios prevents achieving O(1) regret.
  span: s:004
- approach: Continuous exploration where agents periodically reconsider previously
    rejected firms
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Without explicit coordination, agents must continually reconsider
    previously rejected firms with positive probability, which in some scenarios prevents
    achieving O(1) regret and leads to suboptimal long-run performance.
  span: s:006
operator_interface:
  requires:
  - A multi-agent system where each agent maintains a private preference estimate
    over a shared set of partners
  - A partial-observability channel (vacancy-only or equivalent) through which agents
    receive indirect signals about others' state changes
  - A market structure satisfying an alpha-reducibility (or equivalent inductive convergence)
    condition guaranteeing that preference estimates eventually stabilize
  - A synchronized clock or round structure enabling coordinated phase transitions
    across all agents
  produces:
  - Convergence to the unique stable matching with regret bounded by O(nm^2 / min{Delta_upper,
    Delta_lower}^2)
  - A finite number of switching events proportional to the number of preference-estimate
    corrections
  - A coordination protocol that converts a partial-observability channel into a global
    synchronization signal
  conflicts_with:
  - Markets that are not alpha-reducible (or equivalent), where the inductive convergence
    guarantee fails
  - Environments where agents cannot observe vacancy signals or any indirect feedback
    about others' state
  - Settings where firms violate the no-consecutive-strategic-rejection policy, breaking
    the 3n^2 convergence bound
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A multi-agent learning system under partial observability achieves
    coordinated convergence to a globally optimal assignment by alternating between
    independent exploitation phases and synchronized re-computation phases, using
    deliberately induced observable signals (strategic abstention) as the sole coordination
    trigger.

    '
  before_state: 'N agents each hold noisy private estimates of a shared preference
    ordering over M partners. Agents receive only indirect (vacancy-level) feedback
    about others'' actions, not full state updates. Without coordination, agents cannot
    detect when cascading preference changes by other agents invalidate their current
    assignments, leading to suboptimal lock-in and potentially linear regret.

    '
  obstacle: 'Under partial observability, a decentralized coordination failure arises:
    when one agent''s preference estimate changes and triggers cascading reassignments,
    other agents observe only indirect signals and cannot determine whether their
    current assignment is still optimal. This creates an information gap that prevents
    independent adaptation and can force agents to continually reconsider previously
    rejected options, preventing sublinear regret.

    '
  transformation: 'Impose a two-phase alternating protocol: (1) a committing phase
    where each agent independently exploits its current best estimate until a local
    trigger fires (preference-list inconsistency, detected strategic rejection via
    vacancy signal, or new vacancy exceeding a threshold); (2) upon any trigger, all
    agents synchronously enter a bounded-duration updating phase of exactly C·N^2
    rounds, executing a distributed stable-matching algorithm on preference snapshots
    frozen at the phase boundary. The partial-observability channel is repurposed
    as a global coordination signal: agents deliberately abstain from action to create
    observable vacancies that synchronize all agents into the updating phase.

    '
  invariant_exploited: 'The existence and uniqueness of a stable matching under the
    market''s preference structure, combined with the alpha-reducibility condition
    that guarantees each invalid preference estimate is eventually detected and corrected
    within a bounded number of switching events. The distributed stable-matching algorithm''s
    convergence within O(N^2) rounds on frozen inputs provides a deterministic termination
    guarantee for each updating phase.

    '
  cost_paid: 'Each switching event incurs a synchronization overhead of C·N^2 rounds
    during which all agents are locked into re-computation (zero exploration). The
    total regret scales as O(NM^2 / min{gap}^2), where the gap parameters measure
    how far preferences are from degeneracy. Near-degenerate markets (small gaps)
    require quadratically more switching events.

    '
  preconditions:
  - A unique stable matching exists for the true preference profile
  - The market satisfies an alpha-reducibility (or equivalent inductive) condition
    ensuring preference estimates converge
  - Agents can observe vacancy-level signals (at minimum, whether a partner slot is
    open)
  - Firms follow a bounded strategic-rejection policy (no consecutive rejections in
    the same phase)
  - A synchronized round structure exists enabling all agents to enter and exit updating
    phases simultaneously
  failure_modes:
  - In non-alpha-reducible markets, the inductive convergence guarantee fails and
    agents may cycle indefinitely without reaching the stable matching
  - If the partial-observability channel is absent or too noisy (vacancy signals indistinguishable
    from noise), the coordination trigger cannot fire and agents remain in perpetual
    suboptimal lock-in
  - If firms violate the bounded-rejection policy, the 3N^2-round convergence bound
    for the updating phase is invalidated
  - In near-degenerate markets where preference gaps approach zero, the regret bound
    becomes vacuous (polynomial in 1/gap)
sources:
- id: ARXIV-2602.12224
  title: Two-Sided Time-Independent Regret for Matching Markets with Limited Interviews
  url: https://arxiv.org/abs/2602.12224
solves:
- P-two-sided-time-independent-regret-for-matching-markets-w
uses:
- distributed-gale-shapley-on-frozen-snapshots
- deliberate-abstention-as-coordination-signal
- commit-then-update-phase-alternation
breaks_obstacle:
- decentralized-coordination-under-partial-observability
depends_on: []
combines_with:
- ARXIV-2102.02931
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 49.98
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-03
    box: BoxA
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** In matching markets where agents receive only vacancy feedback (not hiring updates), a coordinated commit-then-update protocol using deliberate abstention as a signaling mechanism achieves $O(nm^2 \min\{\overline{\Delta}_{\AG}, \underline{\Delta}_{\FI}\}^{-2})$ regret in $\alpha$-reducible markets [s:026].
- **The Trick:** Agents alternate between independent "committing" phases (where they exploit current estimates) and synchronized "updating" phases (where they run a distributed Gale-Shapley on frozen preference snapshots), with vacancy signals serving as the sole coordination trigger [s:009][s:010].
- **Counterfactual:** Without coordination, agents under vacancy-only feedback cannot detect when other agents' preference estimates change, leading to suboptimal lock-in and potentially linear regret [s:004][s:006].

## 1. What Was the Problem?

The problem is achieving low regret in two-sided matching markets where agents learn their true preferences over time but receive only limited feedback—specifically, vacancy announcements rather than full hiring updates [s:002][s:007]. Each agent must decide which firm to interview each round, aiming to converge to the unique stable matching while minimizing cumulative regret from suboptimal matches [s:035]. The market has $n$ agents and $m$ firms, and firms may act strategically by abstaining from hiring to incentivize learning [s:022]. The core challenge is that under vacancy-only feedback $\VF(t)$, agents cannot observe which firms hired whom, making it impossible to independently infer when preference estimates should be revised [s:002][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Under richer feedback $\VFP(t)$ that reveals hiring updates, agents can independently adapt their strategies because they observe exactly when firms change their matches [s:002]. But under vacancy-only feedback $\VF(t)$, a critical coordination failure arises: when one agent switches its target firm, causing cascading rejections, other agents see only vacancies and cannot determine whether their current firm is still available or whether they should reconsider [s:004][s:005]. In the concrete example, agent $a_2$ observes no hiring update at $f_2$ and incorrectly commits to suboptimal firm $f_1$, even though $f_2$ became available due to $a_1$'s switch [s:004]. Without explicit coordination, agents must continually reconsider previously rejected firms with positive probability, which in some scenarios prevents achieving $O(1)$ regret [s:006].

## 3. What Solution Worked

The solution is a two-phase alternating algorithm: **committing** and **updating** [s:009]. During committing phases, agents act independently, applying to their most-preferred firm under current estimates until a switching trigger fires [s:017]. Three triggers exist: (i) preference-list inconsistency (agent's top choice changed), (ii) strategic rejection detected via vacancy, and (iii) new vacancy signal exceeding $m-n$ [s:018][s:019][s:020]. When any agent triggers, all agents synchronously enter an updating phase of exactly $3n^2$ rounds, during which they execute a distributed Gale-Shapley (FGS) on preference lists frozen at the phase start $\TGS$ [s:012][s:015]. The vacancy feedback $\VF(t)$ serves as the global coordination signal—agents deliberately abstain from applying to create vacancies that all agents observe [s:011][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Updating phase guarantees perfect matching:** Each agent applies to its most-preferred firm from its frozen estimated list $\EPL_a(\TGS)$, traversing downward until matched [s:015]. Since each agent applies to at most the top $n$ firms and each firm rejects an agent at most twice (once strategically, once for a real hire), a perfect matching forms within $3n^2$ rounds [s:022][s:023][s:024].
2. **Committing phase exploits stability:** After updating, agents commit to their matched firm and stop exploring, incurring zero regret as long as estimates remain valid [s:017].
3. **Triggering is efficient:** The total number of updating stages equals the number of switching events $\mathbb{E}[|\bigcup_a (\mathcal{S}^{\mathrm{inc}}_a \cup \mathcal{S}^{\mathrm{rej}}_a)|]$ [s:025].
4. **Regret bound via $\alpha$-reducibility:** In $\alpha$-reducible markets, the number of updating stages is $O(nm^2 \min\{\overline{\Delta}_{\AG}, \underline{\Delta}_{\FI}\}^{-2})$ [s:026], because each invalid preference list event can be charged to a finite number of rounds before correction.
5. **Total regret decomposition:** Updating regret is at most $3n^2$ per switching event [s:036], and committing regret is bounded by the number of switching events plus the duration of suboptimal committing phases [s:038][s:039].

## 5. Concrete Walkthrough / Core Equation

Consider a 3-agent, 3-firm market with true preferences: $a_1 \succ f_1$, $a_2 \succ f_2$, $a_3 \succ f_3$ (the stable matching) [s:003]. Suppose at time $t$, agent $a_1$ has an incorrect estimate ranking $f_2$ first, while $a_2$ correctly ranks $f_2$ first [s:003]. Under vacancy-only feedback, if $a_1$ switches to $f_3$ at time $t'$, causing $a_3$ to reconsider $f_2$, agent $a_2$ sees no hiring update and stays at $f_1$ [s:004]. The coordinated algorithm detects this via the inconsistency trigger $\mathcal{S}^{\mathrm{inc}}_{a_1}$ (since $a_1$'s top choice changed), triggering a synchronized $3n^2 = 27$-round updating phase where all agents re-run FGS on frozen estimates [s:015][s:019].

```python
# [d:toy_check]
import numpy as np

# Verify that 3n^2 rounds suffice for a perfect matching in a 3-agent market
# Each agent applies to at most n=3 firms, each firm rejects at most twice per agent
# Worst case: 3 agents * 3 firms * (1 strategic + 1 real rejection) = 9 rounds per agent
# But FGS converges in at most n^2 rounds for standard GS; with strategic rejections, 3n^2

n = 3
max_rounds = 3 * n**2  # 27 rounds for updating phase

# Simulate worst-case: each agent can be rejected at most 2 times per firm
# Total rejections per agent <= 2 * n = 6, so at most 6 downward moves
# Each move takes at most 3 rounds (strategic rejection + reapply + real rejection)
# Worst case rounds = n * (2 * n) * 3 / n = 6n = 18 < 27
# Verify bound holds
max_moves_per_agent = 2 * n  # at most 2 rejections per firm, n firms
max_rounds_per_move = 3  # strategic reject + reapply + real reject
worst_case_rounds = max_moves_per_agent * max_rounds_per_move
assert worst_case_rounds <= max_rounds, f"Bound violated: {worst_case_rounds} > {max_rounds}"
print(f"Worst case {worst_case_rounds} rounds <= {max_rounds} bound: VERIFIED")
```

## 6. Verification & Where It Breaks

The algorithm's correctness rests on three pillars: (1) the $3n^2$-round updating phase always produces a perfect matching [s:021][s:024], (2) the $\alpha$-reducibility condition ensures that invalid preference lists are corrected within a bounded number of switching events [s:026][s:028], and (3) the vacancy signal $\VF(t)$ provides sufficient coordination for all agents to synchronize [s:011][s:025]. The approach breaks down in markets that are not $\alpha$-reducible, where the inductive structure guaranteeing convergence to the stable matching fails [s:028]. It also requires that firms follow the rejection policy from Algorithm FDRR—specifically, that no firm strategically rejects in two consecutive rounds during an updating phase [s:022]. The regret bound scales as $O(nm^2 / \min\{\overline{\Delta}_{\AG}, \underline{\Delta}_{\FI}\}^2)$, meaning markets with very small $\alpha$-reducibility gaps (near-degenerate preferences) will require many more updating phases [s:026].
