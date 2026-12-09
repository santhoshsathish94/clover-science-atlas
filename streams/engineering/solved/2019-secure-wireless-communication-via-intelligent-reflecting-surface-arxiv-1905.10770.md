---
schema_version: '2.1'
id: ARXIV-1905.10770
kind: solved_problem
title: Secure Wireless Communication via Intelligent Reflecting Surface
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f9106ead81f30050e838e687b3dbaa0c2d632d83fc3cbfd81c6e999a96c887ef
one_sentence_insight: A passive intelligent reflecting surface with tunable phase shifts, jointly optimized
  with transmit beamforming, creates constructive and destructive interference that dramatically boosts
  secrecy rate even when the eavesdropper's channel is stronger and highly correlated.
the_trick: By adaptively adjusting the phase shifts of each of the N reflecting elements on the IRS, the
  reflected signal adds constructively at the legitimate user while destructively interfering at the eavesdropper,
  creating a new degree of freedom that active beamforming alone cannot provide. This is achieved through
  an alternating optimization that solves a closed-form generalized eigenvector problem for beamforming
  and a convex SDP (via SDR and Charnes-Cooper transformation) for the IRS phase design, iterating until
  convergence.
counterfactual: Without the IRS, transmit beamforming alone achieves very limited secrecy rate because
  the highly correlated and stronger eavesdropper channel nullifies any spatial beamforming advantage.
  The AP cannot create sufficient asymmetry between the legitimate and eavesdropper channels using only
  its own antenna array.
enabling_conditions:
- Accurate channel state information for all links (AP-to-user, AP-to-eavesdropper, AP-to-IRS, IRS-to-user,
  IRS-to-eavesdropper)
- Quasi-static flat-fading channel assumption over the coherence interval
- Multi-bounce IRS reflections are negligible due to severe path loss
- IRS elements have independent, individually controllable phase shifts with unit-modulus constraint
problem_structure:
  objects: A multi-antenna access point (M antennas) with transmit beamforming vector w, an IRS with N
    passive reflecting elements applying a diagonal phase-shift matrix Q = diag(q) where each |q_n| =
    1, a single-antenna legitimate user, and a single-antenna eavesdropper. Channel matrices include AP-to-user
    (h_AU), AP-to-eavesdropper (h_AE), AP-to-IRS (H_AI), IRS-to-user (h_IU), and IRS-to-eavesdropper (h_IE).
  unknown: The joint transmit beamforming vector w (M-dimensional complex vector) and the IRS passive
    reflect beamforming vector q (N-dimensional complex unit-modulus vector) that maximize the secrecy
    rate.
  constraints: Transmit power constraint ||w||^2 <= P_AP; unit-modulus constraint |q_n| = 1 for all IRS
    elements n; secrecy rate objective R_sec = [R_U - R_E]^+ is non-concave in both w and q; the joint
    optimization couples w and q multiplicatively through the cascaded channel h_IU * Q * H_AI.
  objective: Maximize the secrecy rate R_sec = [log2(1 + SNR_user) - log2(1 + SNR_eavesdropper)]^+ by
    jointly optimizing w and q.
  regime: Finite-dimensional MISO wiretap channel with quasi-static flat fading; practical regime with
    M = 4 AP antennas and N up to 64 IRS elements; convergence typically achieved in fewer than 10 alternating
    iterations for accuracy epsilon = 10^-3.
  invariants: The secrecy rate objective is non-decreasing across alternating optimization iterations
    (monotonicity) and bounded from above by the total available power and channel gains, guaranteeing
    convergence of the alternating scheme.
failed_attempts:
- approach: Artificial noise (AN) jamming for physical-layer security
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Artificial noise jamming cannot create meaningful secrecy rate improvement when the legitimate
    and eavesdropping channels are spatially highly correlated and the legitimate channel is weaker than
    the eavesdropper channel, because the AN leaks equally into both channels and cannot selectively degrade
    only the eavesdropper's reception.
  span: s:004
- approach: Multi-antenna transmit beamforming alone
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Beamforming at the AP alone cannot create sufficient asymmetry between the legitimate
    and eavesdropper channels when they are highly correlated and the eavesdropper is closer to the AP,
    because the spatial degrees of freedom at the AP are insufficient to nullify a stronger, correlated
    eavesdropper channel.
  span: s:023
operator_interface:
  requires:
  - A controllable passive relay surface with N independently tunable phase-shift elements creating an
    additional cascaded propagation path
  - Full instantaneous channel state information for all direct and cascaded links (source-to-relay, relay-to-receiver,
    relay-to-eavesdropper, and direct source-to-eavesdropper)
  - A secrecy-rate or equivalent differential objective that is non-concave in each optimization variable
    separately but admits block-wise convexity
  produces:
  - A jointly optimized transmit beamformer and relay phase-shift profile achieving constructive signal
    combining at the intended receiver and destructive interference at the unintended receiver
  - Monotonically non-decreasing and bounded objective value guaranteeing convergence of the alternating
    scheme
  conflicts_with:
  - Scenarios where channel state information for the eavesdropper link is unavailable or stale
  - Regimes where the relay-to-receiver path loss is so severe (multiplicative fading) that the cascaded
    link contributes negligibly regardless of phase optimization
operator_card:
  operator_class: orthogonalization_or_nuisance_cancellation
  abstract_form: 'A controllable passive relay surface introduces an additional cascaded propagation path
    whose phase-shift profile is jointly optimized with a source beamformer so that the composite signal
    adds constructively at one receiver and destructively at a second, correlated receiver, thereby creating
    channel asymmetry that direct beamforming alone cannot achieve.

    '
  before_state: 'A multi-antenna source communicates with two single-antenna receivers whose channels
    are spatially highly correlated and one of which is stronger than the other, leaving no beamforming
    direction that favors the weaker receiver over the stronger one.

    '
  obstacle: 'When the legitimate and eavesdropping channels are highly correlated and the eavesdropper''s
    channel is stronger, the source''s transmit covariance cannot produce sufficient differential gain;
    any beamforming direction that boosts the legitimate link proportionally boosts the eavesdropper link,
    collapsing the secrecy rate to near zero.

    '
  transformation: 'Introduce a diagonal phase-shift matrix Q = diag(e^{jθ_n}) on N passive surface elements,
    creating a cascaded path that adds a controlled perturbation to the composite channel at each receiver.
    Jointly optimize the source beamformer w (via generalized eigenvector of a matrix pencil) and the
    phase-shift vector q (via semidefinite relaxation with Charnes-Cooper transformation on the fractional
    objective) in an alternating scheme, exploiting the fact that the cascaded path has a different spatial
    signature at each receiver, thereby breaking the correlation-induced symmetry.

    '
  invariant_exploited: 'The cascaded relay path has a distinct spatial transfer function at each receiver
    (different relay-to-receiver channels), so the same phase-shift profile produces different composite
    channel vectors at the two receivers; this structural asymmetry is the invariant exploited to separate
    the two receivers'' effective channels despite high direct-path correlation.

    '
  cost_paid: '(1) Full CSI required for all five channel links including the eavesdropper, which is a
    strong practical requirement. (2) The SDR sub-problem drops the rank-1 constraint, yielding only an
    approximate (not guaranteed optimal) solution to the relay phase design, with Gaussian randomization
    adding variance. (3) Computational complexity O(N_ite · (M³ + (N+1)^{3.5})) per convergence run, scaling
    poorly with the number of surface elements N. (4) Alternating optimization converges to a stationary
    point, not a global optimum, of the non-concave joint problem.

    '
  preconditions:
  - Full instantaneous CSI available for all direct and cascaded links, including the link to the unintended
    receiver
  - The passive relay surface is positioned such that its cascaded paths to both receivers are non-negligible
    (path loss not prohibitive)
  - Channels are quasi-static over the coherence interval sufficient for CSI acquisition and alternating
    optimization convergence
  - The joint secrecy-rate objective is non-concave in each variable block but convex in each block when
    the other is fixed (block-wise convexity enabling alternating optimization)
  failure_modes:
  - If CSI for the eavesdropper link is unavailable or outdated, the destructive-interference design at
    the eavesdropper cannot be computed, and the operator degenerates to plain relay-aided beamforming
    with no secrecy gain
  - If the relay-to-receiver path loss is extremely high (multiplicative fading through two hops), the
    cascaded contribution is negligible and the operator provides no additional degree of freedom beyond
    direct beamforming
  - The alternating optimization may converge to a poor local stationary point in high-dimensional phase-shift
    spaces, especially when the number of surface elements N is large and the objective landscape is highly
    non-concave
  - Multi-bounce reflections between the surface and scatterers are neglected; if these become significant,
    the single-bounce cascaded channel model is invalid and the optimized phase shifts no longer produce
    the intended constructive/destructive pattern
sources:
- id: ARXIV-1905.10770
  title: Secure Wireless Communication via Intelligent Reflecting Surface
  url: https://doi.org/10.1109/lwc.2019.2919685
solves:
- P-secure-wireless-communication-via-intelligent-reflecting
uses:
- generalized-rayleigh-quotient-eigen-solver
- semidefinite-relaxation-fractional-programming
breaks_obstacle:
- correlated-channel-secrecy-cap
depends_on: []
combines_with:
- ARXIV-2103.15154
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-06
    exec_on: eng-09
    box: BoxC
    port: '19009'
    tok_s: 63.61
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
    exec_on: eng-09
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** An intelligent reflecting surface (IRS) with $N$ passive, phase-tunable units can be jointly optimized with a multi-antenna access point's transmit beamforming to dramatically boost the secrecy rate in scenarios where the eavesdropper's channel is stronger than and highly correlated with the legitimate channel [s:002][s:005].
- **The Trick:** By adaptively adjusting the phase shifts of the IRS's reflecting units, the reflected signal adds constructively at the legitimate user while destructively interfering at the eavesdropper, creating a new degree of freedom that active beamforming alone cannot provide [s:005][s:023].
- **Counterfactual:** Without the IRS, transmit beamforming alone achieves very limited secrecy rate because the highly correlated and stronger eavesdropper channel nullifies any spatial beamforming advantage [s:004][s:023].

## 1. What Was the Problem?
A multi-antenna access point (AP) needs to send confidential messages to a single-antenna user while a single-antenna eavesdropper is listening [s:007]. The challenge is severe: the eavesdropper is positioned closer to the AP than the user (at 145 m vs. 150 m in the simulation setup), making the eavesdropping channel stronger than the legitimate channel [s:021]. Furthermore, because the AP, user, and eavesdropper lie approximately on a line, their MISO channels are spatially highly correlated [s:021]. This combination—stronger eavesdropper plus high spatial correlation—means conventional physical-layer security techniques like artificial noise jamming and multi-antenna beamforming achieve very limited secrecy rate [s:004]. The problem is to maximize the secrecy rate $R_{\text{sec}} = [R_{\text{U}} - R_{\text{E}}]^{+}$ by jointly designing the AP's transmit beamforming vector $\mathbf{w}$ and an IRS's passive reflect beamforming vector $\mathbf{q}$ [s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Physical-layer security techniques such as artificial noise (AN) jamming and multi-antenna beamforming were thoroughly investigated for maximizing secrecy rate [s:004]. However, in scenarios where the legitimate and eavesdropping channels are spatially highly correlated and the legitimate channel is weaker, these techniques fail to provide meaningful secrecy rate improvement [s:004]. The fundamental bottleneck is that beamforming at the AP alone cannot create sufficient asymmetry between the legitimate and eavesdropper channels when they are correlated and the eavesdropper is closer [s:023]. The joint optimization problem introduced by adding an IRS is itself difficult: the secrecy rate objective is non-concave with respect to either $\mathbf{w}$ or $\mathbf{q}$, and the unit-norm constraints on both vectors are non-convex [s:013]. Direct optimization is intractable without decomposition.

## 3. What Solution Worked
The authors propose an alternating optimization algorithm that iteratively solves two sub-problems [s:014]. Sub-problem 1 optimizes the AP's transmit beamforming $\mathbf{w}$ with fixed IRS reflection $\mathbf{q}$, which admits a closed-form solution via generalized eigenvector computation [s:015]. Sub-problem 2 optimizes the IRS reflection $\mathbf{q}$ with fixed $\mathbf{w}$, which is handled by semidefinite relaxation (SDR) followed by the Charnes-Cooper transformation to convert the fractional non-convex problem into a convex SDP solvable by interior-point methods [s:017][s:018]. The overall algorithm converges because the objective value is non-decreasing and bounded from above [s:019]. The complexity is $\mathcal{O}(N_{\text{ite}}(M^{3}+(N+1)^{3.5}))$, with $N_{\text{ite}}$ typically less than 10 for accuracy $\epsilon=10^{-3}$ [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **System model:** The AP with $M$ antennas transmits beamformed signal $\mathbf{w}s$; the IRS with $N$ reflecting units applies diagonal phase-shift matrix $\mathbf{Q} = \text{diag}(\mathbf{q})$ where each $q_n = e^{j\theta_n}$ [s:007][s:009].
2. **Received signals:** The user receives $y_{\text{U}} = (\mathbf{h}_{\text{AU}} + \mathbf{h}_{\text{IU}}\mathbf{Q}\mathbf{H}_{\text{AI}})\mathbf{w}s + n_{\text{U}}$; the eavesdropper receives $y_{\text{E}} = (\mathbf{h}_{\text{AE}} + \mathbf{h}_{\text{IE}}\mathbf{Q}\mathbf{H}_{\text{AI}})\mathbf{w}s + n_{\text{E}}$ [s:010].
3. **Secrecy rate objective:** Maximize $R_{\text{U}} - R_{\text{E}}$ over $\mathbf{w}$ (power-constrained) and $\mathbf{q}$ (unit-modulus-constrained) [s:012][s:013].
4. **Alternating optimization:** Fix $\mathbf{q}$, solve for $\mathbf{w}$ via generalized eigenvector of $(\mathbf{B}+\frac{1}{P_{\text{AP}}}\mathbf{I})^{-1}(\mathbf{A}+\frac{1}{P_{\text{AP}}}\mathbf{I})$ [s:015].
5. **SDR for IRS design:** Lift $\mathbf{s}=[\mathbf{q}^T, 1]^T$ to $\mathbf{S}=\mathbf{s}\mathbf{s}^H$, drop rank-1 constraint, apply Charnes-Cooper transformation to get convex SDP [s:017].
6. **Gaussian randomization:** Recover approximate rank-1 solution from the relaxed SDP [s:018].
7. **Iterate** until objective change $< \epsilon$; convergence is guaranteed by monotonicity and boundedness [s:019].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the closed-form optimal beamforming solution for Sub-Problem 1. Given a fixed IRS reflection $\mathbf{q}$, the optimal transmit beamformer $\mathbf{w}$ is the normalized eigenvector corresponding to the largest eigenvalue of $(\mathbf{B}+\frac{1}{P_{\text{AP}}}\mathbf{I})^{-1}(\mathbf{A}+\frac{1}{P_{\text{AP}}}\mathbf{I})$ [s:015]. We construct a small $2\times2$ example with fixed matrices $\mathbf{A}$ and $\mathbf{B}$, compute this eigenvector, and verify it maximizes the generalized Rayleigh quotient.

```python
# [d:toy_check]
import numpy as np

# Fixed toy matrices for M=2
A = np.array([[3+1j, 0.5], [0.5, 2-0.5j]])
B = np.array([[1+0.5j, 0.2], [0.2, 1.5+0.3j]])
P_AP = 1.0  # transmit power
M = 2

# Build matrices per formula from [s:015]
I_M = np.eye(M, dtype=complex)
numerator = A + (1/P_AP) * I_M
denominator = B + (1/P_AP) * I_M
M_mat = np.linalg.inv(denominator) @ numerator

# Optimal w is eigenvector of largest eigenvalue
eigenvalues, eigenvectors = np.linalg.eig(M_mat)
idx = np.argmax(np.real(eigenvalues))
w_opt = eigenvectors[:, idx]
w_opt = w_opt / np.linalg.norm(w_opt)  # normalize

# Verify: Rayleigh quotient at w_opt >= at any other unit vector
rayleigh_opt = np.abs(w_opt.conj() @ numerator @ w_opt) / (w_opt.conj() @ denominator @ w_opt)
# Test against a random unit vector
v_test = np.array([1, 1j]) / np.sqrt(2)
rayleigh_test = np.abs(v_test.conj() @ numerator @ v_test) / (v_test.conj() @ denominator @ v_test)
assert rayleigh_opt >= rayleigh_test - 1e-10, "Optimal beamformer does not maximize Rayleigh quotient"
```

## 6. Verification & Where It Breaks
Simulation results with $M=4$ antennas and $N=64$ IRS elements confirm that the proposed joint beamforming design significantly outperforms both the "AP MRT with IRS" baseline and the "Without IRS" case [s:023][s:020]. The secrecy rate increases with both transmit power $P_{\text{AP}}$ and number of IRS elements $N$, with the performance gap over MRT-based IRS design widening as $N$ grows [s:024]. The algorithm's convergence is guaranteed theoretically and empirically requires fewer than 10 iterations for $\epsilon=10^{-3}$ [s:019]. However, the approach relies on accurate channel state information for all links ($\mathbf{H}_{\text{AI}}$, $\mathbf{h}_{\text{AU}}$, $\mathbf{h}_{\text{AE}}$, $\mathbf{h}_{\text{IU}}$, $\mathbf{h}_{\text{IE}}$) [s:007], and the SDR-based sub-problem yields only an approximate (not guaranteed optimal) solution to the IRS phase design [s:018]. The method assumes quasi-static flat-fading channels and neglects multi-bounce IRS reflections due to severe path loss [s:007][s:010].
