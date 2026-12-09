---
schema_version: '2.1'
id: ARXIV-2002.10072
kind: solved_problem
title: Reconfigurable Intelligent Surface Assisted Multiuser MISO Systems Exploiting Deep Reinforcement
  Learning
year: 2020
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: eea3768cd367f3187a10e3eec8a61fa03d81dae60dc1c94ef94f202db2f2b72f
one_sentence_insight: A DDPG agent jointly optimizes base-station beamforming and RIS phase shifts in
  continuous space without explicit channel models, achieving near-optimal multiuser sum rate through
  model-free trial-and-error learning.
the_trick: Instead of alternating between beamforming and phase-shift subproblems, the DDPG actor-critic
  network outputs both the transmit beamforming matrix and the RIS phase-shift vector simultaneously as
  a single continuous action. The critic evaluates the state-action value using the ergodic sum rate as
  reward, and the actor updates its policy via the deterministic policy gradient, allowing both variable
  sets to co-adapt without iterative decomposition or full instantaneous CSI at every step.
counterfactual: Without DRL, exhaustive search over the continuous joint beamforming-and-phase-shift space
  is computationally infeasible for large antenna and element counts, and alternating optimization converges
  slowly to suboptimal solutions while demanding full instantaneous CSI at every iteration.
enabling_conditions:
- Perfect channel state information available at both the base station and the RIS
- Frequency-flat fading with lossless reflection (unit-modulus phase shifts)
- Continuous action space compatible with DDPG actor-critic architecture
- Experience replay buffer and batch normalization to stabilize training against temporal correlations
problem_structure:
  objects: A complex-valued transmit beamforming matrix G (M antennas × K users), a diagonal unit-modulus
    phase-shift matrix Φ (N RIS elements), cascaded channel matrices H₁ (BS-to-RIS) and h_{k,2} (RIS-to-user),
    and the composite effective channel h_eff = h_{k,2}^T Φ H₁.
  unknown: The joint optimal beamforming matrix G and RIS phase-shift matrix Φ that maximize the multiuser
    ergodic sum rate.
  constraints: Total transmit power constraint ‖G‖_F² ≤ P_t; each RIS element satisfies unit-modulus |φ_n|
    = 1 with continuous phase φ_n ∈ [0, 2π); multiuser interference couples the beamforming and phase-shift
    variables into a non-convex landscape.
  objective: Maximize the ergodic sum rate C = Σ_k log₂(1 + ρ_k) where ρ_k is the SINR of user k, subject
    to the transmit power budget.
  regime: Finite-dimensional multiuser MISO downlink with blocked direct links, operating under frequency-flat
    fading and perfect CSI at transmitter and RIS.
  invariants: The unit-modulus constraint on each RIS element is preserved throughout; the total transmit
    power never exceeds P_t; the composite channel structure h_eff = h_{k,2}^T Φ H₁ remains bilinear in
    the optimization variables.
failed_attempts:
- approach: Alternating optimization for single-user RIS-MISO systems
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Alternating optimization iteratively fixes one variable block and optimizes the other,
    which converges slowly to suboptimal solutions because the joint optimization over beamforming and
    phase shifts is inherently non-convex and the two subproblems are tightly coupled through multiuser
    interference.
  span: s:008
- approach: Zero-forcing beamforming combined with stochastic gradient descent or sequential fractional
    programming for phase-shift design
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: These methods require full up-to-date channel state information and sophisticated mathematical
    formulations at every iteration, and they produce only suboptimal solutions because the joint continuous
    optimization landscape is non-convex with many local optima.
  span: s:009
- approach: Semi-definite relaxation with alternating optimization to minimize transmit power under SINR
    constraints
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Semi-definite relaxation introduces computational overhead that scales poorly with problem
    size, and the alternating optimization loop still requires full instantaneous CSI at each iteration
    while yielding suboptimal solutions due to the relaxation gap.
  span: s:009
- approach: Deep learning alternatives using offline prediction from labeled sample libraries
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Pure supervised deep learning approaches demand exhaustive labeled sample libraries generated
    by classical algorithms and cannot adapt when the wireless environment changes, making them brittle
    in dynamic deployment scenarios.
  span: s:010
operator_interface:
  requires:
  - A composite decision variable formed by cascading a controllable linear map with a constrained diagonal
    unit-modulus map, yielding a non-convex joint optimization landscape
  - A scalar or vector reward signal computable from the environment state without requiring a differentiable
    analytical model of the objective
  - Continuous action space of dimensionality proportional to the total number of decision variables (beamforming
    entries plus phase-shift angles)
  - Sufficient episode length and transition diversity for experience replay to decorrelate temporally
    adjacent samples
  produces:
  - A near-optimal joint policy mapping observed state to continuous action (beamforming matrix and phase-shift
    vector) that maximizes cumulative discounted reward without explicit channel modeling
  - '{''Model-free adaptability'': ''the learned policy can track slow environmental drift without re-deriving
    analytical solutions''}'
  conflicts_with:
  - Systems requiring certified global optimality (DDPG converges to local optima with no global guarantee)
  - Regimes where the reward signal is sparse or delayed beyond the experience replay buffer horizon
  - Settings where the passive element count N is so large that the continuous action dimension exceeds
    practical neural network capacity
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A model-free actor-critic reinforcement learning agent amortizes the solution of a non-convex
    joint continuous optimization problem—where the decision variable is a concatenation of an unconstrained
    linear map and a diagonal unit-modulus map—into a single neural network policy trained by trial-and-error
    interaction with a scalar-reward environment.

    '
  before_state: 'A joint optimization problem over two coupled variable blocks (one unconstrained, one
    constrained to unit modulus) whose objective is a non-convex function of their product, with no tractable
    closed-form solution and no efficient alternating scheme that guarantees near-optimality in a model-free
    setting.

    '
  obstacle: 'The multiplicative coupling between the two variable blocks creates a non-convex landscape
    riddled with local optima; classical alternating optimization requires full instantaneous state information
    at every iteration and still yields suboptimal solutions, while exhaustive search over the continuous
    joint space is computationally intractable at scale.

    '
  transformation: 'Reformulate the joint optimization as a deterministic sequential decision problem:
    an actor network maps the observed state to a continuous action encoding both variable blocks simultaneously,
    a critic network approximates the state-action value function via temporal-difference learning with
    experience replay and soft target synchronization, and the actor is updated via the deterministic
    policy gradient to maximize cumulative discounted reward.

    '
  invariant_exploited: 'The Bellman optimality principle permits decomposing the long-horizon joint optimization
    into a sequence of one-step temporal-difference targets, allowing stochastic gradient updates on the
    actor and critic without requiring the objective to be convex or differentiable in closed form.

    '
  cost_paid: '(1) No global optimality guarantee—convergence to local optima is possible; (2) substantial
    offline training compute (neural network forward/backward passes over many episodes); (3) requires
    perfect state observation at inference time; (4) neural network approximation error introduces suboptimality
    relative to the true optimum; (5) hyperparameter sensitivity (learning rates, target synchronization
    rates, network width) demands careful tuning.

    '
  preconditions:
  - The decision variable decomposes into a product of a freely optimizable block and a constrained block
    (e.g., unit-modulus diagonal), creating multiplicative non-convexity
  - A scalar reward reflecting system performance is computable online from the environment at each time
    step
  - The state (channel or environment observation) is available to the agent at inference time with sufficient
    fidelity
  - The action space is continuous and of manageable dimensionality for neural network approximation
  failure_modes:
  - If the environment is highly non-stationary on a timescale faster than the agent's adaptation rate,
    the learned policy becomes stale and performance degrades
  - If the reward signal is sparse or dominated by noise, temporal-difference learning fails to propagate
    useful gradients to the actor
  - If the number of constrained elements grows very large, the continuous action dimension exceeds the
    representational capacity of the actor network, causing approximation collapse
  - If perfect state information is unavailable (e.g., estimation error in the constrained block's channel),
    the policy operates on corrupted inputs and the achieved performance falls below the model-based optimum
sources:
- id: ARXIV-2002.10072
  title: Reconfigurable Intelligent Surface Assisted Multiuser MISO Systems Exploiting Deep Reinforcement
    Learning
  url: https://doi.org/10.1109/jsac.2020.3000835
solves:
- P-reconfigurable-intelligent-surface-assisted-multiuser-mi
uses:
- successive-convex-approximation
breaks_obstacle:
- nonconvex-joint-continuous-discrete-optimization
- model-free-adaptation-under-environment-shift
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4e87de21d45b
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.33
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
    exec_on: eng-06
    box: BoxB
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

- **One-Sentence Insight:** A reconfigurable intelligent surface (RIS) with $N$ passive reflecting elements can replace a costly massive-MIMO base station, but jointly optimizing the BS transmit beamforming matrix $\mathbf{G}$ and the RIS phase-shift matrix $\mathbf{\Phi}$ to maximize multiuser sum rate is a non-convex problem that deep deterministic policy gradient (DDPG) reinforcement learning solves without explicit channel models or alternating optimization [s:002][s:012].
- **The Trick:** Instead of iteratively fixing one variable and optimizing the other, the DDPG actor-critic network outputs both $\mathbf{G}$ and $\mathbf{\Phi}$ simultaneously as a single continuous action, trained by observing the ergodic sum rate as an instant reward through trial-and-error interaction with the environment [s:015].
- **Counterfactual:** Without DRL, exhaustive search over the continuous beamforming and phase-shift space is computationally impossible for large-scale networks, and alternating optimization yields only suboptimal solutions that converge slowly and require full instantaneous CSI at every iteration [s:027].

## 1. What Was the Problem?

A base station with $M$ antennas serves $K$ single-antenna users in the downlink, but the direct BS-to-user links are completely blocked, so all signals must reach users via reflection off an RIS equipped with $N$ nearly passive reflecting elements [s:019]. The composite channel from BS to user $k$ is $\mathbf{h}_{k,2}^T \mathbf{\Phi} \mathbf{H}_1$, which suffers severe signal loss without compensation at the RIS [s:024]. The goal is to jointly design the transmit beamforming matrix $\mathbf{G} \in \mathbb{C}^{M \times K}$ at the BS and the diagonal phase-shift matrix $\mathbf{\Phi} = \mathrm{diag}[\phi_1, \ldots, \phi_N]$ at the RIS to maximize the ergodic sum rate $C = \sum_{k=1}^{K} \log_2(1 + \rho_k)$ subject to a total transmit power constraint $\|\mathbf{G}\|_F^2 \leq P_t$ [s:025][s:026]. Each phase shift satisfies $|\phi_n| = 1$ with $\varphi_n \in [0, 2\pi)$, making the optimization landscape continuous and non-convex due to multiuser interference coupling [s:023][s:027].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Most prior work on RIS-assisted MISO systems focused on single-user scenarios, using alternating optimization to iteratively solve for transmit beamforming with fixed phase shifts, then phase shifts with fixed beamforming, until convergence [s:008][s:027]. For multiuser MISO systems, existing methods relied on zero-forcing beamforming combined with stochastic gradient descent or sequential fractional programming for phase-shift optimization, or semi-definite relaxation with alternating optimization to minimize total transmit power under SINR constraints [s:009]. These approaches all require full up-to-date channel state information and sophisticated mathematical formulations, and they produce only suboptimal solutions because the joint optimization over $\mathbf{G}$ and $\mathbf{\Phi}$ is inherently non-convex [s:027]. Deep learning alternatives can reduce computation time through offline prediction but demand exhaustive labeled sample libraries generated by classical algorithms, and they cannot adapt when the wireless environment changes [s:010][s:014].

## 3. What Solution Worked

The paper formulates the joint beamforming and phase-shift design as a model-free deep reinforcement learning problem solved by DDPG, which natively handles continuous state and action spaces [s:012][s:015]. The DRL agent observes the current channel state, outputs a continuous action encoding both $\mathbf{G}$ and $\mathbf{\Phi}$, receives the ergodic sum rate as an instant reward, and iteratively adjusts its neural network parameters to maximize cumulative discounted reward [s:015][s:028]. The DDPG architecture uses an actor network to approximate the continuous action policy and a critic network to approximate the state-action value function $Q(s, a)$, with target networks synchronized at a slower rate to stabilize training [s:037][s:038][s:039]. Experience replay with a buffer of past transitions decorrelates temporally adjacent samples, and batch normalization at hidden layers enables higher learning rates and reduces sensitivity to initialization [s:034][s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **System setup:** The BS has $M$ antennas, the RIS has $N$ reflecting elements, and $K$ single-antenna users receive signals only via the RIS-reflected path $\mathbf{h}_{k,2}^T \mathbf{\Phi} \mathbf{H}_1$, with perfect CSI assumed available at both BS and RIS [s:019][s:021].
2. **State definition:** The state $s^{(t)}$ at each time step encodes the current channel observations, which are whitened before being fed into the neural networks to remove inter-entry correlations that would degrade function approximation [s:042].
3. **Action definition:** The action $a^{(t)}$ is a continuous vector encoding entries of the beamforming matrix $\mathbf{G}$ and the phase shifts $\varphi_n$ of the RIS, output directly by the actor network without requiring a separate maximization over $Q$ [s:037].
4. **Reward definition:** The instant reward $r^{(t)}$ is the ergodic sum rate $C = \sum_k \log_2(1 + \rho_k)$, which directly measures system performance and drives the agent toward maximizing throughput [s:015][s:026].
5. **Critic update:** The training critic network minimizes the temporal-difference loss by computing the gradient $\Delta_{\theta_c^{(\text{train})}} \ell(\theta_c^{(\text{train})})$ using the target critic's estimate of future discounted reward, with target parameters updated at a slower rate $\tau_c$ [s:038][s:040].
6. **Actor update:** The training actor network updates its parameters $\theta_a^{(\text{train})}$ via the deterministic policy gradient $\Delta_a q(\theta_c^{(\text{target})} | s^{(t)}, a) \cdot \Delta_{\theta_a^{(\text{train})}} \pi(\theta_a^{(\text{train})} | s^{(t)})$, ensuring actions move in the direction that increases the $Q$ value [s:039].
7. **Target synchronization:** Both target networks are updated as soft copies of their training counterparts using interpolation rates $\tau_c$ and $\tau_a$, providing stable learning targets that change gradually [s:040].
8. **Experience replay:** A buffer stores past transitions $(s^{(t)}, a^{(t)}, r^{(t+1)}, s^{(t+1)})$ and the network trains on randomly sampled mini-batches, breaking temporal correlations that would otherwise reduce randomness and slow convergence [s:034].

## 5. Concrete Walkthrough / Core Equation

Consider a minimal system with $M = 2$ BS antennas, $K = 1$ user, and $N = 3$ RIS elements to verify the composite channel and received signal model from equation (1)–(3) of the paper [d:toy_check]. The BS-to-RIS channel is $\mathbf{H}_1 \in \mathbb{C}^{3 \times 2}$, the RIS-to-user channel is $\mathbf{h}_{1,2} \in \mathbb{C}^{3 \times 1}$, and the beamforming vector is $\mathbf{g}_1 \in \mathbb{C}^{2 \times 1}$. The RIS phase-shift matrix is $\mathbf{\Phi} = \mathrm{diag}(\phi_1, \phi_2, \phi_3)$ with $|\phi_n| = 1$. The received signal at the user is $y_1 = \mathbf{h}_{1,2}^T \mathbf{\Phi} \mathbf{H}_1 \mathbf{g}_1 x + w_1$, and the SINR is $\rho_1 = |\mathbf{h}_{1,2}^T \mathbf{\Phi} \mathbf{H}_1 \mathbf{g}_1|^2 / \sigma_n^2$ [s:022][s:025]. We verify that the effective channel $\mathbf{h}_{\text{eff}} = \mathbf{h}_{1,2}^T \mathbf{\Phi} \mathbf{H}_1$ correctly composes the two cascaded links and that the unit-modulus constraint on $\mathbf{\Phi}$ is satisfied.

```python
# [d:toy_check]
import numpy as np

np.random.seed(42)
M, N = 2, 3
H1 = (np.random.randn(N, M) + 1j * np.random.randn(N, M)) / np.sqrt(2)
h12 = (np.random.randn(N) + 1j * np.random.randn(N)) / np.sqrt(2)
g1 = (np.random.randn(M) + 1j * np.random.randn(M)) / np.sqrt(2)

# RIS phase shifts: unit modulus, continuous phase
phi = np.exp(1j * np.array([0.3, 1.7, 4.2]))
Phi = np.diag(phi)

# Composite channel and effective scalar gain
h_eff = h12 @ Phi @ H1          # 1×M row vector
signal_gain = h_eff @ g1         # scalar
sigma2 = 0.1
sinr = abs(signal_gain)**2 / sigma2

# Verify unit-modulus constraint on each RIS element
assert np.allclose(np.abs(phi), 1.0), "Unit modulus violated"

# Verify composite channel equals element-wise product
manual = sum(h12[n] * phi[n] * H1[n, :] for n in range(N))
assert np.allclose(h_eff, manual), "Composite channel mismatch"

# Verify SINR is real and positive
assert sinr > 0, "SINR must be positive"
print(f"SINR = {sinr:.4f}, sum rate = {np.log2(1 + sinr):.4f} bits/s/Hz")
```
[d:toy_check]

## 6. Verification & Where It Breaks

Simulations in the paper demonstrate that the DRL-based algorithm learns from the environment through observing instant rewards and improves its behavior step by step to obtain near-optimal transmit beamforming and phase shifts [s:016]. Appropriate neural network parameter settings—specifically the number of hidden-layer neurons, learning rates $\mu_c$, $\mu_a$, and target synchronization rates $\tau_c$, $\tau_a$—significantly increase both performance and convergence rate [s:016][s:041]. The method assumes perfect CSI at both the BS and the RIS, which the authors acknowledge is a challenging practical requirement since obtaining CSI at a passive RIS contradicts the claim that no RF chains are needed; one workaround is installing dedicated RF chains for channel estimation at the cost of hardware complexity [s:021]. The approach also assumes frequency-flat fading and lossless reflection ($|\Phi(n,n)|^2 = 1$), so real-world amplitude losses and frequency-selective channels would degrade performance [s:023][s:024]. Finally, the DDPG neural network approximation does not provide interpretability, and the algorithm may converge to local optima due to sample correlation and non-stationary targets, which is why experience replay and batch normalization are critical stabilizers [s:033][s:034][s:042].
