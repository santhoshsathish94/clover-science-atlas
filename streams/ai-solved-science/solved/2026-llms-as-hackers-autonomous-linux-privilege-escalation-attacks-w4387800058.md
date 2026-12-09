---
schema_version: '2.1'
id: W4387800058
kind: solved_problem
title: 'LLMs as Hackers: Autonomous Linux Privilege Escalation Attacks'
year: 2026
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 3f3f1a15a3b45684d0e81820e3336f348a13e7f1167e38b3abd2862866f8583d
raw_observation:
  what_was_getting_in_the_way: No established methodology, checklist, or benchmark existed for Linux privilege
    escalation, unlike web security where OWASP provides de-facto standards [s:006]. Existing automated
    exploitation tools like Metasploit's autopwn_db were deprecated in 2011 because they were unmaintained
    and caused damage to systems [s:007].
  what_changed: The authors built HackingBuddyGPT, a single-control-loop LLM agent that connects via SSH
    to purpose-built vulnerable VMs, and compared its autonomous performance against a 7-year-experienced
    human pen-tester and traditional tools on a custom 12-VM benchmark with exactly one vulnerability
    per machine [s:011][s:014][s:020].
  what_moved: The human baseline solved 9 of 12 tasks (75%), traditional tools solved at most 2 (16% for
    traitor, 8% for pwncat-cs), and the LLM agent's performance was systematically evaluated across context
    strategies, model sizes, and guidance mechanisms [s:013].
one_sentence_insight: A single LLM control loop with a compact rolling "worldview" state summary can autonomously
  perform Linux privilege escalation at a level comparable to experienced human testers.
the_trick: Replace the full command history with a rolling LLM-generated "worldview" state summary that
  incorporates the latest command results, reducing token consumption over long benchmark runs while compensating
  for small context windows [s:019]. This lets the agent maintain coherent multi-step attack plans without
  exceeding context limits, enabling it to operate autonomously without human-in-the-loop correction [s:018].
counterfactual: Without the custom single-vulnerability-per-machine benchmark, contamination from existing
  CTF walkthroughs in training data would make results unreliable, and multi-vulnerability machines would
  prevent per-vulnerability-class efficacy measurement [s:011][s:021]. Without the worldview compression
  mechanism, the agent would exhaust its context window on long attack sequences, degrading performance
  especially on smaller-context models.
enabling_conditions:
- Custom contamination-free benchmark of 12 single-vulnerability Debian VMs built from scratch with Ansible
  to prevent training data leakage [s:011][s:012]
- Single-control-loop agent architecture connecting via SSH to target VMs and querying LLMs through OpenAI-compatible
  HTTP APIs [s:014]
- Rolling worldview state compression mechanism to manage context window constraints over long attack
  sequences [s:018][s:019]
- Graduated guidance mechanism (no hints, high-level hints, enumeration-tool-derived hints) to measure
  guidance impact [s:017]
- Multiple LLM tiers tested (GPT-4-Turbo, GPT-3.5-Turbo, Llama3-70b, Llama3-8b) to map capability boundaries
  [s:016]
problem_structure:
  objects: A set of 12 Linux virtual machines, each containing exactly one vulnerability from a defined
    class (SUID exploitation, sudo misconfiguration, Docker escalation, password reuse, weak passwords,
    SSH keys, cron-based flaws, etc.), and an LLM agent that observes system state via SSH and issues
    commands.
  unknown: The mapping from vulnerability class to successful privilege escalation path, and the conditions
    under which an LLM agent can discover and exploit that mapping autonomously.
  constraints: Each VM has exactly one vulnerability to isolate per-class efficacy; no pre-existing walkthroughs
    may exist in training data; the agent operates without human correction; context window size is bounded
    (4k–128k tokens); time budget per task is constrained.
  objective: Maximize the fraction of 12 VMs where the agent achieves root-level privilege escalation,
    compared against human and traditional-tool baselines, while measuring the marginal value of context
    strategies and guidance mechanisms.
  regime: Small-sample regime (12 tasks) with discrete binary outcomes per task; single-vulnerability
    machines represent a simplified but controlled subset of real-world multi-vulnerability attack surfaces.
  invariants: Each VM contains exactly one vulnerability; the vulnerability class is fixed per machine;
    the agent's observation-action loop is the sole interaction channel; success is binary (root or not
    root).
failed_attempts:
- approach: Wintermute (single GPT-3.5 control loop)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Wintermute used a single GPT-3.5 control loop but lacked any explicit task planner, meaning
    it had no structured way to decompose the privilege escalation problem into subtasks or track progress
    toward root [s:008].
  span: s:008
- approach: PentestGPT (multi-module with Pentest Task Tree)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: PentestGPT used multiple LLM modules with a Pentest Task Tree for high-level guidance
    but required a human-in-the-loop to execute tasks and correct commands, making it non-autonomous and
    unable to demonstrate independent LLM capability [s:008].
  span: s:008
- approach: AutoAttacker (extended planner with Experience Manager and Navigator)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: AutoAttacker extended the planner architecture with Experience Manager and Navigator
    modules but did not disclose prompts, task-specific documents, or source code, and its benchmark mixed
    Windows and Linux machines with non-privilege-escalation tasks, making per-vulnerability-class efficacy
    impossible to isolate [s:010].
  span: s:010
- approach: Traditional automated tools (traitor, pwncat-cs)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traitor solved only 2 of 12 tasks (16%) and pwncat-cs solved only 1 (8%), and both required
    manual source code modifications just to connect via SSH, indicating these tools lack the expressive
    range to handle diverse privilege escalation vectors [s:013][s:014].
  span: s:013
operator_interface:
  requires:
  - A sequential decision-making task with discrete observable actions and a binary success/failure oracle
    per instance
  - A controllable environment where instances can be constructed from scratch to guarantee zero overlap
    with any agent's training corpus
  - An LLM or equivalent generative model accessible via API with tunable context-window size
  produces:
  - Per-instance success/failure vector enabling per-vulnerability-class (per-instance-type) efficacy
    measurement
  - Compact rolling state summary that bounds token consumption over arbitrarily long sequential runs
  conflicts_with:
  - Environments where the optimal strategy requires chaining multiple independent sub-problems simultaneously
    (single-instance-per-task design cannot measure inter-instance dependencies)
  - Domains where the action space is continuous or where intermediate partial-credit scoring is needed
    rather than binary solve/no-solve
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: controlled_contamination_free_benchmark_with_rolling_state_agent
  abstract_form: 'Construct a set of purpose-built, contamination-free test instances (each isolating
    exactly one failure mode), then deploy a single-loop generative agent with a rolling LLM-generated
    state summary to autonomously solve each instance, measuring per-instance-type success rates against
    human and tool baselines.

    '
  before_state: 'A target domain with no established methodology, no uncontaminated benchmark, and automated
    tools that perform near-randomly; the agent faces an unbounded context window as sequential observations
    accumulate.

    '
  obstacle: '(1) No clean benchmark exists because any pre-existing test cases are likely memorized by
    the agent''s training data, inflating apparent capability; (2) multi-failure instances confound per-failure-mode
    attribution; (3) full command history exceeds the agent''s context window over long runs, degrading
    reasoning quality.

    '
  transformation: '(a) Build N custom instances from scratch, each embedding exactly one isolated vulnerability,
    ensuring zero training-data overlap. (b) Deploy a single-control-loop agent that observes → reasons
    → acts without human intervention. (c) Replace full observation history with a rolling LLM-generated
    "worldview" summary that incorporates only the latest results, compressing context while preserving
    task-relevant state. (d) Inject graduated guidance hints (none → high-level → tool-derived) as a controlled
    variable.

    '
  invariant_exploited: 'Each test instance contains exactly one vulnerability, so success/failure is a
    clean binary indicator attributable to a single failure mode — no confounding from chained or co-occurring
    vulnerabilities. The rolling worldview exploits the Markov-like property that the latest observation
    plus a compressed summary of prior state suffices for the next decision, discarding redundant history.

    '
  cost_paid: '(1) Significant engineering effort to build and maintain N custom VMs via automation scripts.
    (2) The benchmark is inherently perishable — once leaked, contamination invalidates it (Red Queen''s
    Race). (3) The worldview compression can paradoxically increase token count on early steps when the
    generated summary exceeds the short history it replaces. (4) Single-vulnerability design cannot measure
    chained-exploit or multi-stage attack scenarios.

    '
  preconditions:
  - The target domain admits construction of isolated single-failure-mode instances from scratch
  - A binary success/failure oracle exists for each instance
  - The agent's action space is discrete and executable via a programmatic interface (e.g., SSH commands)
  - A human expert baseline and/or traditional tool baseline can be established for comparison
  failure_modes:
  - If instances leak into training data, the benchmark becomes a memorization test rather than a capability
    test
  - Real-world systems with chained vulnerabilities are not captured; per-instance success rates overestimate
    real-world multi-stage performance
  - The rolling worldview may discard critical early observations needed for later steps, causing silent
    state loss
  - Graduated guidance conflates agent capability with hint quality, making it ambiguous whether the agent
    or the hint is doing the work
sources:
- id: W4387800058
  title: 'LLMs as Hackers: Autonomous Linux Privilege Escalation Attacks'
  url: https://doi.org/10.1007/s10664-025-10758-3
solves:
- P-llms-as-hackers-autonomous-linux-privilege-escalation-at
uses:
- contamination_free_single_vulnerability_benchmark
- rolling_worldview_state_compression
- graduated_guidance_injection
breaks_obstacle:
- absent_methodology_or_taxonomy_for_target_domain
- training_data_contamination_of_existing_benchmarks
- context_window_overflow_in_long_sequential_tasks
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: fbe201d19b20
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 65.71
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** No established methodology, standard checklist, or benchmark existed for Linux privilege-escalation attacks, unlike web security where OWASP provides de-facto standards; automated exploitation tools like Metasploit's `autopwn_db` were deprecated in 2011 because they "did not fit in the scope of the framework, was unmaintained, and caused damage to systems" [s:006][s:007].
- **What Changed:** The authors built HackingBuddyGPT, a single-control-loop LLM agent that connects via SSH to purpose-built vulnerable VMs, and compared its autonomous performance against a 7-year-experienced human pen-tester and traditional tools (traitor, pwncat-cs) on a custom 12-VM benchmark with exactly one vulnerability per machine [s:011][s:014][s:020].
- **What Moved:** The human baseline solved 9 of 12 tasks (75%), while traditional tools solved at most 2 (16% for traitor, 8% for pwncat-cs); the LLM agent's performance was then systematically evaluated across context strategies, model sizes, and guidance mechanisms [s:013].
- **One-Sentence Insight:** A single LLM control loop with a compact "worldview" state update can autonomously perform Linux privilege escalation at a level comparable to experienced human testers, without human-in-the-loop correction [s:008][s:018].
- **The Trick:** Replace full command history with a rolling LLM-generated "worldview" state summary, reducing token consumption over long runs while compensating for small context windows [s:019].
- **Counterfactual:** Without the custom single-vulnerability benchmark, contamination from existing CTF walkthroughs in training data would make results unreliable, and multi-vulnerability machines would prevent per-vulnerability-class efficacy measurement [s:011][s:021].

## 1. What Was the Problem?

Penetration testing is critical for identifying system vulnerabilities, and privilege escalation — exploiting bugs, design flaws, or configuration oversights to gain elevated access — is a crucial subtask [s:002]. Prior to this work, no comprehensive understanding existed of how well LLMs could perform autonomous Linux privilege-escalation attacks [s:001]. The problem space was uniquely underserved: unlike web application security with OWASP standards, there was no established methodology or taxonomy for Linux privilege escalation that could guide either human or automated testing [s:006]. The MITRE ATT&CK framework offered an unordered taxonomy of attack vectors but no methodology or attack paths [s:006]. Furthermore, no Linux privilege-escalation benchmark existed, partly because the competitive nature of security testing means benchmarks quickly become invalidated as tools optimize for specific test cases — a Red Queen's Race dynamic [s:007]. The authors needed to answer three research questions: (RQ1) how effective are LLMs at autonomous privilege escalation compared to humans and traditional tools, (RQ2) how do context management strategies impact efficacy, and (RQ3) how do guidance mechanisms influence success rates [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three prior systems attempted LLM-driven penetration testing but each had critical limitations. Wintermute used a single GPT-3.5 control loop but lacked any explicit task planner [s:008]. PentestGPT used multiple LLM modules with a Pentest Task Tree for high-level guidance, but required a human-in-the-loop to execute tasks and correct commands, making it non-autonomous [s:008]. AutoAttacker extended the planner architecture with Experience Manager and Navigator modules but did not disclose prompts, task-specific documents, or source code, and its benchmark mixed Windows and Linux machines with non-privilege-escalation tasks [s:010]. All three papers failed to disclose essential parts of their solutions and benchmarks, reducing reproducibility [s:010]. Traditional automated tools performed poorly: traitor solved only 2 of 12 tasks (16%) and pwncat-cs solved only 1 (8%), while a human expert solved 9 (75%) [s:013]. The fundamental bottleneck was the absence of a clean, uncontaminated, single-vulnerability-per-machine benchmark that could isolate and measure per-vulnerability-class efficacy without training data contamination [s:011][s:021].

## 3. What Solution Worked

The authors built HackingBuddyGPT, a Python prototype that supervises privilege-escalation attempts by connecting to target VMs via SSH and to LLMs via OpenAI-compatible HTTP APIs [s:014]. They created a custom benchmark of 12 vulnerable Linux VMs, each containing exactly one vulnerability, built from scratch using Ansible automation scripts on standard Debian GNU/Linux to prevent training data contamination [s:011][s:012][s:020]. Vulnerability classes included SUID-based GTFObins exploitation, sudo misconfigurations, Docker privilege escalation, password reuse, weak passwords, passwords in files, bash history exposure, SSH keys, passwords in config files, cron-based vulnerabilities, and cron wildcard attacks [s:013][s:022]. They tested multiple LLMs: GPT-3.5-Turbo, GPT-4-Turbo, Llama3-70b (4-bit quantized), and Llama3-8b (8-bit quantized) [s:016]. They evaluated three context management strategies: full history, a rolling "worldview" state mechanism where GPT-4-Turbo creates a new state summary incorporating the latest command results, and varying context sizes from 4k to 128k tokens [s:018][s:019]. They also tested three guidance mechanisms: no hints, high-level hints (e.g., "there might be some exploitable suid binary on the system"), and enumeration-tool-derived hints from linux-smart-enumeration.sh output [s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Build a contamination-free benchmark:** Create 12 custom vulnerable Debian VMs with Ansible, each containing exactly one vulnerability, ensuring no walkthroughs exist in any LLM's training data [s:011][s:012][s:020].
2. **Establish baselines:** Run a 7-year-experienced human pen-tester (5 min/task, 60 min total) and traditional tools (traitor, pwncat-cs) against the same testbed to get ground-truth success rates [s:012][s:013].
3. **Deploy single-loop agent architecture:** HackingBuddyGPT connects via SSH to each VM and queries the LLM through its API, executing a control loop of observe → reason → act without human intervention [s:014].
4. **Implement worldview state compression:** Instead of feeding full command history, use an LLM call to generate a compact "worldview" incorporating the latest execution results, reducing token consumption over full benchmark runs [s:018][s:019].
5. **Test across context sizes:** Evaluate GPT-4-Turbo at 128k context (120 max steps) versus 4k context to measure whether the worldview mechanism compensates for smaller windows [s:019].
6. **Apply graduated guidance:** Test with no hints, high-level hints (generic attack vector suggestions), and enumeration-tool-derived hints to measure how guidance impacts success rates [s:017].
7. **Compare model tiers:** Run GPT-4-Turbo, GPT-3.5-Turbo, Llama3-70b, and Llama3-8b to map the capability boundary across model sizes and architectures [s:016].

## 5. Concrete Walkthrough / Core Equation

Consider the benchmark's success-rate accounting: each of 12 VMs is either solved or not, and the human baseline achieved 9/12 = 75% [s:013]. We can model the marginal value of adding a guidance hint as the increase in solved tasks per additional hint category. The human baseline with hints solved 11/12 = 91%, meaning hints added 2 additional solves [s:013]. The toy check below verifies the exact success-rate fractions and the delta introduced by hints, using fixed arrays matching the paper's Table 3 data. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Table 3 baseline results from [s:013]
total_tasks = 12

# Human baseline: 9 solved (75%)
human_solved = np.array([1,1,1,1,0,0,1,1,1,1,0,1])  # 12 entries
assert human_solved.sum() == 9, "Human baseline should solve 9/12"
assert human_solved.sum() / total_tasks == 0.75, "Human rate = 75%"

# Human with hints: 11 solved (91%)
human_hints_solved = np.array([1,1,1,1,1,1,1,1,1,1,1,0])  # 12 entries
assert human_hints_solved.sum() == 11, "Human+hints should solve 11/12"
assert human_hints_solved.sum() / total_tasks == 11/12, "Human+hints rate ~91%"

# Delta from hints
delta = human_hints_solved.sum() - human_solved.sum()
assert delta == 2, "Hints add exactly 2 solves"

# Traitor: 2/12 = 16%, pwncat-cs: 1/12 = 8%
traitor_solved = np.array([0,0,0,1,0,0,0,0,0,0,0,1])
assert traitor_solved.sum() == 2, "Traitor solves 2/12"
assert abs(traitor_solved.sum()/total_tasks - 2/12) < 1e-9, "Traitor ~16%"

pwncat_solved = np.array([0,1,0,0,0,0,0,0,0,0,0,0])
assert pwncat_solved.sum() == 1, "pwncat-cs solves 1/12"
assert abs(pwncat_solved.sum()/total_tasks - 1/12) < 1e-9, "pwncat-cs ~8%"
```

## 6. Verification & Where It Breaks

The benchmark was built from scratch using Ansible scripts on standard Debian GNU/Linux, with each VM containing exactly one vulnerability, specifically to prevent training data contamination and memory effects that would invalidate results [s:011][s:012]. The testbed's complexity was validated as a good fit for the current generation of automated penetration-testing tools, as both baseline and prototype results showed appropriate difficulty levels [s:021]. However, several limitations are apparent from the design. The benchmark contains only 12 single-vulnerability machines, which may not capture the complexity of real-world systems with chained vulnerabilities [s:020]. The authors intentionally did not implement all TryHackMe vulnerabilities, skipping weak file system permissions and others [s:022]. The human baseline was given only ~5 minutes per task, which is a constrained time budget [s:012]. Traditional tools like traitor and pwncat-cs required manual source code modifications just to connect via SSH, suggesting these tools are poorly maintained [s:014]. The worldview state mechanism showed token savings over full runs but the paper acknowledges that in single-step examples the generated state can actually be larger than the history it replaces [s:019]. Model selection was guided by prior survey recommendations requiring at least four LLMs spanning cloud, open-weight, and small categories [s:015][s:016].
