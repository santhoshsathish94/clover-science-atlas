---
schema_version: '2.1'
id: ARXIV-2504.21060
kind: solved_problem
title: 'Construct to Commitment: The Effect of Narratives on Economic Growth'
year: 2025
streams:
- economics
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: ce9ba3e6087ec38f70969cc309d48fb90163b23decff3cf608e207155905a38c
one_sentence_insight: Government narratives become sustained growth pillars by evolving from framing devices
  into credible commitments that shape market expectations and channel resources into R&D.
the_trick: The authors formalize policy execution as a dynamic Bayesian game where narrative precision
  and local implementation consistency serve as dual observable cost signals, enabling market participants
  to perform Bayesian updating of government credibility over time. This continuous signaling mechanism
  replaces the discrete-event view of policy implementation, capturing how information asymmetry between
  central and local governments is gradually resolved through repeated interaction.
counterfactual: Without the dynamic signaling mechanism, policy implementation would be treated as a one-time
  discrete event rather than a continuous process, failing to capture how signal transmission and cognitive
  biases drive long-term economic growth. The transition from initial framing to endogenous growth commitment
  would remain unexplained.
enabling_conditions:
- Market participants are risk-neutral and use linear mapping for belief updates
- Central government can credibly set narrative precision and monitoring intensity as observable signals
- Local governments face resource constraints and penalties for deviation from central narrative
- Construct phase achieves widespread societal acceptance before transition to Commitment
- Policy credibility is updated recursively via Bayesian learning rather than assumed fixed
problem_structure:
  objects: Three-player dynamic Bayesian game with Central Government (incumbent), Local Governments (implementers),
    and Market Participants (Believers, Rational Participants, Skeptics). State variables include narrative
    precision p_t, implementation consistency c_t, monitoring intensity m_t, and credibility belief theta_t.
  unknown: The dynamic trajectory of government credibility theta_t as perceived by market participants,
    and the conditions under which narratives transition from Construct to Commitment phase to drive sustained
    TFP growth.
  constraints: Local governments face resource constraints kappa_c,t and penalties for deviation from
    central narrative. Market participants are risk-neutral with linear belief mapping. Skeptics respond
    sluggishly and their proportion declines as consistency increases. Information asymmetry exists between
    central and local governments.
  objective: Explain how policy narratives endogenously transform into long-term growth drivers through
    social cognitive consensus, maximizing sustained total factor productivity improvements via institutionalized
    R&D investment.
  regime: Multi-period dynamic regime with continuous narrative dissemination and cognitive internalization,
    operating under bounded rationality with information asymmetry between government tiers and market
    participants.
  invariants: The belief update follows theta_{t+1} = theta_t + eta*(c_t * p_t - theta_t), anchoring credibility
    evolution to the product of observable signals. The three-phase progression (Narrative → Construct
    → Commitment) is structurally ordered, with each phase institutionalizing the previous one.
failed_attempts:
- approach: Dynamic Stochastic General Equilibrium (DSGE) models
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: DSGE models rely on strict rational expectations and fail to address real-world complexities
    such as cognitive and decision-making biases under bounded rationality. Even when cognitive discounting
    is incorporated, the origins and formation mechanisms of these biases remain understudied, and the
    approach increases model complexity without resolving linear approximation limitations.
  span: s:007
- approach: Difference-in-Differences (DID) and Regression Discontinuity Design (RDD)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These ex-post evaluation methods focus predominantly on final outcomes while neglecting
    dynamic mechanisms and implementation processes. They cannot capture critical elements such as signal
    transmission and expectation management during the interim implementation process, missing how policy
    narratives transform into long-term growth drivers through social cognitive consensus.
  span: s:008
operator_interface:
  requires:
  - A sender with private type (credibility) observable only through noisy signals
  - At least one receiver performing sequential Bayesian updating on a scalar belief state
  - Dual observable signal channels whose product or combination carries type information
  - Bounded adjustment speed parameter governing belief update rate
  produces:
  - A recursively updated scalar credibility belief converging toward signal-consistent fixed point
  - Endogenous transition from transient framing to institutionalized commitment when belief exceeds threshold
  conflicts_with:
  - When receiver population is dominated by non-updating agents (pure skeptics with zero responsiveness)
  - When signal channels are fully uncorrelated with sender type (pure noise)
  - When risk-neutrality assumption is violated and agents apply nonlinear or ambiguity-averse decision
    rules
operator_card:
  operator_class: game_theoretic_or_mechanism_design
  abstract_form: 'A multi-agent dynamic game in which a principal emits two correlated precision signals
    through an intermediary agent to a set of heterogeneous receivers, who perform recursive Bayesian
    updating of a scalar credibility belief, thereby converting a one-shot framing event into a sustained
    equilibrium commitment via institutionalized feedback.

    '
  before_state: 'A principal holds a private type (credibility θ) unknown to receivers; receivers hold
    diffuse or fixed priors; intermediary agents face resource constraints and incentive misalignment;
    no mechanism exists to propagate type information through noisy, multi-stage channels.

    '
  obstacle: 'Information asymmetry between the principal and receivers, compounded by intermediary deviation
    risk, prevents receivers from forming accurate beliefs; static equilibrium models (rational expectations)
    cannot capture the sequential, signal-dependent belief formation needed to sustain long-horizon coordination.

    '
  transformation: '(1) Principal chooses signal precision p_t and monitoring intensity m_t. (2) Intermediary
    observes these and selects implementation consistency c_t, trading off resource cost κ against deviation
    penalties. (3) Receivers observe (p_t, c_t) and update belief via θ_{t+1} = θ_t + η(c_t · p_t − θ_t),
    a linear Bayesian correction toward the signal-product fixed point. (4) When θ_t converges above an
    institutionalization threshold, the policy becomes a self-reinforcing commitment that endogenously
    raises long-run productivity.

    '
  invariant_exploited: 'The multiplicative signal structure c_t · p_t acts as a sufficient statistic for
    the principal''s type, allowing receivers to collapse a two-dimensional signal space into a single
    scalar belief update; the linear feedback form guarantees a unique fixed point at θ* = c_t · p_t under
    constant signals, providing a contraction toward the true type.

    '
  cost_paid: 'Assumes risk-neutral receivers and linear belief mapping (ignoring ambiguity aversion and
    higher-order beliefs); requires sustained signal consistency over many periods (cost of prolonged
    monitoring m_t); intermediary compliance cost κ_{c,t} grows with required implementation fidelity;
    model complexity scales with agent heterogeneity (believers, rational, skeptics).

    '
  preconditions:
  - Principal can credibly commit to a signal precision level and monitoring regime
  - Intermediary faces bounded but non-zero cost for deviation from principal's narrative
  - Receiver population includes a non-trivial fraction of Bayesian updaters (rational participants)
  - Signal channels (p_t, c_t) are at least partially correlated with the principal's true type
  - Adjustment speed η is positive and bounded (0 < η ≤ 1)
  failure_modes:
  - If η is too small, belief converges too slowly and the commitment window closes before institutionalization
  - If intermediary deviation cost is negligible, c_t carries no information and the signal product degenerates
    to noise
  - If receiver population is dominated by non-updating skeptics, aggregate belief never shifts regardless
    of signal quality
  - Nonlinear or ambiguity-averse receiver decision rules break the linear update formula, potentially
    causing belief oscillation or divergence
  - If the narrative fails to achieve widespread societal acceptance during the Construct phase, the transition
    to Commitment never triggers and the mechanism stalls as a transient framing event
sources:
- id: ARXIV-2504.21060
  title: 'Construct to Commitment: The Effect of Narratives on Economic Growth'
  url: https://arxiv.org/abs/2504.21060
solves:
- P-construct-to-commitment-the-effect-of-narratives-on-econ
uses:
- bayesian-belief-updating
- multi-agent-signaling-game
- recursive-feedback-loop
breaks_obstacle:
- static-rational-expectations-blindness
- outcome-only-evaluation-blindness
- information-asymmetry-market-failure
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-03
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 53.89
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Government-led narratives evolve from a framing mechanism ("Construct") into a sustainable pillar for growth ("Commitment") by shaping market expectations, institutionalizing investment incentives, and channeling resources into R&D for sustained TFP improvements [s:004].
- **The Trick:** The authors formalize the NCC framework as a dynamic Bayesian game where narrative precision ($p_t$) and local implementation consistency ($c_t$) serve as dual cost signals, allowing market participants to perform Bayesian updating of government credibility ($\theta_t$) to overcome information asymmetry between central and local governments [s:031][s:032].
- **Counterfactual:** Without this dynamic signaling mechanism, policy implementation would remain a discrete event rather than a continuous process, failing to capture how signal transmission and cognitive biases drive long-term economic growth [s:006].

## 1. What Was the Problem?
The central problem is understanding how government-led narratives transition from initial framing to sustainable growth pillars, a process where complex dynamic interactions among central intentions, local implementation, and market expectations remain underexplored [s:005]. Traditional economic approaches fail to capture the continuous dynamic process of communication and cognition required for policy implementation [s:006]. Specifically, despite central industrial policies emphasizing upgrading, regions often struggle with persistent overcapacity and structural supply-demand mismatches because the crux lies in the implementation process rather than the optimality of policy design [s:005]. The authors argue that policy execution is not a discrete event but a continuum of narrative dissemination and cognitive internalization [s:009]. This gap prevents understanding how narratives influence the cognitive frameworks of market participants to achieve sustainable long-term growth [s:009]. The problem necessitates a framework that examines the progression from initial articulation to endogenous transformation of policies into growth drivers [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Ex-ante approaches like Dynamic Stochastic General Equilibrium (DSGE) models get stuck because they rely on strict rational expectations and fail to address real-world complexities such as cognitive and decision-making biases under bounded rationality [s:007]. While recent advancements incorporate "cognitive discounting," the origins and formation mechanisms of these biases remain understudied, and incorporating them increases model complexity without resolving linear approximation limitations [s:007]. Ex-post evaluation methods like Difference-in-Differences (DID) and Regression Discontinuity Design (RDD) focus predominantly on final outcomes while neglecting dynamic mechanisms and implementation processes [s:008]. For instance, DID might identify positive effects of subsidies but fails to analyze deviations in local government interpretations or how narratives gradually shape market expectations [s:008]. These methods cannot capture critical elements such as signal transmission and expectation management during the interim implementation process [s:006]. Consequently, they miss the mechanism by which policy narratives transform into long-term growth drivers through social cognitive consensus [s:009].

## 3. What Solution Worked
The solution is the "Narratives-Construct-Commitment" (NCC) framework, which conceptualizes policy execution as a dynamic continuum of narrative dissemination and cognitive internalization [s:009]. The framework consists of three dimensions: **Narrative** provides the foundational macro-level vision; **Construct** systematizes narratives to shape specific expectations and stabilize cognition; and **Commitment** institutionalizes these narratives into stable beliefs and endogenous growth drivers [s:015]. To formalize this, the authors introduce a recursive structure model as a dynamic Bayesian game between Central Government, Local Governments, and Market Participants [s:031]. This model treats narrative precision ($p_t$) and implementation consistency ($c_t$) as dual signals of government type (governance capability) [s:032]. Market participants use Bayesian updating to correct beliefs about government credibility ($\theta_t$) based on these signals, avoiding market failure caused by information asymmetry [s:032]. This approach integrates ex-ante expectation formation with ex-post causal effects to reveal how narratives influence economic decisions [s:009].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The Central Government acts as the incumbent and determines narrative precision ($p_t$) and monitoring intensity ($m_t$) to convey policy objectives and supervise execution [s:033][s:034].
2. Local Governments observe these choices and decide on policy implementation consistency ($c_t$), balancing resource constraints ($\kappa_{c,t}$) against penalties for deviation from the central narrative [s:036][s:037].
3. Market Participants (including Believers, Rational Participants, and Skeptics) observe the signals ($p_t, c_t$) and dynamically update their belief regarding policy credibility ($\theta_t$) [s:038].
4. The belief update follows the rule $\theta_{t+1}=\theta_t+\eta(c_tp_t-\theta_t)$, where Rational Participants adjust investment based on this updated credibility [s:038][s:040].
5. Successful Construct leads to widespread societal acceptance, allowing policies to enter the Commitment phase where they become institutionalized components of fiscal allocation and legal regulations [s:014].
6. This institutionalization reduces uncertainty for enterprises, increasing the expected rate of return for innovation and enhancing willingness for long-term R&D investment [s:027].
7. The sustained and stable policy commitment endogenously increases the long-term productivity growth of the economy, successfully implementing policy narratives as growth commitments [s:027].

## 5. Concrete Walkthrough / Core Equation
We verify the belief update mechanism for Rational Participants using the core equation provided in the text: $\theta_{t+1}=\theta_t+\eta(c_tp_t-\theta_t)$ [s:038].
Consider a scenario where the government credibility $\theta_t$ starts at $0.5$.
The narrative precision $p_t$ is set to $0.8$, and the local implementation consistency $c_t$ is $0.9$.
The adjustment speed parameter $\eta$ is $0.2$.
The product of signals is $c_t \times p_t = 0.9 \times 0.8 = 0.72$.
The update term is $\eta(c_tp_t - \theta_t) = 0.2 \times (0.72 - 0.5) = 0.2 \times 0.22 = 0.044$.
The new credibility $\theta_{t+1}$ should be $0.5 + 0.044 = 0.544$.

```python
# [d:toy_check]
import numpy as np

# Parameters from the model description [s:038]
theta_t = 0.5
p_t = 0.8
c_t = 0.9
eta = 0.2

# Calculate the update based on the formula: theta_{t+1} = theta_t + eta * (c_t * p_t - theta_t)
signal_product = c_t * p_t
update_term = eta * (signal_product - theta_t)
theta_t_plus_1 = theta_t + update_term

# Verify the result
expected_theta = 0.544
assert np.isclose(theta_t_plus_1, expected_theta), f"Expected {expected_theta}, but got {theta_t_plus_1}"
print(f"Updated Credibility: {theta_t_plus_1}")
```

## 6. Verification & Where It Breaks
The authors verify the framework using the Innovation-Driven Development Strategy (IDDS) issued in 2016 as an empirical case [s:010]. They employ high-frequency financial market data and local projection methods to analyze how initial policy narratives anchor market expectations (Construct) and transform into credible commitments [s:010]. The findings show that credible narratives institutionalize investment incentives and channel resources into R&D, facilitating sustained improvements in total factor productivity (TFP) [s:004]. The model relies on the assumption that market participants are risk-neutral and use linear mapping for belief updates [s:038]. If the assumption of risk neutrality fails, or if the linear mapping does not capture the complexity of market psychology, the belief update mechanism might not hold [s:038]. Additionally, the model assumes Skeptics respond sluggishly and their proportion declines as consistency increases; if Skeptics become more active or adapt differently, the aggregate investment dynamics could shift [s:042]. The framework also assumes that Construct successfully achieves widespread societal acceptance; if the narrative fails to build consensus, the transition to Commitment does not occur [s:014].
