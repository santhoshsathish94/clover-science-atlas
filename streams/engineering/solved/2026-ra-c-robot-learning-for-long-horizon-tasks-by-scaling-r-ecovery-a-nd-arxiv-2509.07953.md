---
schema_version: '2.1'
id: ARXIV-2509.07953
kind: solved_problem
title: 'Ra C: Robot Learning for Long-Horizon Tasks by Scaling R ecovery a nd C orrection'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e51c2f23b6a47ffdef56323e384d246bd775eba481738b11bd091ef7a942e84e
raw_observation:
  what_was_getting_in_the_way: Imitation-learned robot policies plateau because expert demonstrations
    contain only clean, successful trajectories, leaving out-of-distribution and failure states under-covered,
    so compounding errors in long-horizon tasks become catastrophic and cannot be recovered from [s:004].
  what_changed: The authors add a post-pre-training phase where human operators intervene during policy
    rollouts, first rewinding the robot to a familiar in-distribution state (recovery) and then completing
    the current sub-task (correction), producing training data rich in retry-and-adapt behaviors [s:007].
  what_moved: On three real-world bimanual tasks, RaC achieves higher success rates and steeper scaling
    trends than full demonstrations or HG-DAgger-style interventions, with data efficiency improvements
    of more than 10× compared to prior work on similar tasks [s:008][s:010].
one_sentence_insight: Training a policy to recover and retry from familiar states is easier than learning
  to push forward from unfamiliar failure states, so deliberately collecting recovery-then-correction
  data amplifies success probability exponentially with retries.
the_trick: Two simple rules—pair every recovery with a correction, then terminate the episode—standardize
  human interventions to produce a balanced mixture of reset-and-retry skills rather than the correction-heavy
  data that prior HG-DAgger methods collect [s:027][s:028]. By rewinding to a familiar in-distribution
  state before correcting, the policy learns retry behaviors from states it already knows, making each
  retry exponentially more likely to succeed [s:022].
counterfactual: Without recovery segments, the policy must master entirely new corrective behaviors from
  out-of-distribution states, which requires far more data and does not amplify coverage over familiar
  in-distribution states within limited intervention budgets [s:023].
enabling_conditions:
- The task must exhibit a verification-generation gap—a broad set of valid initial states but a narrow
  set of valid goal states—making recovery easier than forward progress [s:021].
- Human operators must be available for intervention rounds, providing a lightweight VR controller interface
  with a clutch mechanism and SAM2-based heatmap overlay to guide recovery targets [s:016][s:029][s:031].
- The policy architecture must be expressive enough to absorb recovery-and-retry behaviors from mixed
  data distributions, such as a 300M-parameter multimodal diffusion transformer with conditional flow
  matching [s:034].
problem_structure:
  objects: Long-horizon manipulation tasks decomposed into H interdependent sub-tasks, each with a policy
    π mapping observations to actions, expert demonstration trajectories, and human intervention segments
    (recovery + correction pairs).
  unknown: A policy π that maximizes task success rate across all sub-tasks given a finite budget of demonstrations
    and intervention rounds, where success requires completing every sub-task in sequence without cascading
    failure.
  constraints: Expert demonstrations are inherently biased toward successful trajectories and contain
    only 3.68% recovery behavior in the DROID dataset [s:005]. Each sub-task failure inhibits all subsequent
    sub-tasks, creating a compounding-error cascade. Intervention data must be collected under a strict
    two-rule protocol (recover-then-correct, then terminate) to avoid distribution contamination [s:026][s:027].
  objective: Maximize task success rate (all sub-tasks completed) and task progress score, while achieving
    steeper performance-vs-data scaling curves than batched demonstrations or HG-DAgger-style interventions
    [s:042][s:008].
  regime: Finite-budget imitation learning regime with 5–7 interdependent sub-tasks per episode, evaluated
    over 60 real-world trials or 100 simulated trials, where per-attempt sub-task success probability
    p is moderate (e.g., p ≈ 0.3) and exponential retry decay (1−p)ⁿ governs overall task success [s:022][s:038][s:042].
  invariants: The recovery-to-familiar-state operation preserves the in-distribution property of the initial
    state, ensuring that the subsequent correction segment is learned from a state the policy has already
    visited. The terminate-after-intervention rule ensures that no mixed policy-human state distributions
    contaminate later sub-task data [s:027].
failed_attempts:
- approach: HG-DAgger-style intervention collection
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: HG-DAgger collects intervention data where the human takes over and pushes the task forward
    from whatever out-of-distribution state the policy has drifted into, producing correction-heavy data
    that teaches the policy entirely new behaviors from unfamiliar states, requiring the policy to master
    each novel corrective action from scratch [s:011][s:023].
  span: s:011
- approach: Scaling full expert demonstrations
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Simply scaling full expert demonstrations does not help because more clean trajectories
    still leave failure and out-of-distribution states under-covered, and even with over 5000 demonstrations
    state-of-the-art models achieve only roughly 75% success on bimanual t-shirt-on-hanger tasks [s:024][s:003].
  span: s:024
operator_interface:
  requires:
  - A sequential task decomposable into sub-tasks where failure at one sub-task blocks all downstream
    sub-tasks
  - A pre-trained base policy with non-zero but imperfect per-sub-task success probability p > 0
  - A verification-generation gap — a broad set of valid initial/recovery states but a narrow set of valid
    goal states, making rewind-to-familiar-state easier than forward correction from arbitrary OOD states
  - Human operator availability for intervention rounds (human-in-the-loop cost)
  produces:
  - A policy augmented with recovery-and-retry behaviors whose per-sub-task success probability amplifies
    exponentially with retry count n as 1 - (1-p)^n
  - Training data distribution balanced across recovery segments and correction segments, rather than
    correction-heavy
  - Steeper performance-vs-data scaling curves compared to batched demonstrations or intervention-only
    collection
  conflicts_with:
  - Tasks where recovery itself requires mastering an entirely new skill (no verification-generation gap)
  - Tasks where every state is equally difficult to reach from, eliminating the asymmetry that makes rewind
    easier than forward correction
  - Settings where human-in-the-loop intervention is infeasible or prohibitively expensive
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: recovery_augmented_retry_amplification
  abstract_form: 'Augment a sequential decision policy by injecting training data that pairs rewind-to-familiar-state
    with forward correction, exploiting the asymmetry between verification (recognizing a valid state)
    and generation (reaching a valid state) to convert a single-attempt success probability p into an
    n-retry success probability of 1 − (1 − p)^n.

    '
  before_state: 'A policy trained on expert demonstrations that cover only successful trajectories, leaving
    out-of-distribution and failure states unvisited; compounding errors in long-horizon sequential tasks
    cause cascading failures with no recovery mechanism.

    '
  obstacle: 'Expert demonstrations are inherently biased toward clean, successful trajectories and never
    exhibit failure or recovery behaviors, so the policy cannot learn to handle compounding errors; prior
    intervention methods (e.g., DAgger-style) collect correction-heavy data from unfamiliar OOD states,
    requiring the policy to master entirely new corrective behaviors from scratch rather than amplifying
    existing in-distribution skills.

    '
  transformation: 'After initial imitation pre-training, run policy rollouts and intervene with a two-rule
    protocol: (1) every intervention is structured as a recovery segment (rewind to a previously visited
    in-distribution state) followed by a correction segment (complete the current sub-task from that familiar
    state), and (2) terminate the episode immediately after intervention to avoid mixed-distribution contamination.
    Aggregate recovery-correction segments with existing data and retrain, iterating for K rounds.

    '
  invariant_exploited: 'The verification-generation gap: recognizing whether a state is valid (verification)
    is strictly easier than reaching a valid state from an arbitrary OOD point (generation). Rewinding
    to a familiar in-distribution state exploits this asymmetry, making recovery cheap and correction
    from a known-good starting point tractable. The exponential retry amplification 1 − (1 − p)^n exploits
    the independence of retry attempts on the recovered sub-task.

    '
  cost_paid: 'Human operator time for intervention rounds (human-in-the-loop cost absent in pure autonomous
    scaling); additional retraining rounds (K iterations); requires a VR or equivalent interface for smooth
    human takeover; episode termination after intervention discards potential downstream data from that
    rollout.

    '
  preconditions:
  - Task must decompose into sequential sub-tasks where failure at one sub-task blocks downstream progress
  - Base policy must have non-zero per-sub-task success probability (p > 0) after initial pre-training
  - A verification-generation gap must exist — the set of valid recovery states must be broader and easier
    to reach than the set of valid goal states from arbitrary OOD points
  - Human operators must be available for intervention rounds
  failure_modes:
  - Tasks where recovery itself requires mastering a new skill (no verification-generation gap), making
    rewind-as-cheap-reset inapplicable
  - Tasks where all states are equally difficult to reach from, eliminating the asymmetry between recovery
    and forward correction
  - If per-attempt success probability p is too low, exponential amplification 1 − (1 − p)^n requires
    impractically many retries
  - Human intervention budget exhausted before sufficient retry-amplified coverage is accumulated
sources:
- id: ARXIV-2509.07953
  title: 'Ra C: Robot Learning for Long-Horizon Tasks by Scaling R ecovery a nd C orrection'
  url: https://doi.org/10.1109/tro.2026.3706552
solves:
- P-ra-c-robot-learning-for-long-horizon-tasks-by-scaling-r-
uses:
- imitation-pretraining-on-expert-demonstrations
- iterative-retraining-on-aggregated-data
breaks_obstacle:
- compounding-error-from-ood-state-visitation-in-sequential-decision
- expert-demonstration-distribution-lacks-failure-and-recovery-coverage
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a6dfe5650348
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.39
  clarity_editor:
    role: eng-08
    exec_on: eng-10
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-00
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-10
    box: BoxC
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Imitation-learned robot policies plateau because expert demonstrations contain only clean, successful trajectories, leaving out-of-distribution and failure states under-covered, so compounding errors in long-horizon tasks become catastrophic and cannot be recovered from [s:004].
- **What Changed:** The authors add a post-pre-training phase where human operators intervene during policy rollouts, first rewinding the robot to a familiar in-distribution state (recovery) and then completing the current sub-task (correction), producing training data rich in retry-and-adapt behaviors [s:007].
- **What Moved:** On three real-world bimanual tasks, RaC achieves higher success rates and steeper scaling trends than full demonstrations or HG-DAgger-style interventions, with data efficiency improvements of more than 10× compared to prior work on similar tasks [s:008][s:010].
- **One-Sentence Insight:** Training a policy to recover and retry from familiar states is easier than learning to push forward from unfamiliar failure states, so deliberately collecting recovery-then-correction data amplifies success probability exponentially with retries [s:022].
- **The Trick:** Two simple rules—pair every recovery with a correction, then terminate the episode—standardize human interventions to produce a balanced mixture of reset-and-retry skills rather than the correction-heavy data that prior HG-DAgger methods collect [s:027][s:028].
- **Counterfactual:** Without recovery segments, the policy must master entirely new corrective behaviors from out-of-distribution states, which requires far more data and does not amplify coverage over familiar in-distribution states within limited intervention budgets [s:023].

## 1. What Was the Problem?

Modern robot imitation learning trains expressive policy architectures on thousands of human teleoperation demonstrations, yet performance on contact-rich, deformable-object, and long-horizon tasks plateaus well below perfect execution [s:002]. For example, even with over 5000 human demonstrations, state-of-the-art models achieve only roughly 75% success on bimanual t-shirt-on-hanger tasks [s:003]. The root cause is not the learning algorithm or model capacity but the data distribution itself: demonstrations are biased toward clean, successful trajectories and do not teach the policy how to handle compounding errors that arise from stochasticity in long-horizon tasks [s:004]. When a robot fails at one sub-task stage, it inhibits success in all subsequent stages, and the policy has never seen recovery or retry behaviors because expert teleoperators naturally produce only successful runs [s:004]. Analysis of the widely-used DROID dataset confirms this gap: only 3.68% of episodes contain any recovery behavior [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior human-in-the-loop methods like HG-DAgger collect intervention data where the human takes over and pushes the task forward from whatever out-of-distribution state the policy has drifted into [s:011]. This produces correction-heavy data that teaches the policy entirely new behaviors from unfamiliar states, requiring the policy to master each novel corrective action from scratch [s:023]. The data distribution remains skewed: in the authors' own HG-DAgger baseline, interventions skew heavily toward corrections with scarce recovery segments [s:028]. Meanwhile, simply scaling full expert demonstrations does not help because more clean trajectories still leave failure and out-of-distribution states under-covered [s:024]. The fundamental bottleneck is that expert demonstrations are inherently suboptimal for teaching robustness: they show what success looks like but never what failure looks like or how to get back on track [s:004].

## 3. What Solution Worked

RaC introduces a new training phase after imitation pre-training where human operators intervene during policy rollouts following two strict rules [s:007]. Rule 1 (recover then correct): every intervention is structured as a recovery segment—rewinding the robot to a familiar in-distribution state—followed by a corrective segment that completes the current sub-task [s:026]. Rule 2 (terminate after intervention): the episode ends immediately after the intervention finishes, avoiding contamination of later sub-tasks with mixed policy-human state distributions [s:027]. The training data mixes three types: full expert demonstrations, the policy's own successful rollouts, and human intervention segments containing both recoveries and corrections [s:033]. The policy architecture is a 300-million-parameter multimodal diffusion transformer trained with a conditional flow matching objective [s:034]. A lightweight VR controller interface with a "clutch" mechanism enables smooth human takeover, and a SAM2-based heatmap overlay guides operators toward in-distribution recovery targets [s:029][s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Pre-train on expert demonstrations.** Collect an initial budget of full successful demonstrations and train a base policy π₀ using flow-matching imitation learning [s:016].
2. **Run policy rollouts and detect failure.** Deploy π₀ on the task; when the policy begins to deviate from the expected course, the human operator intervenes [s:007].
3. **Recover to in-distribution state.** The operator first rewinds the robot back to a previously visited, familiar state using the VR clutch interface, guided by a gripper-visitation heatmap overlay [s:026][s:031].
4. **Correct the current sub-task.** From the recovered state, the operator then executes a corrective segment that completes the current sub-task, demonstrating forward progress [s:026].
5. **Terminate the episode.** After the intervention segment finishes, the episode ends immediately to avoid collecting data on later sub-tasks under mixed policy-human distributions [s:027].
6. **Aggregate and retrain.** Intervention segments are aggregated with existing data and the policy is retrained, producing π₁ that now includes recovery-and-retry behaviors [s:016].
7. **Iterate.** Repeat for K rounds, each time collecting interventions during rollouts of the latest policy, steadily expanding the skill repertoire to include adaptation [s:016].
8. **Exponential retry benefit.** Because recovery to familiar states is easier to learn than mastering new corrective sub-tasks, the policy gains multiple retry attempts, and the probability of never succeeding on a sub-task decays exponentially with the number of retries [s:022].
9. **Test-time scaling.** At inference, the policy naturally executes more recovery maneuvers, spending more time on retries—akin to sequential test-time scaling in LLMs—yielding steeper performance-vs-data scaling curves [s:008][s:022].

## 5. Concrete Walkthrough / Core Equation

Consider a long-horizon task with H sub-tasks. Suppose the policy has a per-attempt success probability p for each sub-task. Without recovery, a single failure cascades and the task fails. With recovery, the policy can retry a failed sub-task multiple times before the episode terminates. The probability of never succeeding on a sub-task after n retries is (1 − p)ⁿ, which decays exponentially [s:022]. We verify this exponential decay identity with a concrete numerical check. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Per-attempt success probability for a sub-task
p = 0.3

# Probability of never succeeding after n retries: (1-p)^n
n_retries = np.arange(1, 11)
never_success = (1 - p) ** n_retries

# Verify exponential decay: ratio of consecutive terms equals (1-p)
ratios = never_success[1:] / never_success[:-1]
assert np.allclose(ratios, 1 - p), f"Ratios should all equal {1-p}"

# Verify that at least one success probability = 1 - (1-p)^n
at_least_one = 1 - never_success
assert np.allclose(at_least_one, 1 - (1 - p) ** n_retries)

# Concrete check: with p=0.3 and n=5 retries, P(never succeed) = 0.7^5
assert np.isclose(never_success[4], 0.7**5, atol=1e-12)
# 0.7^5 = 0.16807
assert np.isclose(never_success[4], 0.16807, atol=1e-5)
```

## 6. Verification & Where It Breaks

The authors validate RaC on three real-world bimanual tasks (shirt-hanging, airtight-container-lid-sealing, clamshell-takeout-box-packing) and one simulated task (bimanual-assembly), each requiring 5–7 interdependent sub-tasks [s:038][s:039][s:040]. Evaluation uses 60 trials per real-world task and 100 in simulation, measuring both task success rate (all sub-tasks completed) and task progress score [s:042]. RaC consistently achieves higher success rates and steeper scaling trends than both batched full-demonstration collection and HG-DAgger-style interventions across all tasks [s:008]. The data efficiency gain exceeds 10× compared to prior work on similar tasks [s:010]. However, the approach depends on the task exhibiting a "verification-generation gap"—a broad set of valid initial states but a narrow set of valid goal states—making recovery easier than forward progress [s:021]. Tasks where every state is equally difficult to reach from, or where recovery itself requires mastering a new skill, would not benefit from the recovery-then-retry mechanism. The method also requires human operators available for intervention rounds, which introduces a human-in-the-loop cost that pure autonomous scaling does not incur [s:016].
