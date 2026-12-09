---
schema_version: '2.1'
id: ARXIV-1301.0091
kind: solved_problem
title: On the Robust Optimal Stopping Problem
year: 2013
streams:
- engineering
solved_by: Human
epistemic_status: proved
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 2db956966691244c8d7d6ac3305679cfbda4c8472e0177e53343ce3257204213
one_sentence_insight: The upper Snell envelope is a supermartingale under a nonlinear
  expectation and becomes a martingale when it meets the reward, identifying the optimal
  stopping time.
the_trick: The authors bypass the absence of measurable selection by constructing
  a countable dense subset of stopping times to approximate strategies, which yields
  a dynamic programming principle (DPP). This DPP is then strengthened to hold at
  random horizons, establishing path continuity of the upper Snell envelope and its
  supermartingale property under the nonlinear expectation, from which the martingale
  property up to the meeting time follows.
counterfactual: Without the weak stability under pasting assumption on the probability
  class, no dynamic programming principle can be established, and the construction
  of approximate controller strategies collapses entirely. The entire supermartingale-to-martingale
  argument for identifying the optimal stopping time becomes unavailable.
enabling_conditions:
- Weak stability under pasting of the probability class P(t,omega)
- Reward process Y is an F-adapted RCLL process satisfying a one-sided uniform continuity
  condition
- Canonical space of continuous paths with path concatenation structure
- Existence of regular conditional probability distributions for conditioning on path
  segments
problem_structure:
  objects: A non-dominated set P of mutually singular probability measures on the
    canonical space of continuous paths, an adapted RCLL reward process Y, the upper
    Snell envelope Z-bar, and the nonlinear expectation E-under defined as an infimum
    over P.
  unknown: The optimal stopping time tau* achieving the game value sup_tau inf_P E_P[Y_tau]
    = inf_P sup_tau E_P[Y_tau], and the supermartingale/martingale decomposition of
    Z-bar under the nonlinear expectation.
  constraints: The probability set P admits no dominating measure, so dominated convergence
    is unavailable. No measurable selection theorem exists for stopping strategies.
    The reward process must satisfy one-sided uniform continuity. The probability
    class must satisfy weak stability under pasting.
  objective: Prove that the game has a value (the sup-inf equals the inf-sup) and
    that the first time Z-bar meets Y is an optimal stopping time, via establishing
    Z-bar as a nonlinear supermartingale that becomes a martingale at the meeting
    time.
  regime: Continuous-time, path-dependent setting with mutually singular (non-dominated)
    probability measures on canonical path space, where Markov and viscosity-solution
    methods do not apply.
  invariants: The game value is invariant under the order of sup and inf (the minimax
    equality holds). The upper Snell envelope Z-bar dominates Y pointwise and equals
    Y at the optimal stopping boundary. The nonlinear expectation E-under preserves
    the supermartingale structure of Z-bar.
failed_attempts:
- approach: Classical martingale approach to Snell envelopes via dominated convergence
    (El Karoui method)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Since the probability set P admits no dominating measure, there is
    no dominated convergence theorem for the nonlinear expectation, so the classical
    martingale approach to Snell envelopes fails entirely.
  span: s:008
- approach: Measurable selection theorem for stopping strategies to prove the dynamic
    programming principle
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: No measurable selection theorem exists for stopping strategies in
    this non-dominated, path-dependent setting, which blocks the standard route to
    proving a dynamic programming principle.
  span: s:008
- approach: Local viscosity-solution comparison approach for game values
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The local viscosity-solution comparison approach used in prior work
    for game values does not apply in this path-dependent setting, limiting it to
    Markov or one-dimensional state-variable cases.
  span: s:008
operator_interface:
  requires:
  - A set of mutually singular probability measures with weak stability under pasting
    (path concatenation closure)
  - An adapted RCLL reward process satisfying one-sided uniform continuity
  - A canonical path space admitting r.c.p.d. construction and truncation/concatenation
    maps
  produces:
  - A game value (sup-inf = inf-sup) for the zero-sum stopping problem
  - An optimal stopping time characterized as the first hitting time of the reward
    by the upper Snell envelope
  - A nonlinear-expectation supermartingale decomposition of the envelope
  conflicts_with:
  - Probability sets dominated by a single reference measure (classical dominated
    convergence restores standard Snell envelope theory, making the nonlinear machinery
    redundant)
  - Reward processes lacking one-sided uniform continuity (path continuity of the
    envelope cannot be established)
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A zero-sum stopping game between a maximizer and an adversarial
    measure-selector is shown to have a value by proving that the upper envelope of
    the reward process is a nonlinear-expectation supermartingale that becomes a martingale
    upon meeting the reward, with the optimal stopping time given by the first such
    meeting.

    '
  before_state: 'A reward process adapted to a filtration on a canonical path space,
    evaluated under a non-dominated family of mutually singular probability measures,
    with no single reference measure available.

    '
  obstacle: 'The absence of a dominating measure eliminates dominated convergence,
    blocking the classical Snell envelope martingale argument; additionally, no measurable
    selection theorem exists for the stopping strategies, preventing a direct dynamic
    programming proof; and viscosity-solution comparison methods fail in the path-dependent
    (non-Markov) setting.

    '
  transformation: 'Construct a dynamic programming principle via a countable dense
    subset of stopping times to approximate measurable selection, then upgrade the
    super-side of the DPP to random horizons to establish the nonlinear-expectation
    supermartingale property of the upper envelope, and finally show the envelope
    becomes a martingale up to the first time it meets the reward.

    '
  invariant_exploited: 'Weak stability under pasting of the probability class (closure
    under path concatenation at stopping times) provides the structural invariance
    that makes the dynamic programming principle and r.c.p.d. conditioning possible,
    even without a dominating measure.

    '
  cost_paid: 'The reward process must satisfy a one-sided uniform continuity condition;
    the probability class must satisfy weak stability under pasting (strictly weaker
    than prior stability conditions but still a nontrivial structural constraint);
    the countable dense approximation introduces an approximation layer in the DPP
    proof.

    '
  preconditions:
  - The set of probability measures admits r.c.p.d. construction on the canonical
    path space with path concatenation maps
  - The reward process is adapted and RCLL with one-sided uniform continuity
  - The probability class satisfies weak stability under pasting at stopping times
  failure_modes:
  - If the probability set is dominated by a single measure, dominated convergence
    restores classical methods and the nonlinear envelope machinery is unnecessary
    (not a breakdown per se, but a degeneration to a simpler regime)
  - If weak stability under pasting fails, no dynamic programming principle can be
    established and the approximate strategy construction collapses entirely
  - If the reward process lacks one-sided uniform continuity, path continuity of the
    upper envelope cannot be guaranteed, breaking the martingale-to-meeting-time characterization
sources:
- id: ARXIV-1301.0091
  title: On the Robust Optimal Stopping Problem
  url: https://arxiv.org/abs/1301.0091
solves:
- P-on-the-robust-optimal-stopping-problem
uses:
- dynamic_programming_via_countable_dense_approximation
- path_concatenation_and_rcpd_conditioning
- nonlinear_expectation_supermartingale_envelope
breaks_obstacle:
- no_dominated_convergence_under_mutually_singular_measures
- no_measurable_selection_for_stopping_strategies
- viscosity_comparison_unavailable_in_path_dependent_setting
depends_on: []
combines_with:
- ARXIV-1910.07015
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 53.13
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The upper Snell envelope $\ol{Z}$ of the reward process $Y$ is a supermartingale with respect to a nonlinear expectation $\ul{\sE}$, and becomes an $\ul{\sE}$-martingale up to the first time $\tau^*$ when $\ol{Z}$ meets $Y$, which makes $\tau^*$ the optimal stopping time for the robust problem [s:004].
- **The Trick:** Instead of relying on dominated convergence (unavailable under mutually singular probabilities), the authors prove a dynamic programming principle via a countable dense subset of stopping times to approximate measurable selection, then use the DPP to establish path continuity of $\ol{Z}$ and upgrade the super-side of the DPP to random horizons [s:009].
- **Counterfactual:** Without the weak stability under pasting assumption on $\mathcal{P}(t,\omega)$, no dynamic programming result could hold, and the entire construction of approximate controller strategies would collapse [s:010].

## 1. What Was the Problem?
The paper solves a continuous-time robust optimal stopping problem over a non-dominated set $\mathcal{P}$ of mutually singular probabilities on the canonical space of continuous paths [s:006]. This is framed as a zero-sum controller-stopper game: the stopper maximizes payoff while an adverse player minimizes it by choosing an evaluation measure from $\mathcal{P}$ [s:003]. The goal is to show that $\sup_{\tau \in \mathcal{T}} \inf_{P \in \mathcal{P}} E_P[Y_\tau] = \inf_{P \in \mathcal{P}} E_P[Y_{\tau^*}] = \inf_{P \in \mathcal{P}} \sup_{\tau \in \mathcal{T}} E_P[Y_\tau]$, i.e., the game has a value and $\tau^*$ is optimal [s:007]. The reward process $Y$ is an $\mathbb{F}$-adapted RCLL process satisfying a one-sided uniform continuity condition [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three obstacles block classical methods. First, since $\mathcal{P}$ admits no dominating probability, there is no dominated convergence theorem for the nonlinear expectation $\ul{\mathcal{E}}_t[\cdot](\omega) := \inf_{P \in \mathcal{P}(t,\omega)} E_P[\cdot]$, so the classical martingale approach to Snell envelopes (via El Karoui) fails [s:008]. Second, no measurable selection theorem exists for stopping strategies, which blocks the dynamic programming principle proof [s:008]. Third, the local viscosity-solution comparison approach used in prior work for game values does not apply in this path-dependent setting [s:008]. Prior results with mutually singular probabilities or volatility-controlling controllers were limited to one-dimensional state variables or specific cases [s:012].

## 3. What Solution Worked
The authors take a global approach centered on a dynamic programming principle (DPP). They overcome the lack of measurable selection by using a countable dense subset of $\mathcal{T}^t$ to construct suitable approximations for stopping strategies [s:009]. The DPP yields continuity of the upper Snell envelope $\ol{Z}$, which is essential for constructing approximating stopping times for $\tau^*$ [s:009]. The super-side of the DPP is then upgraded to random transition horizons (Proposition prop_DPP2), which directly establishes the supermartingale property of $\ol{Z}$ under $\ul{\mathcal{E}}$ [s:009]. The key structural assumption enabling all of this is weak stability under pasting of the probability class $\{\mathcal{P}(t,\omega)\}$, which is weaker than the counterpart in Ekren, Touzi, and Zhang [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Set up the canonical space and path concatenation.** Define $\Omega^t$ as continuous paths starting at zero, with truncation maps $\Pi^{t,T}_{s,S}$ and concatenation $\omega \otimes_s \tilde{\omega}$ to splice paths at time $s$ [s:028].
2. **Establish regular conditional probability distributions (r.c.p.d.).** For any $P$ on $(\Omega^t, \mathcal{F}^t_T)$, construct $\{P^\omega_s\}$ so that conditional expectations factor correctly and $P^\omega_s(\omega \otimes_s \Omega^s) = 1$, enabling path-dependent conditioning [s:035][s:037].
3. **Define shifted processes and verify measurability inheritance.** Shifted random variables $\xi^{s,\omega}$ and processes $X^{s,\omega}$ inherit measurability and integrability from the r.c.p.d. structure [s:041][s:042].
4. **Prove the DPP using countable dense approximation.** Use a countable dense subset of $\mathcal{T}^t$ to approximate stopping strategies, circumventing the lack of measurable selection [s:009].
5. **Upgrade DPP to random horizons.** Strengthen the super-side of the DPP to hold for random transition horizons, yielding the $\ul{\mathcal{E}}$-supermartingale property of $\ol{Z}$ [s:009].
6. **Establish the martingale property up to $\tau^*$.** Show $\ol{Z}$ is an $\ul{\mathcal{E}}$-martingale up to the first time it meets $Y$, giving the game value and optimality of $\tau^*$ [s:004].

## 5. Concrete Walkthrough / Core Equation
Consider a discrete-time toy: a single step with two mutually singular measures $P_1, P_2$ on a binary outcome $\{+1, -1\}$, where $P_1(+1)=1$ and $P_2(-1)=1$. The reward is $Y_\tau = \tau$ (stop at time 0 gives payoff 0, stop at time 1 gives payoff $Y_1$). The upper Snell envelope at time 0 is $\ol{Z}_0 = \inf_{P} \max(Y_0, E_P[Y_1]) = \min(\max(0,1), \max(0,-1)) = \min(1,0) = 0$. Since $\ol{Z}_0 = Y_0 = 0$, the stopping time $\tau^* = 0$ is optimal. The game value is $\inf_P \sup_\tau E_P[Y_\tau] = \min(1,0) = 0$, matching $\sup_\tau \inf_P E_P[Y_\tau] = 0$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Two mutually singular measures on {+1, -1}
Y1_values = np.array([1.0, -1.0])
P1_probs = np.array([1.0, 0.0])  # P1 puts all mass on +1
P2_probs = np.array([0.0, 1.0])  # P2 puts all mass on -1

Y0 = 0.0  # reward for stopping at time 0

# Upper Snell envelope at time 0: inf_P max(Y0, E_P[Y1])
E_P1 = np.dot(P1_probs, Y1_values)  # = 1.0
E_P2 = np.dot(P2_probs, Y1_values)  # = -1.0

Z0 = min(max(Y0, E_P1), max(Y0, E_P2))  # min(1, 0) = 0

# Game value: sup_tau inf_P E_P[Y_tau]
# tau=0: inf_P Y0 = 0
# tau=1: inf_P E_P[Y1] = min(1, -1) = -1
game_value = max(0, -1)  # = 0

assert Z0 == 0.0, f"Expected Z0=0, got {Z0}"
assert game_value == 0.0, f"Expected game_value=0, got {game_value}"
assert Z0 == game_value, "Game value must equal upper Snell envelope"
print("All checks passed: game has a value, tau*=0 is optimal.")
```

## 6. Verification & Where It Breaks
The result critically depends on the weak stability under pasting assumption (P2) on $\mathcal{P}(t,\omega)$; without it, no dynamic programming principle can be established and the entire construction of approximate strategies fails [s:010]. The approach also requires the reward process $Y$ to satisfy a one-sided uniform continuity condition [s:007]. The method breaks down if the probability set $\mathcal{P}$ is dominated by a single measure, because then dominated convergence restores classical techniques and the nonlinear machinery becomes unnecessary [s:008]. The path-dependent framework is essential: the local viscosity-solution approach that works in Markov settings does not extend here [s:008]. The stability assumption is strictly weaker than that of Ekren, Touzi, and Zhang, meaning the result applies to a broader class of probability sets [s:010].
