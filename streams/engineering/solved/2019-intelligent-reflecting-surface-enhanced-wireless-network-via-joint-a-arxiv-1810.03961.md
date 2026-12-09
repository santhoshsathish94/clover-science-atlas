---
schema_version: '2.1'
id: ARXIV-1810.03961
kind: solved_problem
title: Intelligent Reflecting Surface Enhanced Wireless Network via Joint Active and
  Passive Beamforming
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2fdf06d4de68c724358837b15cae3f87db3d917e9eea3cab077e661be21db89c
one_sentence_insight: A large passive reflecting surface with individually tunable
  phase shifts creates a controllable second propagation path that coherently adds
  signal power at the user.
the_trick: Jointly optimize the AP active transmit beamforming vectors and the IRS
  passive phase-shift matrix, because the received signal depends on the combined
  channel h_r^H Θ G + h_d^H rather than only the direct AP-user channel. By aligning
  each IRS element's reflected phase with the direct-path phase, all N reflected contributions
  add as positive real numbers, yielding received power that scales as N² instead
  of N.
counterfactual: Without IRS phase alignment, the reflected path does not coherently
  add at the user, so the system loses the passive beamforming gain that can dramatically
  reduce AP transmit power under the same SINR targets. Random or fixed phase shifts
  yield only order-N scaling instead of order-N², forfeiting the aperture gain that
  makes the IRS competitive with active relays.
enabling_conditions:
- Perfect channel state information (CSI) at the AP for both direct and cascaded AP-IRS-user
  links
- Quasi-static flat fading so the combined channel remains constant over a coherence
  block
- Negligible power from signals reflected by the IRS two or more times (single-bounce
  assumption)
- IRS elements have individually controllable phase shifts with known amplitude coefficients
problem_structure:
  objects: Multi-antenna AP transmit beamforming vectors w_k (one per user), IRS reflection-coefficient
    matrix Θ = diag(β_n e^{jθ_n}), direct AP-user channels h_{d,k}, cascaded AP-IRS-user
    channels h_{r,k} G, and the combined effective channel h_k^H = h_{r,k}^H Θ G +
    h_{d,k}^H.
  unknown: The optimal AP transmit beamforming vectors {w_k} and the optimal IRS phase-shift
    vector {θ_n} that jointly minimize total transmit power.
  constraints: Each user k must meet its individual SINR target γ_k through the combined
    direct-plus-reflected channel. IRS phase shifts are unit-modulus (|e^{jθ_n}| =
    1) with bounded amplitude β_n ≤ 1, making the feasible set non-convex. The combined
    channel must satisfy a rank-K feasibility condition, which the IRS helps satisfy
    compared to the direct-only channel.
  objective: Minimize total AP transmit power Σ_k ||w_k||² subject to per-user SINR
    constraints, which is a non-convex quadratically constrained quadratic program
    due to the unit-modulus IRS phase constraint coupling with beamforming.
  regime: Finite-dimensional regime with M AP antennas, N IRS elements (large N),
    and K single-antenna users. Asymptotic analysis considers N → ∞ with M = 1 to
    reveal the N² scaling law for optimal phase alignment.
  invariants: The total number of IRS elements N is fixed. The IRS is purely passive
    (no RF chains, no transmit power). The combined channel h_r^H Θ G + h_d^H is the
    only quantity that matters for SINR, so any (Θ, G, h_r, h_d) producing the same
    combined channel is equivalent.
failed_attempts:
- approach: Ultra-dense network deployment with additional active base stations
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Adding many active small cells scales circuit and cooling energy
    roughly linearly with the number of deployed base stations, and aggravates inter-cell
    interference, making the approach impractical for coverage extension.
  span: s:003
- approach: mmWave massive MIMO with additional RF chains
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: mmWave massive MIMO requires costly RF chains and complex signal
    processing at each antenna, so scaling the number of antennas drives hardware
    cost and power consumption prohibitively high.
  span: s:003
- approach: Amplify-and-forward relay deployment
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: AF relays amplify and regenerate signals using a transmitter module,
    and full-duplex AF relays face severe self-interference cancellation challenges
    that are difficult to resolve in practice.
  span: s:006
- approach: Fixed-phase passive reflecting surfaces
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Traditional reflecting surfaces had phase shifts fixed after fabrication,
    so they could not adapt to dynamic wireless channels caused by user mobility,
    rendering them useless in realistic mobile scenarios.
  span: s:004
- approach: Standalone optimization of AP beamforming or IRS phase shifts without
    joint design
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The AP beamforming vectors and IRS phase shifts are coupled in non-convex
    SINR constraints through the combined channel, so optimizing one while holding
    the other fixed yields suboptimal results and there is no standard optimal method
    for the jointly non-convex problem.
  span: s:019
operator_interface:
  requires:
  - A composite channel expressible as a sum of a direct path and a tunable-element-mediated
    path
  - Per-element independent phase control with known or estimable sub-channel CSI
  - A convex feasibility condition on the combined channel matrix (rank condition)
  produces:
  - Coherent constructive addition of all path contributions at the target, yielding
    quadratic scaling in element count
  - A closed-form per-element phase rule that aligns each mediated sub-path with the
    direct-path phase
  - A decomposed optimization problem solvable by alternating updates with closed-form
    sub-steps
  conflicts_with:
  - When the mediated path is absent or negligible, the operator degenerates to direct-path-only
    design
  - When sub-channel CSI is unavailable or stale, the phase-alignment rule loses coherence
  - When the number of tunable elements is small, the quadratic scaling advantage
    vanishes
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'A large array of individually phase-tunable passive elements creates
    a controllable secondary propagation path whose contributions are coherently aligned
    with a direct path, converting a non-convex joint optimization over active and
    passive variables into an alternating scheme with closed-form phase-alignment
    sub-steps that achieve quadratic (not linear) scaling in element count.

    '
  before_state: 'A signal source and a receiver connected by a direct propagation
    path plus one or more fixed or uncontrolled scattering paths; the receiver observes
    a superposition whose relative phases are determined by geometry alone, yielding
    at best linear scaling in the number of scatterers.

    '
  obstacle: 'The received signal depends on the product of active transmit variables
    and passive element variables, creating a non-convex coupling in the SINR constraints;
    no standard convex solver applies to the joint problem, and fixed-phase passive
    elements cannot adapt to changing channel conditions.

    '
  transformation: '(1) Express the effective channel as the sum of a direct component
    and a mediated component parameterized by per-element unit-modulus phase variables.
    (2) For the passive sub-problem, apply the closed-form phase rule θ*_n = φ₀ −
    arg(h_n · g_n) that makes every mediated sub-path contribution a positive real
    multiple of the direct-path phase, turning the sum into a coherent addition Σ|h_n
    g_n|. (3) Alternate between this closed-form passive update and a convex (SDR-relaxed
    or MMSE) active-beamforming update until convergence.

    '
  invariant_exploited: 'Coherent-combining identity: when each element''s phase shift
    exactly cancels the phase of its sub-path product, all N contributions add in-phase,
    so the combined amplitude scales as Σ|a_n| and the power as O(N²) — one factor
    of N from transmit beamforming gain and one from aperture gain — while receiver
    noise power remains constant regardless of N.

    '
  cost_paid: 'Requires perfect CSI of both the direct and mediated sub-channels at
    the optimizer; the alternating optimization converges to a stationary point (not
    necessarily global) of the original non-convex problem; SDR relaxation incurs
    O(N³) per iteration for the convex sub-problem; the design assumes negligible
    multi-bounce reflections and quasi-static flat fading.

    '
  preconditions:
  - Each passive element has independent, continuously adjustable phase control (unit-modulus
    constraint)
  - The direct and mediated sub-channels are known or estimable at the optimizer (CSI
    requirement)
  - The combined channel matrix satisfies a rank condition ensuring per-user SINR
    feasibility
  - Multi-bounce (second-order and higher) reflections are negligible relative to
    the single-bounce mediated path
  failure_modes:
  - If CSI is imperfect or stale, the phase-alignment rule misaligns sub-paths, reducing
    the coherent gain from O(N²) toward O(N) or below
  - If the number of passive elements N is small, the quadratic scaling advantage
    is negligible and the added hardware complexity is not justified
  - If the mediated path is blocked or absent, the operator degenerates to direct-path-only
    design with no gain
  - The alternating optimization may converge to a poor local stationary point in
    the multi-user case with strong inter-user interference
sources:
- id: ARXIV-1810.03961
  title: Intelligent Reflecting Surface Enhanced Wireless Network via Joint Active
    and Passive Beamforming
  url: https://doi.org/10.1109/twc.2019.2936025
solves:
- P-intelligent-reflecting-surface-enhanced-wireless-network
uses:
- semidefinite-relaxation-lifting
- alternating-block-minimization
- coherent-phase-alignment
breaks_obstacle:
- passive-element-fixed-phase-constraint
- coupled-nonconvex-joint-optimization
- active-infrastructure-scaling-cost
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 972984a6339b
  domain_engineer:
    role: eng-06
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 56.54
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-18
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A large passive reflecting surface with individually tunable phase shifts can create a controllable second propagation path that adds coherent signal power at the user while enabling interference suppression for other users [s:002] [s:010].
- **The Trick:** Jointly optimize the AP active transmit beamforming and the IRS passive phase shifts, because the received signal depends on the combined channel $\bm{h}^{H}_{r}\mathbf{\Theta}\bm{G}+\bm{h}^{H}_{d}$ rather than only the direct AP-user channel [s:018] [s:019].
- **Counterfactual:** Without IRS phase alignment, the reflected path does not coherently add at the user, so the system loses the passive beamforming gain that can reduce AP transmit power under the same SINR targets [s:011] [s:037].

## 1. What Was the Problem?
The paper studies an IRS-aided single-cell downlink where a multi-antenna access point serves multiple single-antenna users with the help of one IRS [s:008]. The goal is to minimize total AP transmit power while each user meets its individual SINR requirement [s:018]. The IRS contains many low-cost passive elements, each able to reflect the incident signal with an adjustable phase shift, so the surface can collaboratively perform three-dimensional passive beamforming without transmit RF chains [s:002]. The optimization variables are the AP transmit beamforming vectors and the IRS reflection-coefficient matrix $\mathbf{\Theta}=\mathrm{diag}(\beta_{1}e^{j\theta_{1}},\cdots,\beta_{N}e^{j\theta_{N}})$ [s:016]. The difficulty is that users receive a superposition of the direct AP-user link and the AP-IRS-user reflected link, so both links must be treated together [s:017].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Conventional ways of increasing capacity or coverage add active infrastructure, but ultra-dense networks scale circuit and cooling energy roughly with the number of deployed base stations, while mmWave massive MIMO needs costly RF chains and complex signal processing [s:003]. Adding many active small cells, relays, or remote radio heads also aggravates interference, which is a practical bottleneck rather than only a spectral-efficiency issue [s:003]. An amplify-and-forward relay avoids some infrastructure cost but amplifies and regenerates signals with a transmitter module, and full-duplex AF relays face severe self-interference cancellation challenges [s:006]. Traditional reflecting surfaces had fixed phase shifts after fabrication, so they could not adapt to dynamic wireless channels caused by user mobility [s:004]. The new bottleneck is therefore joint design: the AP beamforming and IRS phase shifts are coupled in non-convex SINR constraints, and there is no standard optimal method for such problems [s:019].

## 3. What Solution Worked
The worked solution is joint active and passive beamforming: optimize the AP transmit beamforming vectors and the IRS phase shifts together under each user’s SINR constraint [s:008]. For the single-user case, the paper first applies semidefinite relaxation to obtain a high-quality approximate solution and a lower bound for evaluating suboptimal methods [s:011]. It then proposes alternating optimization, where transmit beamforming and IRS phase shifts are updated iteratively, with closed-form solutions when the other variable is fixed [s:011]. For the multiuser case, the paper generalizes these ideas and proposes two suboptimal algorithms with different performance-complexity tradeoffs [s:011]. In the alternating algorithm, the AP uses an MMSE-style transmit design for multiuser interference while the IRS phase shifts are optimized for the combined channels [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Model each user’s effective channel as the sum of the direct AP-user channel and the reflected AP-IRS-user channel, written as $\bm{h}^{H}_{k}=\bm{h}^{H}_{r,k}\mathbf{\Theta}\bm{G}+\bm{h}^{H}_{d,k}$ [s:019].
2. Formulate the power-minimization problem over AP beamforming and IRS phase shifts, subject to individual SINR constraints at all users [s:018].
3. Check feasibility through the combined-channel rank condition $\mathrm{rank}(\bm{G}^{H}\bm{H}_{r}+\bm{H}_{d})=K$, which is easier to satisfy with the IRS than the direct-only condition $\mathrm{rank}(\bm{H}_{d})=K$ [s:020] [s:021].
4. For one user, substitute the optimal MRT transmit direction and reduce the problem to maximizing the combined channel power gain $\|\bm{h}^{H}_{r}\mathbf{\Theta}\bm{G}+\bm{h}^{H}_{d}\|^{2}$ [s:023] [s:024].
5. Rewrite the phase variables as unit-modulus variables $v_{n}=e^{j\theta_{n}}$ and use $\bm{\Phi}=\mathrm{diag}(\bm{h}^{H}_{r})\bm{G}$ to expose the non-convex quadratically constrained structure [s:025].
6. Apply SDR by lifting $\bm{V}=\bar{\bm{v}}\bar{\bm{v}}^{H}$ and relaxing the rank-one constraint, yielding a convex SDP that can be solved by existing solvers such as CVX [s:026] [s:027].
7. Use alternating optimization for lower complexity: with fixed transmit direction, the optimal IRS phase aligns the reflected and direct signal phases at the user [s:028] [s:031].
8. The closed-form phase rule is $\theta^{*}_{n}=\varphi_{0}-\arg(h_{n,r}\bm{g}^{H}_{n}\bar{\bm{w}})$, so each IRS element coherently combines its reflected path with the direct path [s:030] [s:031].
9. For large $N$ and $M=1$, optimal phase shifts make received power scale as $N^{2}$, because the IRS provides beamforming gain and aperture gain while receiver noise power remains constant [s:036] [s:037].
10. Extend to multiple users by alternating phase-shift optimization with AP transmit beamforming designed under multiuser interference, using MMSE-style transmit design in the alternating algorithm [s:042].

## 5. Concrete Walkthrough / Core Equation
Toy setup: use $M=1$, $N=3$, and ignore the direct AP-user link so the combined channel is only $\bm{h}^{H}_{r}\mathbf{\Theta}\bm{g}$ [d:toy_check]. Choose fixed deterministic arrays for the IRS-user channel, AP-IRS channel, and IRS amplitude coefficients [d:toy_check]. The paper’s optimal phase rule aligns each reflected contribution with the direct-path phase $\varphi_{0}$, here set to zero [s:030] [s:031]. With $\varphi_{0}=0$, each phase shift is $\theta^{*}_{n}=-\arg(h_{r,n}g_{n})$, so every term $h_{r,n}e^{j\theta^{*}_{n}}g_{n}$ becomes a positive real number [s:031]. The aligned sum therefore equals $\sum_{n}|h_{r,n}g_{n}|$, which is the coherent-combining identity used in the large-$N$ analysis [s:036]. The assertion below checks this exact algebraic identity on fixed arrays, not on random samples [d:toy_check].

```python
# [d:toy_check]
import numpy as np

h_r = np.array([1.0 + 0.0j, 0.0 + 2.0j, -1.0 + 1.0j])
g = np.array([2.0 + 0.0j, 1.0 - 1.0j, 0.5 + 0.5j])
beta = np.array([1.0, 0.8, 0.6])

phi0 = 0.0
theta_star = phi0 - np.angle(h_r * g)
Theta = np.diag(beta * np.exp(1j * theta_star))

combined = h_r @ Theta @ g
aligned_sum = np.sum(beta * np.abs(h_r * g))

assert np.allclose(np.angle(combined), phi0)
assert np.allclose(np.abs(combined), aligned_sum)
```

## 6. Verification & Where It Breaks
The paper verifies the design by showing that joint optimization can considerably reduce the AP transmit power needed to meet users’ SINR targets compared with a conventional setup without IRS, for both single-user and multiuser cases [s:011]. The asymptotic verification is analytical: with optimal phase shifts, the average received power scales as $N^{2}$, while unit phase shifts and random phase shifts only give received power gain of order $N$ [s:036] [s:037]. The $N^{2}$ gain comes from transmit beamforming gain of order $N$ plus inherent aperture gain of order $N$, and the received noise power remains constant as $N$ increases [s:037]. A full-duplex AF relay with $N$ antennas does not get the same scaling because its effective noise power scales linearly with $N$, even with perfect self-interference cancellation [s:041]. The design also assumes perfect CSI at the AP, quasi-static flat fading, and negligible power from signals reflected by the IRS two or more times [s:015].
