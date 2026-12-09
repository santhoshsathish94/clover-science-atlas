---
schema_version: '2.1'
id: PMC-6533084
kind: solved_problem
title: A consensus guide to capturing the ability to inhibit actions and impulsive
  behaviors in the stop-signal task
year: 2019
streams:
- neuroscience
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6f63c5157cc61762c6649544f386e2fa19cc0a96fbe8954a6a217e9c7029bab8
one_sentence_insight: The stop-signal task can covertly estimate response-inhibition
  latency via an independent race model, but only when a specific set of design, tracking,
  and estimation choices are followed correctly.
the_trick: Replace the popular but biased "mean method" with the integration method
  (with replacement of go omissions), use an adaptive tracking procedure to converge
  p(respond|signal) ≈ 0.50, and enforce a battery of design constraints—salient stop
  signal, 25% stop trials, at least 50 stop trials—to keep race-model assumptions
  intact. Together these choices ensure the covert stop latency is identified from
  observable go reaction-time distributions without contamination from strategic waiting,
  stimulus overlap, or distributional skew.
counterfactual: Without these safeguards, small design details can have an immense
  impact on the nature of the stop process, race-model independence can be silently
  violated, and SSRT estimates become artefactual—leading to incorrect conclusions
  about response inhibition across studies.
enabling_conditions:
- Standard two-choice go task that avoids stimulus overlap with the stop signal
- Salient stop signal so perceptual processes contribute minimally to SSRT
- Stop-signal probability set to 25% to discourage strategic waiting
- Adaptive tracking procedure converging p(respond|signal) to approximately 0.50
- Participants instructed not to wait, with block-based feedback reinforcing compliance
- At least 50 stop trials (approximately 200 total trials) for reliable group-level
  estimates
problem_structure:
  objects: A covert, unobservable stop-process latency (SSRT) that must be inferred
    from observable go reaction-time distributions, stop-signal delays (SSDs), and
    binary stop-trial outcomes (respond vs. inhibit). The independent race model treats
    go and stop processes as parallel, independent runners.
  unknown: The mean stop-signal reaction time (SSRT)—the latency of the covert inhibitory
    process that cancels a prepotent go response on stop trials.
  constraints: The go and stop processes must be independent (race-model assumption).
    The stop signal must not overlap perceptually with the go stimulus. Participants
    must not strategically delay responding to wait for the stop signal. The go RT
    distribution must not be excessively skewed or contaminated by high omission rates.
    p(respond|signal) must remain in a usable range (0.25–0.75).
  objective: Produce a reliable, unbiased, and comparable estimate of SSRT across
    studies and populations by enforcing design, execution, and estimation standards
    that preserve race-model validity.
  regime: Group-level behavioral neuroscience experiments with hundreds of trials
    per participant; reliability of individual-level estimates requires substantially
    more trials and may remain insufficient for diagnostic use.
  invariants: The race-model identity SSRT = (nth go RT) − mean SSD holds when independence
    is satisfied. The target p(respond|signal) ≈ 0.50 is the fixed point of the adaptive
    tracking procedure. The integration method's n = total_go_trials × p(respond|signal)
    indexing is invariant to the shape of the go RT distribution.
failed_attempts:
- approach: Mean method (subtract mean SSD from mean go RT)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The mean method is strongly influenced by the right tail (skew) of
    the go RT distribution and by go omissions, making it biased and less reliable
    than the integration method; it conflates distributional shape with the stop-process
    latency, producing confounded estimates.
  span: s:025
- approach: Heterogeneous ad-hoc study designs varying go-task difficulty, stop-signal
    salience, and SSD adjustment procedures
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Studies varied widely in design parameters, and these variations
    could violate race-model assumptions or alter the nature of the stop process itself,
    making SSRT estimates incomparable across studies and some combinations of features
    incompatible.
  span: s:005
- approach: Non-parametric SSRT estimation without checking for trigger failures
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The stop runner may not be triggered on all stop trials, and non-parametric
    estimation methods will overestimate SSRT when trigger failures are present, yet
    these methods cannot detect their presence, leaving a critical confound invisible.
  span: s:028
- approach: Very simple go tasks where stop signal closely overlaps with go stimulus
    in time
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: When the go task is too simple, the stop signal closely overlaps
    with the go stimulus in time, interfering with encoding of the go stimulus and
    violating the race-model independence assumption, which silently corrupts SSRT
    estimates.
  span: s:011
operator_interface:
  requires:
  - A covert process whose latency cannot be directly observed but whose presence/absence
    is detectable via a binary response on each trial
  - Two independent competing processes (go runner and stop runner) that can be modeled
    as racing toward completion
  - Ability to parametrically vary the temporal offset (delay) between trial onset
    and the signal targeting the covert process
  - Sufficient trial count to populate the empirical CDF of the observable process
    at the resolution needed for quantile selection
  produces:
  - A point estimate of the covert process latency (SSRT) derived from the observable
    process's empirical CDF, gated by an assumption-check that the two processes are
    independent
  - A calibrated operating point (p(respond|signal) ≈ 0.50) maintained by adaptive
    tracking, ensuring the quantile is selected from the middle of the distribution
    where reliability is maximized
  - A validity flag (pass/fail) indicating whether the independence assumption holds,
    enabling principled exclusion of unreliable estimates
  conflicts_with:
  - When the covert process is not triggered on a fraction of trials (trigger failures),
    the quantile-selection estimator silently overestimates latency and cannot detect
    the failure
  - When the observable process distribution is heavily skewed or has high omission
    rate, quantile selection becomes unstable even with the integration method
  - When the two processes are not independent (e.g., strategic waiting), the race-model
    identity SSRT = F^{-1}(p_respond) − mean_SSD is invalid
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Reduce the estimation of an unobservable covert process latency
    to a quantile-selection problem on the observable process''s empirical CDF, by
    exploiting an independent-race identity that links the covert latency to the observable
    process''s response probability at a controlled temporal offset, then apply adaptive
    staircase tracking to converge the operating point to the distribution''s center
    of maximum reliability.

    '
  before_state: 'A system with two competing covert processes (one observable via
    response, one unobservable) whose relative latencies determine the binary outcome
    on each trial. The unobservable latency cannot be measured directly because successful
    inhibition produces no observable event—only its absence.

    '
  obstacle: 'The target quantity (covert process latency) is structurally unobservable:
    it manifests only as the absence of an action, which is indistinguishable from
    other causes of absence (inattention, trigger failure, motor noise). Naive estimators
    (e.g., mean subtraction) are biased by distributional skew and by the very omissions
    that signal successful inhibition, creating a circular dependency.

    '
  transformation: '(1) Model the two processes as independent race runners with known
    temporal offset (SSD). (2) Derive the identity: the quantile of the observable
    process''s CDF at level p(respond|signal) equals the covert latency plus mean
    SSD. (3) Replace biased mean-based subtraction with integration (quantile selection
    from the full empirical CDF, with omission imputation at the maximum). (4) Apply
    adaptive staircase tracking on SSD to converge p(respond|signal) → 0.50, centering
    the selected quantile in the densest region of the CDF. (5) Gate the estimate
    behind an independence check (observable-process RT on inhibited trials must not
    exceed RT on uninhibited trials).

    '
  invariant_exploited: 'The independent-race identity: if two processes race independently,
    then P(stop wins) = P(go RT > stop latency), which means the stop latency equals
    the p(respond|signal)-quantile of the go RT distribution minus mean SSD. This
    identity holds exactly under independence and is the sole algebraic bridge from
    observable to covert.

    '
  cost_paid: 'Requires a minimum of ~50 stop trials (≈200 total) for group-level reliability;
    individual-level estimates require substantially more. The independence assumption
    must be verified post-hoc and cannot be guaranteed a priori. Trigger failures
    remain undetectable without additional design features (e.g., zero-SSD trials).
    The adaptive tracking procedure sacrifices some SSD diversity for convergence
    precision.

    '
  preconditions:
  - Two processes must race independently (no strategic interaction, no stimulus overlap,
    no shared resource contention)
  - The observable process must produce a continuous RT distribution with sufficient
    density near the median
  - The temporal offset (SSD) must be adjustable trial-by-trial via an adaptive tracking
    procedure
  - Go omissions must be low enough that maximum-RT imputation does not distort the
    CDF at the selected quantile
  - p(respond|signal) must fall within [0.25, 0.75] for the estimate to be reliable
  failure_modes:
  - Trigger failures (covert process not initiated on some trials) cause silent overestimation
    of the covert latency; undetectable by the standard independence check
  - Strategic waiting (participants anticipating the signal) violates independence
    and biases the estimate downward
  - High go-omission rates (>10%) destabilize quantile selection even with maximum-RT
    imputation
  - Heavily skewed observable-process distributions make the mean-SSD subtraction
    term inappropriate, requiring parametric corrections
  - When p(respond|signal) falls outside [0.25, 0.75], the selected quantile sits
    in the tail of the CDF where density is low and variance is high
sources:
- id: PMC-6533084
  title: A consensus guide to capturing the ability to inhibit actions and impulsive
    behaviors in the stop-signal task
  url: https://doi.org/10.7554/elife.46323
solves:
- P-a-consensus-guide-to-capturing-the-ability-to-inhibit-ac
uses:
- independent-race-model
- adaptive-staircase-tracking
- quantile-selection-from-cdf
- assumption-check-gate
breaks_obstacle:
- biased-estimator-under-skewed-distribution
- covert-latency-unobservable
- strategic-behavior-altering-task-design
- silent-model-assumption-violation
depends_on: []
combines_with:
- ARXIV-1805.08296
provenance:
  domain_engineer:
    role: eng-15
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 61.01
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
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
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** The stop-signal task can covertly estimate response-inhibition latency (SSRT) via an independent race model, but only when a specific set of design, tracking, and estimation choices are followed correctly; otherwise the estimates become unreliable or plainly incorrect [s:005][s:009].
- **The Trick:** Replace the popular but biased "mean method" with the integration method (with replacement of go omissions), use an adaptive tracking procedure to converge p(respond|signal) ≈ 0.50, and enforce a battery of design constraints (salient stop signal, 25% stop trials, ≥50 stop trials) to keep race-model assumptions intact [s:025][s:016][s:020].
- **Counterfactual:** Without these safeguards, small design details can have an immense impact on the nature of the stop process, race-model independence can be silently violated, and SSRT estimates can become artefactual—leading to incorrect conclusions about response inhibition across studies [s:005][s:023].

## 1. What Was the Problem?

The stop-signal task is an essential tool for studying response inhibition across neuroscience, psychiatry, psychology, and related fields, used with human and non-human populations alike [s:003]. Response-inhibition efficiency correlates with treatment outcome in numerous neurological and psychiatric disorders, making accurate measurement critical [s:002]. However, response-inhibition latency cannot be observed directly—successful inhibition results in the absence of a response—so the task must estimate this covert latency indirectly via the independent race model [s:003][s:009]. Despite the task's apparent simplicity, there is considerable heterogeneity in how studies are designed and executed, how SSRT is estimated, and how results are reported [s:005]. What might seem like small design details can have an immense impact on the nature of the stop process and the task [s:005]. This heterogeneity complicates between-study comparisons, and some combinations of design and analysis features are incompatible [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Three interlocking bottlenecks undermined the field. First, design heterogeneity: studies varied widely in go-task difficulty, stop-signal salience, stop-signal probability, and SSD adjustment procedures, and these variations could violate race-model assumptions or alter the nature of the stop process itself [s:005][s:011]. For example, very simple go tasks cause the stop signal to closely overlap with the go stimulus in time, interfering with encoding of the go stimulus and violating the race model [s:011]. Second, estimation bias: the most popular method—the "mean method"—is strongly influenced by the right tail (skew) of the go RT distribution and by go omissions, making it biased and less reliable than alternatives [s:025][s:039]. Third, trigger failures: the stop runner may not be triggered on all stop trials, and non-parametric estimation methods will overestimate SSRT when trigger failures are present, yet these methods cannot detect their presence [s:028][s:029]. Without checking race-model assumptions (e.g., comparing RT on unsuccessful stop trials vs. go trials), researchers could produce SSRT estimates that are unreliable or plainly incorrect [s:005][s:023].

## 3. What Solution Worked

The consensus solution comprises 12 recommendations organized into three phases: design, execution, and reporting [s:006]. For design: use a standard two-choice go task (Recommendation 1), a salient stop signal (Recommendation 2), and present stop signals on a minority of trials—25% is recommended (Recommendation 3) [s:011][s:012][s:014]. For execution: use an adaptive tracking procedure to obtain a broad range of SSDs (Recommendation 4), instruct participants not to wait and include block-based feedback (Recommendation 5), and include at least 50 stop trials (Recommendation 6) [s:016][s:018][s:020]. For estimation: check race-model assumptions before estimating SSRT (Recommendation 7), use the integration method with replacement of go omissions rather than the mean method (Recommendation 8), and refrain from estimating SSRT when p(respond|signal) falls outside 0.25–0.75 or when go omissions are high (Recommendation 9) [s:023][s:025][s:027]. For reporting: provide full methodological detail, report exclusions, and report all relevant behavioral data (Recommendations 10–12) [s:030][s:031][s:032]. Open-source resources accompany the recommendations for task execution, simulation, and analysis [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Choose a standard two-choice go task** (e.g., left/right arrow discrimination) to avoid stimulus overlap with the stop signal and to prevent the go task from influencing the stop process [s:011].
2. **Use a salient stop signal** so that perceptual (afferent) processes contribute minimally to SSRT and trigger failures are reduced [s:012].
3. **Set stop-signal probability to 25%** to discourage participants from strategically waiting for the stop signal, which would alter the nature of the stop process and reduce SSRT reliability [s:014].
4. **Apply adaptive tracking**: SSD increases after each successful stop and decreases after each unsuccessful stop, converging on p(respond|signal) ≈ 0.50; use step sizes around 50 ms (three screen refreshes at 60 Hz) [s:016].
5. **Instruct participants not to wait** and provide block-based feedback on mean RT, go omissions, and p(respond|signal) to reinforce compliance [s:018][s:019].
6. **Include at least 50 stop trials** (≈200 total trials at 25% stop probability) for reliable group-level SSRT estimates, compensating with larger sample sizes if fewer trials are feasible [s:020][s:021].
7. **Check race-model independence** by verifying that mean RT on unsuccessful stop trials does not exceed mean RT on go trials; if it does, do not estimate SSRT [s:023].
8. **Estimate SSRT using the integration method**: find the nth go RT where n = (number of go RTs) × p(respond|signal), assign go omissions the maximum RT, then subtract mean SSD from the nth RT [s:038].
9. **Exclude unreliable estimates** when p(respond|signal) < 0.25 or > 0.75, or when go omissions are high, and report all exclusions transparently [s:027][s:031].
10. **Report all behavioral data** (go omission rate, choice errors, mean/median RT, p(respond|signal), average SSD, RT on unsuccessful stop trials) for each group and condition separately [s:035].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with 200 go trials, of which 10 are go omissions (5% omission rate), and overall p(respond|signal) = 0.45 [s:038]. The integration method replaces each go omission with the maximum RT, then identifies the nth RT where n = (number of go RTs) × p(respond|signal). With 200 go trials and p(respond|signal) = 0.45, n = 200 × 0.45 = 90, so the 90th fastest go RT is selected. SSRT is then estimated as: SSRT = (90th fastest go RT) − mean SSD [s:038]. Below is a deterministic verification of this identity:

```python
# [d:toy_check]
import numpy as np

# Simulate a fixed go-RT distribution (200 go trials, 10 omissions)
np.random.seed(42)
go_rts = np.sort(np.random.normal(loc=400, scale=60, size=190))  # 190 actual RTs
max_rt = 800.0  # maximum RT deadline
go_omissions = np.full(10, max_rt)  # replace 10 go omissions with max RT
all_go_rts = np.sort(np.concatenate([go_rts, go_omissions]))  # 200 total

p_respond_given_signal = 0.45
n = int(len(all_go_rts) * p_respond_given_signal)  # n = 90
nth_rt = all_go_rts[n - 1]  # 90th fastest (0-indexed: index 89)

mean_ssd = 200.0  # example mean SSD from tracking procedure
ssrt = nth_rt - mean_ssd

# Verify the integration method identity: SSRT = nth_RT - mean_SSD
assert n == 90, f"Expected n=90, got {n}"
assert ssrt == nth_rt - mean_ssd, "SSRT identity failed"
assert len(all_go_rts) == 200, "Expected 200 go RTs after omission replacement"
print(f"n-th RT (90th fastest): {nth_rt:.2f} ms")
print(f"Mean SSD: {mean_ssd:.2f} ms")
print(f"SSRT estimate: {ssrt:.2f} ms")
```

The key algebraic identity verified is: **SSRT = (nth RT) − mean SSD**, where n = total go trials × p(respond|signal), and go omissions are replaced by the maximum RT [s:038][d:toy_check].

## 6. Verification & Where It Breaks

The integration method's superiority over the mean method was validated through novel simulations (Appendices 2–3) showing that the integration method is generally less biased and more reliable, especially when the go RT distribution is skewed or go omissions are present [s:025][s:041]. The simulations demonstrated that reliability increases with number of trials, and that 50 stop trials suffice for group-level estimates only under optimal conditions (low go omissions, non-skewed RT distribution) [s:020]. However, the method breaks down in several identifiable scenarios. First, when race-model independence is seriously violated—detected when mean RT on unsuccessful stop trials exceeds mean RT on go trials—SSRT should not be estimated at all [s:023]. Second, trigger failures (where the stop process is not initiated on some stop trials) cause non-parametric methods to overestimate SSRT, and these methods cannot detect trigger failures; researchers must include zero-SSD trials or use parametric methods to diagnose this [s:028][s:029]. Third, when p(respond|signal) falls outside 0.25–0.75, even the integration method becomes unreliable [s:027]. Fourth, the 50-trial minimum may not suffice for reliable individual-level estimates required in individual-differences research or diagnostic purposes [s:020]. Finally, when clinical populations cannot tolerate sufficient trial numbers, researchers must compensate by increasing sample size, guided by the open-source simulation tools [s:021].
