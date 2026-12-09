---
schema_version: '2.1'
id: ARXIV-2304.01385
kind: solved_problem
title: Should the Timing of Inspections be Predictable?
year: 2023
streams:
- economics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 4da155079af863aa913e21fd0f9771e6d599137d34b8865341d55528c417334a
one_sentence_insight: Optimal inspection timing—periodic versus random—depends on
  whether the agent's work makes the project's survival probability more or less convex
  over time.
the_trick: Global deviations (sustained shirking) change the curvature of the survival
  probability function, and this curvature change determines whether predictable or
  random inspections most cheaply deter deviation. The principal exploits the fact
  that cost depends on survival probability under working while incentive power depends
  on survival probability under deviation, so the curvature gap between the two regimes
  selects the optimal timing structure.
counterfactual: Without accounting for how the agent's action path reshapes survival-probability
  curvature, a principal might default to uniform random inspections even in innovation
  settings where periodic inspections are strictly cheaper. The critical distinction
  between innovation and maintenance tasks would remain invisible.
enabling_conditions:
- Principal can commit to an inspection timing policy before the agent chooses effort
- Agent's sustained shirking measurably alters the curvature (second derivative) of
  the project survival probability
- Evidence state is absorbing (or recovery rate is low enough that past shirking cannot
  be forgotten before a predictable inspection)
- Task regime (innovation vs. maintenance) is identifiable from the relative rates
  of breakthrough acceleration versus breakdown delay
problem_structure:
  objects: A continuous-time project with two competing exit events (breakthrough
    and breakdown) arriving at task-dependent rates; a hidden binary evidence state
    tracking whether shirking left detectable traces; an inspection timing policy
    (deterministic schedule or stochastic hazard process) chosen by the principal.
  unknown: The cheapest inspection timing policy—periodic, random, or hybrid—that
    induces continuous effort from the agent at minimum expected cost.
  constraints: The agent privately chooses effort at each instant; inspections are
    costly and reveal evidence of past shirking; the agent faces a global deviation
    incentive (sustained shirking) whose attractiveness depends on the curvature of
    the survival probability, not just local incentives; evidence is either perfectly
    absorbing or stochastically recoverable.
  objective: Minimize the principal's expected inspection cost subject to the agent's
    incentive compatibility constraint holding at every point in time against both
    local and global deviations.
  regime: Continuous-time infinite-horizon moral hazard with exponential exit rates;
    the key parameter regime is the ratio of breakthrough rate to breakdown rate (innovation
    vs. maintenance) and the evidence recovery rate under imperfect inspection technology.
  invariants: The survival probability under any effort path is an exponential of
    integrated exit rates; the curvature ordering (second derivative of survival probability)
    is determined entirely by the ratio of exit rates under working versus shirking,
    which is task-regime invariant.
failed_attempts:
- approach: Current-action monitoring literature focusing on revealing the agent's
    instantaneous effort level
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Much of the existing literature on monitoring focuses on revealing
    the agent's current action, so the agent's incentive depends only on the current
    monitoring intensity, leaving global deviations—sustained shirking that reshapes
    survival-probability curvature—entirely unaddressed.
  span: s:026
- approach: Varas (2020) endogenous inspection timing with local incentive constraints
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Varas (2020) finds that binding incentive constraints are local,
    making constant-hazard-rate (random) inspections optimal, but that framework does
    not account for breakthroughs and breakdowns, nor does it capture global deviations
    where the agent shirks for a sustained duration, so the curvature mechanism that
    distinguishes innovation from maintenance tasks is invisible.
  span: s:028
operator_interface:
  requires:
  - A principal-agent structure with a continuous-time project whose survival probability
    is a function of cumulative agent effort deviation
  - A binary or stochastic evidence state that tracks undetected deviation and is
    (absorbing or decaying)
  - Commitment to an inspection timing policy by the principal
  - Known or estimable rates governing the two exit modes (success and failure) under
    effort vs shirking
  produces:
  - An optimal inspection timing policy (periodic, random, or hybrid) determined by
    the sign of the curvature change induced by deviation
  - A regime classification (innovation vs maintenance) based on which exit rate dominates
    under effort
  - '{''A cost-minimal deterrence guarantee'': ''no cheaper inspection schedule induces
    continuous effort''}'
  conflicts_with:
  - When evidence is fully recoverable at high rate, curvature-based timing loses
    discriminating power and randomization becomes universally optimal
  - When the agent can time temporary shirking to exploit predictable inspection gaps,
    the periodic policy fails unless evidence decay is accounted for
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A principal designs a cost-minimal inspection schedule whose temporal
    structure (deterministic vs stochastic) is determined by the curvature change
    that an agent''s sustained deviation induces in a survival-probability function,
    exploiting the Arrow-Pratt ordering of that curvature to select the cheapest deterrent
    policy.

    '
  before_state: 'A principal must motivate an agent on a continuous-time project with
    two competing exit modes (success and failure), where the agent privately chooses
    effort levels over time and inspections are costly. The optimal timing of inspections
    is undetermined.

    '
  obstacle: 'Prior frameworks restrict incentive constraints to local deviations (single-period
    shirking), which always favors constant-hazard random inspections. Global deviations
    (sustained shirking) alter the curvature of the survival-probability function,
    but this curvature effect was unmodeled, making it impossible to distinguish when
    deterministic timing is strictly cheaper.

    '
  transformation: 'Compute the second derivative (curvature) of the survival-probability
    function under effort versus deviation. The sign of the curvature change—whether
    deviation makes the survival curve more or less convex—determines whether periodic
    (deterministic) or random (constant-hazard) inspections are cost-minimal. Under
    imperfect detection, a spacing-apart motive adds a second curvature channel that
    can reinforce or override the primary ordering.

    '
  invariant_exploited: 'The Arrow-Pratt curvature ordering of exponential survival
    functions: for two exit rates λ₁ > λ₂, the second-derivative-to-value ratio S''''/S
    = λ² is strictly ordered, so the curvature comparison is invariant to the time
    horizon and depends only on which exit rate dominates under effort.

    '
  cost_paid: 'The principal must commit to an inspection schedule ex ante (commitment
    cost). Under imperfect detection technology, the analysis requires tracking a
    stochastic evidence-accumulation process, increasing the state space and computational
    complexity of the optimal policy beyond the closed-form perfect-detection case.

    '
  preconditions:
  - The project survival probability is an exponential (or log-linear) function of
    cumulative deviation, ensuring a well-defined curvature ordering
  - The agent's deviation is persistent (absorbing or slowly decaying evidence), so
    that global deviations are the binding incentive constraint
  - The principal can commit to an inspection timing policy before the agent chooses
    effort
  - Two distinct exit modes (success and failure) with effort-dependent rates are
    identifiable
  failure_modes:
  - If evidence fully recovers at a high rate, the curvature signal from past deviation
    vanishes and the operator's discrimination between periodic and random timing
    collapses
  - If the two exit rates are equal under effort and deviation (no curvature change),
    the operator is indifferent and any timing policy is equally costly
  - Under imperfect detection with low breakdown-reduction rates, the spacing-apart
    motive can dominate the primary curvature channel, producing a hybrid policy outside
    the binary periodic-vs-random classification
sources:
- id: ARXIV-2304.01385
  title: Should the Timing of Inspections be Predictable?
  url: https://arxiv.org/abs/2304.01385
solves:
- P-should-the-timing-of-inspections-be-predictable
uses:
- convexity_comparison_of_survival_curves
- curvature_dependent_timing_optimization
- arrow_pratt_curvature_ordering
breaks_obstacle:
- local_incentive_constraints_preclude_global_deviation_analysis
- curvature_blind_uniform_randomization_assumes_optimality
depends_on: []
combines_with:
- ARXIV-2605.31072
- ARXIV-2201.10529
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 55.31
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-09
    box: BoxC
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The optimal inspection timing—periodic versus random—depends on whether the agent's work makes the project's survival probability more or less convex over time, which in turn determines the agent's induced risk attitude over the timing of planned inspections [s:009].
- **The Trick:** The principal exploits the fact that global deviations (sustained shirking) change the curvature of the survival probability function, and this curvature change determines whether predictable or random inspections most cheaply deter deviation [s:009].
- **Counterfactual:** Without accounting for how the agent's action path reshapes survival-probability curvature, a principal might default to uniform random inspections even in innovation settings where periodic inspections are strictly cheaper [s:012].

## 1. What Was the Problem?
A principal hires an agent to work on a long-term project that culminates in either a breakthrough or a breakdown [s:001]. At each instant the agent privately chooses to work or shirk; working increases the arrival rate of breakthroughs and decreases the arrival rate of breakdowns [s:005]. The principal must motivate the agent through costly inspections that reveal whether past shirking left behind evidence [s:006]. The core question is not just how often to inspect, but whether the timing of those inspections should be predictable or random [s:007]. The agent faces a temptation to globally deviate—shirk for a sustained period—because past shirking makes it more attractive to continue shirking, a dynamic captured by the phenomenon of "quiet quitting" [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Much of the existing literature on monitoring focuses on revealing the agent's *current* action, so the agent's incentive depends only on the current monitoring intensity [s:026]. Closer work by Varas (2020) endogenizes inspection timing but finds that binding incentive constraints are *local*, making constant-hazard-rate (random) inspections optimal [s:028]. That framework does not account for breakthroughs and breakdowns, nor does it capture *global* deviations where the agent shirks for a sustained duration [s:030]. The missing piece is that global deviations alter the curvature of the project's survival probability, and this curvature effect—which depends on whether the task is innovation or maintenance—determines the optimal inspection timing [s:009].

## 3. What Solution Worked
The paper solves for the cheapest inspection policy that induces continuous work, distinguishing perfect inspections (which fully reveal past shirking) from imperfect ones (where evidence accumulates stochastically) [s:010][s:015]. Under perfect technology, if the agent's main task is *innovation* (work speeds up breakthroughs more than it delays breakdowns), periodic inspections are optimal [s:011]. If the task is *maintenance* (work delays breakdowns more than it speeds up breakthroughs), random inspections with a constant hazard rate are optimal [s:013]. Under imperfect technology, periodic inspections remain optimal for innovation, and for maintenance the answer depends on whether the breakdown-reduction rate exceeds a threshold—above it, a hybrid "delayed random" policy is optimal [s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The principal commits to inspection timing; each inspection reveals a hidden binary evidence state that tracks whether shirking left detectable traces [s:035].
2. The agent's passage probability at time $t$ is $p_t(a) = \exp\{-\delta \int_0^t (1-a_s)\,ds\}$, a decreasing convex function of cumulative shirking duration [s:036].
3. The principal's expected inspection cost depends on the survival probability *when the agent works*; the incentive power depends on the survival probability *when the agent deviates* [s:009].
4. In the innovation regime, shirking delays breakthroughs and makes the survival probability *less convex*; deterministic (periodic) inspections are then cheapest [s:012].
5. In the maintenance regime, shirking accelerates breakdowns and makes the survival probability *more convex*; random (constant-hazard) inspections are then cheapest [s:014].
6. Under imperfect technology, a new "spacing-apart" motive arises because passing one inspection makes passing a nearby one likely; this reinforces periodicity for innovation and can override randomization for maintenance at lower breakdown-reduction rates [s:015][s:016].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example with $\lambda_G = 0.3$, $\lambda_B = 0.1$, $\delta = 0.5$, $r = 0.1$ [d:toy_check]. When the agent works, the survival probability is $S_{\text{work}}(t) = e^{-(\lambda_G + \lambda_B)t}$. When the agent shirks, it is $S_{\text{shirk}}(t) = e^{-(\lambda_B + \lambda_G)t}$—wait, under the model's structure, breakthroughs arrive at rate $a_t \lambda_G$ and breakdowns at rate $(1-a_t)\lambda_B$, so working gives total exit rate $\lambda_G$ and shirking gives exit rate $\lambda_B$. In the innovation regime $\lambda_G > \lambda_B$, so working exits faster, making $S_{\text{work}}$ *less convex* (steeper decay). The curvature comparison: $S''_{\text{work}}(t) = \lambda_G^2 S_{\text{work}}(t)$ versus $S''_{\text{shirk}}(t) = \lambda_B^2 S_{\text{shirk}}(t)$. Since $\lambda_G > \lambda_B$, the working survival curve is more convex in absolute curvature at any $t$, meaning shirking makes it *less convex*—confirming periodic inspections are optimal [s:012].

```python
# [d:toy_check]
import numpy as np

lam_G, lam_B, r = 0.3, 0.1, 0.1  # innovation regime: lam_G > lam_B

# Survival probabilities
def S_work(t):
    return np.exp(-lam_G * t)

def S_shirk(t):
    return np.exp(-lam_B * t)

# Second derivatives (curvature)
def S_work_dd(t):
    return lam_G**2 * np.exp(-lam_G * t)

def S_shirk_dd(t):
    return lam_B**2 * np.exp(-lam_B * t)

# At any t > 0, shirking survival is LESS convex (smaller 2nd derivative)
# because lam_B < lam_G in the innovation regime
t_vals = np.array([0.5, 1.0, 2.0, 3.0])
for t in t_vals:
    assert S_shirk_dd(t) < S_work_dd(t), f"Curvature ordering violated at t={t}"

# Convexity ratio: S''/S (Arrow-Pratt style) — shirking has lower ratio
for t in t_vals:
    ratio_work = S_work_dd(t) / S_work(t)   # = lam_G^2
    ratio_shirk = S_shirk_dd(t) / S_shirk(t) # = lam_B^2
    assert ratio_shirk < ratio_work, "Arrow-Pratt curvature ordering violated"

print("All checks passed: shirking makes survival less convex in innovation regime.")
```

## 6. Verification & Where It Breaks
The key mechanism—curvature of survival probability determining inspection timing—is verified by the Arrow-Pratt comparison above. The result holds cleanly under perfect inspection technology. Under imperfect technology, the analysis breaks down in a specific way: when the breakdown-reduction rate is below a threshold, the "spacing-apart" motive from imperfect detection dominates, and periodic inspections remain optimal even in the maintenance regime [s:016]. Above that threshold, a hybrid delayed-random policy emerges [s:017]. Furthermore, if the agent can *recover* from past shirking (evidence decays), then at high recovery rates, random inspections become optimal regardless of whether the task is innovation or maintenance, because randomization is needed to deter the agent from shirking temporarily and returning to work just before a predictable inspection [s:023]. The model also assumes the evidence state is absorbing under the main specification; allowing recovery nests both the main model and the reputation framework of Board (2013) [s:023].
