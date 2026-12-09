---
schema_version: '2.1'
id: ARXIV-2002.05936
kind: solved_problem
title: Human Perception of Intrinsically Motivated Autonomy in Human-Robot Interaction
year: 2020
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5ef3805d40fe87f5529be489720b1242f1af2575db93f6248985e13a9aee42d9
one_sentence_insight: A robot driven by intrinsic motivation via predictive information
  maximization is perceived as significantly warmer than a reactive baseline by human
  interaction partners.
the_trick: The robot uses Time-local Predictive Information (TiPI) maximization to
  autonomously generate behavior from sensorimotor contingencies, eliminating the
  need for teleoperation or scripted rules. Two internal neural networks—one generating
  actions from sensor input and one predicting future states—allow the robot to adaptively
  explore its environment, producing behavior that humans interpret as a genuine social
  other with warmth.
counterfactual: Without TiPI, the robot would rely on Wizard-of-Oz teleoperation or
  static scripts, which cannot demonstrate adaptive autonomous behavior and fail to
  elicit the warmth perception observed in the fully autonomous intrinsic-motivation
  condition.
enabling_conditions:
- Fully autonomous robot platform (Sphero BB8) capable of real-time sensorimotor loop
  execution without teleoperation
- TiPI formalism that is universal, task-independent, and computable from the agent's
  subjective perspective without predefined semantics
- Within-subjects user study design with post-interaction validated questionnaires
  measuring the Warmth dimension
- Two internal neural networks (behavior generation and future-state prediction) updated
  online during interaction
problem_structure:
  objects: A robot's sensorimotor state trajectory (past and future sensor readings),
    two internal neural networks mapping sensor input to actions and to predicted
    future states, and human perception ratings on validated social-psychological
    dimensions (Warmth, Competence).
  unknown: Whether intrinsically motivated autonomous behavior generation produces
    measurably different human social perception (specifically Warmth) compared to
    a reactive baseline, and whether the TiPI maximization mechanism can drive sufficiently
    rich behavior in an unconstrained HRI setting.
  constraints: TiPI relies on a Markov assumption that holds only in exceptional cases
    for real-world sensor processes; the approximation assumes small Gaussian noise;
    computational complexity limits the use of agent-centric forward models; psychological
    constructs like fun and challenge lack consensus definitions transferable to robots.
  objective: Demonstrate that a robot maximizing predictive information (mutual information
    between past and future sensor states) is rated as significantly warmer than a
    reactive baseline, establishing intrinsic motivation as a viable driver of social
    presence in HRI.
  regime: Small-sample within-subjects user study (N=24) in a constrained laboratory
    environment with a single embodied robot platform; discrete or low-dimensional
    sensorimotor state space where TiPI approximation is tractable.
  invariants: The mutual information I(S_past; S_future) is non-negative and bounded
    by the marginal entropy of the future state; TiPI reduces to a time-local quantity
    under the Markov assumption; the robot's embodiment and sensorimotor contingencies
    remain fixed across both experimental conditions.
failed_attempts:
- approach: Wizard-of-Oz teleoperation where a human operator controls the robot to
    simulate intrinsic motivation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Teleoperation conflates human operator behavior with robot autonomy,
    making it impossible to determine whether perceived social qualities originate
    from the robot's own adaptive behavior or from the hidden human controller, thus
    confounding the measurement of true autonomous social presence.
  span: s:008
- approach: Scripted or hand-designed questions and comments to make robots appear
    curious
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Hand-designed scripts cannot constitute true autonomy and fail to
    produce the adaptive, context-sensitive behavior needed for genuine social engagement,
    as they lack any mechanism to respond to novel perturbations induced by human
    interaction.
  span: s:007
- approach: Known models of intrinsic motivation requiring agent-centric forward models
    or high computational complexity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Existing intrinsic motivation models face computational complexity
    barriers or require agent-centric forward models that are not easily obtainable
    in real robotic platforms, making them infeasible for deployment in unconstrained
    HRI environments.
  span: s:010
- approach: Direct transfer of psychological concepts like fun and challenge to robot
    behavior definitions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: There is a lack of consensus on concepts like fun and challenge in
    psychology, making it impossible to define unambiguous computational targets for
    robots and introducing confounding ambiguity in both design and evaluation.
  span: s:017
operator_interface:
  requires:
  - A sensorimotor stream yielding discrete or continuous past/future state pairs
  - A Markovian assumption valid over the chosen time window τ
  - An agent-centric forward model capable of predicting future states from past states
  - A nonstationary environment where static scripts fail to maintain engagement
  produces:
  - Adaptive behavior generation driven by sensorimotor contingency maximization
  - Perception of high 'Warmth' and social presence in human observers
  - Task-independent exploration sensitive to embodiment constraints
  conflicts_with:
  - Environments requiring strict teleoperation or predefined semantic rules
  - Systems where the Markov assumption fails even over short time windows
  - Tasks demanding deterministic outcomes rather than exploratory adaptivity
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Maximize the mutual information between past and future observations
    of a dynamic system to drive adaptive behavior generation without external reward
    signals.

    '
  before_state: 'A reactive agent relying on static scripts or teleoperation, lacking
    autonomous adaptivity to environmental contingencies.

    '
  obstacle: 'The inability to define sufficient execution rules for autonomous social
    behavior in unconstrained environments, leading to reliance on human operators.

    '
  transformation: 'Optimize a policy to maximize Time-local Predictive Information
    (TiPI), approximated as the difference between future entropy and conditional
    future entropy given past states.

    '
  invariant_exploited: 'The information-theoretic identity that mutual information
    equals the reduction in uncertainty about future states provided by past states.

    '
  cost_paid: 'Computational overhead of maintaining dual neural networks for prediction
    and generation; approximation error from Markov assumption.

    '
  preconditions:
  - Sensorimotor data stream available for real-time state estimation
  - Validity of the Markov assumption over the selected temporal window
  - Existence of a learnable forward model for state prediction
  failure_modes:
  - Non-Markovian dynamics violating the time-local approximation
  - High computational complexity preventing real-time deployment
  - Lack of consensus on target psychological constructs limiting interpretability
sources:
- id: ARXIV-2002.05936
  title: Human Perception of Intrinsically Motivated Autonomy in Human-Robot Interaction
  url: https://arxiv.org/abs/2002.05936
solves:
- P-human-perception-of-intrinsically-motivated-autonomy-in-
uses:
- predictive-information-maximization
- time-local-markov-approximation
- mutual-information-entropy-difference
- within-subjects-comparative-evaluation
breaks_obstacle:
- teleoperation-dependency-in-autonomous-behavior-generation
- lack-of-consensus-on-psychological-constructs-for-robot-design
depends_on:
- id: ARXIV-1808.08271
  span: s:003
- id: ARXIV-1107.3059
  span: s:003
- id: ARXIV-0912.3599
  span: s:001
- id: W2088049833
  span: s:003
- id: ARXIV-1805.10611
  span: s:001
- id: ARXIV-2007.10976
  span: s:003
combines_with: []
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-00
    box: BoxA
    port: '19000'
    tok_s: 58.48
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Imbuing a robot with a computational model of intrinsic motivation—specifically predictive information maximization—makes it appear as a genuine social other, leading humans to rate its behavior as significantly warmer than a reactive baseline [s:001][s:006][s:002].
- **The Trick:** The study utilizes Time-local Predictive Information (TiPI) to drive a fully autonomous robot, allowing it to adaptively generate behavior based on sensorimotor contingencies rather than relying on teleoperation or scripted rules [s:014][s:030].
- **Counterfactual:** Without the TiPI formalism, the robot would likely rely on "Wizard-of-Oz" teleoperation or static scripts, failing to demonstrate the adaptive "Warmth" perception observed in the autonomous condition [s:008][s:012].

## 1. What Was the Problem?
The challenge in human-robot interaction (HRI) is designing behavior that is engaging yet robust to perturbations induced by human interaction [s:001]. Existing studies often focus on scripted or teleoperated robots that mimic characteristics like intrinsic motivation (IM) to control isolated behavior factors [s:001]. It remains elusive to achieve autonomous, social behavior in an unconstrained environment, as teleoperation is often the state of the art due to the difficulty of defining sufficient execution rules [s:008]. The problem is to determine if a robot driven by an actual intrinsic motivation formalism can appear as a genuine social other and engage human partners without external rewards [s:005][s:009]. Previous approaches either constrained the context to specific tasks or relied on humans teleoperating the robot, limiting the assessment of true autonomous social presence [s:008]. The authors aim to substantiate that IM-based generated behavior affects human perception, specifically the "Warmth" dimension [s:011][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches relied heavily on teleoperation or the "Wizard-of-Oz" model, which remains the state of the art for many HRI studies [s:008]. This reliance exists because defining a sufficient set of execution rules for an HRI task is challenging, even in laboratory settings [s:008]. Existing approaches to keep humans engaged involved hand-designed questions or comments to make robots appear curious, but this does not constitute true autonomy [s:007]. Furthermore, known models of intrinsic motivation often face limitations in computational complexity or require agent-centric forward models that are not easily obtainable [s:010]. There was a lack of consensus on concepts like "fun" and "challenge" in psychology, making it impossible to transfer definitions directly to robots [s:017]. Consequently, there had been no HRI study yet evaluating the perception of intrinsically motivated robots from the perspective of humans using a fully autonomous platform [s:019].

## 3. What Solution Worked
The solution involved a "robotologist" study design where participants interacted with a fully autonomous Sphero BB8 robot [s:001][s:014]. The robot's behavior was generated using Time-local Predictive Information (TiPI) maximization, an information-theoretic formalism [s:014][s:029]. This approach allows the robot to adapt its behavior based on the interaction with the environment and its own embodiment [s:031]. The study compared this intrinsically motivated behavior against a reactive baseline behavior in a within-subjects user study with $N=24$ participants [s:001]. The TiPI approach was chosen because it is universal, task-independent, and can be computed from the agent's subjective perspective without predefined semantics [s:018][s:027]. The robot successfully generated behavior that was rated as having significantly higher "Warmth" compared to the reactive baseline [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The robot utilizes a computational model of intrinsic motivation (IM) to generate behavior, specifically using predictive information maximization [s:001][s:019].
2. The system employs Time-local Predictive Information (TiPI), which approximates PI for nonlinear systems with nonstationary dynamics by considering a time window over the current state and $\tau$ steps back [s:030].
3. Two internal neural networks are updated: one generates behavior from sensor input, and the other predicts future states [s:031].
4. The robot maximizes the mutual information between its past and future sensor states, balancing the predictability of consequences with the variety of sensor input [s:024][s:025].
5. This maximization drives the robot to explore and adapt its behavior based on sensorimotor contingencies, creating "rich exploratory behavior" sensitive to its embodiment [s:026].
6. In the user study, this adaptive behavior generation allowed the robot to appear as a "genuine social other" [s:001].
7. Participants rated the robot's behavior on post-interaction questionnaires, specifically focusing on the "Warmth" dimension [s:002].
8. The analysis showed that the intrinsically motivated robot generated behavior perceived as significantly warmer than the reactive baseline [s:012].

## 5. Concrete Walkthrough / Core Equation
The core equation for Predictive Information (PI) is defined as the mutual information between the past $S_{\text{past}}$ and future $S_{\text{future}}$ of a robot's sensor input [s:035].
$$ I(S_{\text{past}}; S_{\text{future}}) = H(S_{\text{future}}) - H(S_{\text{future}}|S_{\text{past}}) $$
where $H$ denotes the entropy [s:036].
To make this computationally feasible for a robot, the Markov assumption is applied, reducing PI to a time-local quantity (TiPI) conditioned on the state $s_{t-2}$ [s:037][s:040].
$$ I(S_t; S_{t-1}) = H(S_t) - H(S_t|S_{t-1}) $$
The robot uses a function $\psi$ to predict future states $\hat{s}_t$ from past states [s:042].
We verify the calculation of this mutual information (TiPI) for a discrete sensor state using a toy example [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def calculate_tipi(p_joint):
    """
    Calculates Time-local Predictive Information (TiPI) for a discrete variable.
    TiPI = H(Future) - H(Future | Past)
    Equivalent to Mutual Information I(Past; Future).
    
    Args:
        p_joint: 2D numpy array where p_joint[i, j] = P(Past=i, Future=j)
    """
    # Calculate marginal probabilities
    p_past = np.sum(p_joint, axis=1)
    p_future = np.sum(p_joint, axis=0)
    
    # Calculate Entropy of Future H(S_future)
    # H(X) = -sum(p * log2(p))
    # Filter out zeros to avoid log(0) warnings/errors
    p_future_nz = p_future[p_future > 0]
    H_future = -np.sum(p_future_nz * np.log2(p_future_nz))
    
    # Calculate Conditional Entropy H(S_future | S_past)
    # H(Y|X) = -sum(x, y) p(x, y) * log2(p(y|x))
    # p(y|x) = p(x, y) / p(x)
    
    H_cond = 0.0
    for i in range(p_joint.shape[0]):
        if p_past[i] > 0:
            for j in range(p_joint.shape[1]):
                if p_joint[i, j] > 0:
                    p_cond = p_joint[i, j] / p_past[i]
                    H_cond -= p_joint[i, j] * np.log2(p_cond)
                    
    # TiPI = H(Future) - H(Future | Past)
    tipi = H_future - H_cond
    return tipi

# Toy Case: Perfect Correlation (High Predictive Information)
# If Past is 0, Future is 0. If Past is 1, Future is 1.
# P(0,0)=0.5, P(1,1)=0.5. Others 0.
p_joint_perfect = np.array([
    [0.5, 0.0],
    [0.0, 0.5]
])

tipi_perfect = calculate_tipi(p_joint_perfect)

# Theoretical Max Entropy for 2 states is 1 bit.
# H(Future) = 1.0. H(Future|Past) = 0.0. TiPI should be 1.0.
assert np.isclose(tipi_perfect, 1.0), f"Expected 1.0, got {tipi_perfect}"

# Toy Case: Independence (Zero Predictive Information)
# P(Past, Future) = P(Past) * P(Future)
# P(0,0)=0.25, P(0,1)=0.25, P(1,0)=0.25, P(1,1)=0.25
p_joint_indep = np.array([
    [0.25, 0.25],
    [0.25, 0.25]
])

tipi_indep = calculate_tipi(p_joint_indep)

# H(Future) = 1.0. H(Future|Past) = 1.0. TiPI should be 0.0.
assert np.isclose(tipi_indep, 0.0), f"Expected 0.0, got {tipi_indep}"

print(f"Perfect Correlation TiPI: {tipi_perfect:.4f}")
print(f"Independent TiPI: {tipi_indep:.4f}")
```

## 6. Verification & Where It Breaks
The study verified the hypothesis using a within-subjects user study with $N=24$ participants [s:001]. Quantitative analysis of post-interaction questionnaires showed a significantly higher perception of the dimension "Warmth" for the intrinsically motivated robot compared to the reactive baseline [s:002]. The study also found that both robot behaviors appeared similarly competent, ensuring the effect was specific to Warmth [s:015]. However, the TiPI approach relies on the Markov assumption, which only holds true for real-world sensor processes in exceptional cases [s:037]. The approximation assumes small, Gaussian noise [s:030]. The method is also limited by computational complexity and the potential need for agent-centric forward models [s:010]. Future work is needed to confirm if higher perceived Warmth actually leads to more sustained interaction [s:012].
