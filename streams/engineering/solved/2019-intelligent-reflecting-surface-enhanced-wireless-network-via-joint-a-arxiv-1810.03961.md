---
schema_version: '2.1'
id: ARXIV-1810.03961
kind: solved_problem
title: Intelligent Reflecting Surface Enhanced Wireless Network via Joint Active and Passive Beamforming
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2fdf06d4de68c724358837b15cae3f87db3d917e9eea3cab077e661be21db89c
one_sentence_insight: A passive reflecting surface with many individually tunable elements can double
  the received-power scaling to N-squared by coherently aligning cascaded and direct signal phases without
  consuming any transmit power.
the_trick: Set each IRS element's phase shift so that the cascaded AP-to-IRS-to-user signal arrives at
  the receiver with exactly the same phase as the direct AP-to-user signal, turning the triangle inequality
  into an equality and achieving perfect coherent combining across all N elements. Alternate between this
  closed-form phase-shift update and a closed-form beamforming update at the AP, converging to a suboptimal
  but practical joint solution.
counterfactual: Without passive IRS, an active amplify-and-forward relay with N antennas also achieves
  N-squared signal gain, but its own amplified noise scales linearly with N, capping the net SNR gain
  at order N; the passive IRS avoids this noise amplification entirely because it has no RF chains.
enabling_conditions:
- Perfect or near-perfect channel state information at the AP for both direct and cascaded links
- Quasi-static flat fading so phase shifts remain valid over a coherence block
- Negligible double-bounce reflections between the IRS and the environment
- Each IRS element can independently apply a unit-modulus phase shift with a single common phase reference
problem_structure:
  objects: A multi-antenna access point (AP) with M transmit antennas, K single-antenna users, and one
    IRS with N passive reflecting elements. The IRS is modeled as a diagonal phase-shift matrix Theta
    = diag(beta_n * exp(j*theta_n)). The effective channel for user k is the sum of a direct AP-to-user
    channel and a cascaded AP-to-IRS-to-user channel.
  unknown: The joint optimization of the AP's active transmit beamforming vectors w_k (complex Mx1 per
    user) and the IRS's passive phase-shift vector theta (N unit-modulus complex entries), which are multiplicatively
    coupled in the effective channel.
  constraints: Each IRS phase shift must satisfy the unit-modulus constraint |theta_n| = 1, which is non-convex.
    The combined effective channel h_r^H * Theta * G + h_d^H couples the beamforming vectors and phase
    shifts multiplicatively, making the joint problem non-convex. Feasibility requires rank(G^H H_r +
    H_d) = K.
  objective: Minimize total AP transmit power sum_k ||w_k||^2 subject to each user k achieving a minimum
    SINR threshold gamma_k.
  regime: Single-cell downlink MISO with finite N reflecting elements; the N-squared scaling law holds
    asymptotically as N approaches infinity under i.i.d. Rayleigh fading on both AP-to-IRS and IRS-to-user
    links.
  invariants: The total number of IRS elements N is fixed. The phase-shift magnitudes are always unity
    (passive surface). The noise power sigma^2 at the receiver is constant regardless of N, unlike active
    relays whose amplified noise grows with N.
failed_attempts:
- approach: Fixed-phase passive reflecting surfaces fabricated with predetermined phase patterns
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Traditional passive surfaces had phase shifts hard-coded at fabrication time, making
    them completely unable to adapt to the dynamically changing wireless channels in mobile environments,
    so they could not track or exploit time-varying multipath.
  span: s:004
- approach: Active amplify-and-forward relays with N antennas
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Active relays achieve N-squared signal gain but simultaneously amplify their own noise
    linearly with N, capping the net SNR improvement at order N; they also consume significant transmit
    power, typically operate in half-duplex mode halving spectral efficiency, and in full-duplex mode
    suffer severe self-interference requiring dedicated cancellation hardware.
  span: s:006
- approach: Backscatter communication for passive signal reflection
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Backscatter was designed for low-data-rate RFID tagging scenarios and cannot support
    the high-throughput multiuser MISO downlink required for future 5G capacity demands.
  span: s:006
- approach: Standard convex optimization applied to the joint beamforming and phase-shift design
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The effective combined channel h_r^H * Theta * G + h_d^H couples the IRS phase shifts
    multiplicatively with the AP beamforming vectors, and each unit-modulus constraint |v_n| = 1 is non-convex;
    no standard convex solver exists for this class of coupled unit-modulus plus beamforming problems,
    leaving prior work without a tractable joint optimization method.
  span: s:019
operator_interface:
  requires:
  - A cascaded channel decomposable into a direct path and one or more passive-reflection paths, each
    with known or estimable complex gains
  - Unit-modulus (or bounded-modulus) constraint on each passive element's tunable parameter
  - A fixed active beamforming direction (or iteratively updated one) to compute per-element phase alignment
    targets
  - Coherent phase reference at the receiver (phase of the direct-link contribution) to serve as alignment
    anchor
  produces:
  - Coherent combining gain scaling as N^2 in received power (N = number of passive elements) under perfect
    phase alignment
  - A closed-form per-element phase-shift vector that achieves triangle-inequality equality (all contributions
    add in phase)
  - A feasible operating point for the coupled non-convex power-minimization problem (suboptimal but tractable)
  conflicts_with:
  - When the direct path is absent or extremely weak, the phase-alignment anchor phi_0 is undefined or
    noisy, degrading coherent combining
  - When passive elements cannot resolve inter-element phase differences (element spacing << wavelength),
    per-element alignment is physically impossible
  - When the cascaded channel changes faster than the alternating-optimization convergence rate, the closed-form
    phases become stale
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Tune N passive unit-modulus reflectors so that all reflected signal contributions arrive
    at the receiver in phase with a direct-path reference signal, achieving coherent combining whose power
    scales as N^2 without consuming active transmit power at the reflectors.

    '
  before_state: 'A signal propagates via two paths to a receiver: a direct path with complex gain h_d
    and one or more reflected paths mediated by N passive elements, each with an arbitrary (or fixed)
    phase shift. The cascaded effective channel is multiplicatively coupled through a diagonal unit-modulus
    matrix, and the received power is suboptimal because reflected contributions arrive with random relative
    phases.

    '
  obstacle: 'The optimization variables (active beamforming vector and passive phase-shift vector) are
    multiplicatively coupled in the effective channel, and each passive element is constrained to unit
    modulus—a non-convex constraint with no standard convex solver. Prior passive surfaces had fixed phases
    set at fabrication, making them useless in dynamic environments; active relay alternatives amplify
    noise linearly with N, capping SNR gain at O(N) instead of O(N^2).

    '
  transformation: '(1) Fix the active beamforming direction; compute the optimal phase at each passive
    element in closed form as theta_n = phi_0 - arg(cascaded_channel_n), where phi_0 is the phase of the
    direct-path contribution at the receiver—this achieves triangle-inequality equality (all N reflected
    phasors align with the direct phasor). (2) Fix the passive phase-shift vector; update the active beamformer
    in closed form (MRT or MMSE). (3) Alternate steps (1)–(2) until convergence. Optionally, relax the
    unit-modulus constraint via semidefinite relaxation for a higher-quality but costlier solution.

    '
  invariant_exploited: 'Triangle inequality on complex phasors: |sum of complex numbers| <= sum of magnitudes,
    with equality if and only if all phasors share the same argument. By setting each passive element''s
    phase to cancel the cascaded-channel phase offset relative to the direct-path reference, all N reflected
    contributions are forced to the same argument, achieving exact equality and coherent N-fold amplitude
    addition (hence N^2 power gain).

    '
  cost_paid: '(1) Requires perfect or near-perfect CSI of both the direct and cascaded links at the transmitter/controller—channel
    estimation overhead scales with N. (2) Alternating optimization converges to a suboptimal (not globally
    optimal) solution; the SDR alternative is near-optimal but incurs O(N^3) SDP complexity. (3) Assumes
    quasi-static flat fading and negligible double-bounce reflections; in fast-fading or rich-scattering
    regimes the closed-form phases become stale. (4) The N^2 scaling is asymptotic; at finite N the gain
    depends on channel statistics and phase-estimation quality.

    '
  preconditions:
  - The cascaded channel (AP-to-passive-element-to-receiver) is decomposable into per-element terms with
    known or estimable complex gains
  - Each passive element can independently apply a tunable phase shift (unit-modulus constraint)
  - A coherent phase reference (direct-path phase at receiver) is available or estimable
  - The channel is quasi-static over the timescale of the alternating-optimization loop
  failure_modes:
  - Direct path is blocked or extremely weak, leaving no phase-alignment anchor; coherent combining degenerates
    to incoherent (N-fold power instead of N^2)
  - Element spacing is sub-wavelength, preventing independent phase control per element (spatial resolution
    limit)
  - Channel coherence time is shorter than the alternating-optimization convergence time, causing phase
    misalignment
  - Double-bounce (element-to-element) reflections become significant, violating the diagonal phase-shift
    matrix model
  - At finite N with non-asymptotic channel statistics, the N^2 gain law overestimates actual performance
sources:
- id: ARXIV-1810.03961
  title: Intelligent Reflecting Surface Enhanced Wireless Network via Joint Active and Passive Beamforming
  url: https://doi.org/10.1109/twc.2019.2936025
solves:
- P-intelligent-reflecting-surface-enhanced-wireless-network
uses:
- closed_form_phase_alignment_via_triangle_inequality_equality
- alternating_block_coordinate_descent_on_coupled_nonconvex_objective
- coherent_multipath_combining_with_passive_elements
breaks_obstacle:
- multiplicative_coupling_of_active_and_passive_beamforming_under_unit_modulus_constraints
- passive_surface_inability_to_adapt_phase_in_dynamic_environment
- active_relay_noise_amplification_capping_snr_gain
depends_on: []
combines_with:
- ARXIV-1805.06146
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 56.5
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
    exec_on: eng-04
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
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A large passive reflecting surface (IRS) with individually tunable phase shifts can achieve a received-power gain that scales as $N^2$ (where $N$ is the number of reflecting elements), because it simultaneously captures a transmit beamforming gain of order $N$ on the IRS–user link and an inherent aperture gain of order $N$ on the AP–IRS link, without consuming any transmit RF power at the surface itself [s:037].
- **The Trick:** The optimal phase shift at the $n$-th IRS element is set in closed form so that the phase of the cascaded AP→IRS→user signal is aligned with the phase of the direct AP→user signal at the receiver, enabling coherent combining across both paths; this is achieved by alternating optimization between the AP beamforming vector and the IRS phase-shift vector, each solved in closed form while the other is held fixed [s:030][s:031].
- **Counterfactual:** Without IRS, a full-duplex amplify-and-forward relay with $N$ antennas also sees signal power scale as $N^2$, but its own amplified noise scales linearly with $N$, capping the SNR gain at order $N$; the passive IRS avoids this noise amplification entirely because it has no active RF chains, so its noise floor stays constant at $\sigma^2$ regardless of $N$ [s:041][s:037].

## 1. What Was the Problem?
Future 5G networks demand roughly 1,000-fold capacity increases and ubiquitous connectivity for at least 100 billion devices, yet existing approaches—ultra-dense networks, massive MIMO, and mmWave—still suffer from prohibitive energy consumption and hardware cost [s:003]. Ultra-dense deployments scale circuit and cooling energy almost linearly with the number of base stations, while massive MIMO at mmWave frequencies requires costly RF chains and complex signal processing [s:003]. Adding many small-cell BSs, relays, or remote radio heads also aggravates inter-cell interference [s:003]. The paper targets a specific optimization problem: in a single-cell downlink where a multi-antenna AP serves $K$ single-antenna users with the help of one IRS, minimize the total transmit power at the AP by jointly designing the active transmit beamforming vectors $\bm{w}_k$ and the passive IRS phase-shift vector $\bm{\theta}$, subject to each user's individual SINR constraint $\gamma_k$ [s:002][s:018]. This joint design is non-convex because the transmit beamforming and the unit-modulus phase shifts are multiplicatively coupled in the effective channel [s:019].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Traditional passive reflecting surfaces had fixed phase shifts set at fabrication time, making them useless in mobile wireless environments where channels change dynamically [s:004]. Active alternatives like amplify-and-forward relays can adapt, but they consume significant transmit power, typically operate in half-duplex mode (halving spectral efficiency), and—if full-duplex—suffer from severe self-interference requiring dedicated cancellation hardware [s:006]. Backscatter communication, another passive technique, was designed for low-data-rate RFID tagging, not for high-throughput multiuser MISO downlink [s:006]. On the optimization side, the core difficulty is structural: the effective combined channel is $\bm{h}^H_{r,k}\mathbf{\Theta}\bm{G} + \bm{h}^H_{d,k}$, where $\mathbf{\Theta} = \text{diag}(\beta_n e^{j\theta_n})$ couples the IRS phase shifts multiplicatively with the AP beamforming vectors, and each $|v_n|=1$ unit-modulus constraint is non-convex [s:019][s:022]. There is no standard convex solver for this class of coupled unit-modulus + beamforming problems, so prior work had no tractable method to jointly optimize both ends [s:019].

## 3. What Solution Worked
The paper proposes two complementary algorithms for the single-user case and extends both to multiuser. **Algorithm 1 (SDR-based):** For fixed IRS phases, the optimal AP beamformer is maximum-ratio transmission (MRT). Substituting it back reduces the problem to maximizing $\|\bm{v}^H\bm{\Phi} + \bm{h}^H_d\|^2$ over unit-modulus $\bm{v}$, which is reformulated as a homogeneous QCQP and then relaxed via semidefinite relaxation (SDR) to a convex SDP solvable by CVX, with a guaranteed $\pi/4$-approximation ratio after randomization [s:023]–[s:027]. **Algorithm 2 (Alternating optimization):** Fix the AP beamforming direction $\bar{\bm{w}}$; then the optimal IRS phase shifts admit a closed-form solution $\theta^*_n = \varphi_0 - \arg(h_{n,r}\bm{g}^H_n\bar{\bm{w}})$ that aligns the cascaded AP→IRS→user phase with the direct AP→user phase [s:029][s:030][s:031]. Fix $\bm{\theta}$; then the optimal AP beamformer is MRT (single-user) or MMSE (multiuser) in closed form [s:031][s:042]. Alternating these two closed-form steps converges to a suboptimal solution at far lower complexity than SDR [s:028]. For the multiuser case, the SDR approach yields a high-quality but expensive solution, while the alternating approach uses MMSE beamforming at the AP to handle inter-user interference [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Model the cascaded channel.** The effective channel for user $k$ is $\bm{h}^H_k = \bm{h}^H_{r,k}\mathbf{\Theta}\bm{G} + \bm{h}^H_{d,k}$, combining the direct AP–user link and the AP→IRS→user reflected link through the diagonal phase-shift matrix $\mathbf{\Theta}$ [s:016][s:019].
2. **Formulate the power-minimization problem (P1).** Minimize $\sum_k \|\bm{w}_k\|^2$ subject to each user's SINR $\gamma_k$, which is non-convex due to the coupling of $\bm{w}_k$ and $\mathbf{\Theta}$ [s:018][s:019].
3. **Single-user reduction.** For $K=1$, substitute the optimal MRT beamformer $\bm{w}^*$ back into the problem, reducing it to maximizing the combined channel gain $\|\bm{h}^H_r\mathbf{\Theta}\bm{G} + \bm{h}^H_d\|^2$ over unit-modulus phase shifts [s:023][s:024].
4. **Closed-form phase-shift solution.** By the triangle inequality, $|\bm{h}^H_r\mathbf{\Theta}\bm{G}\bar{\bm{w}} + \bm{h}^H_d\bar{\bm{w}}| \leq |\bm{h}^H_r\mathbf{\Theta}\bm{G}\bar{\bm{w}}| + |\bm{h}^H_d\bar{\bm{w}}|$, with equality when $\arg(\bm{h}^H_r\mathbf{\Theta}\bm{G}\bar{\bm{w}}) = \arg(\bm{h}^H_d\bar{\bm{w}})$. Setting each $\theta_n = \varphi_0 - \arg(h_{n,r}\bm{g}^H_n\bar{\bm{w}})$ achieves this equality, aligning all $N$ element contributions in phase at the receiver [s:029][s:030][s:031].
5. **Alternating optimization loop.** Alternate between (a) updating $\bm{\theta}$ via the closed-form above and (b) updating $\bm{w}$ via MRT (or MMSE for multiuser), iterating until convergence [s:028][s:031][s:042].
6. **Asymptotic scaling proof.** With optimal phases and $M=1$, the combined channel magnitude becomes $\sum_{n=1}^N |h_{r,n}||g_n|$, whose expectation scales as $N \cdot \pi\rho_h\rho_g/4$, yielding received power $\propto N^2$—a "squared gain" from simultaneous beamforming and aperture effects [s:036][s:037].

## 5. Concrete Walkthrough / Core Equation
We verify the key closed-form phase-shift identity from equation (28): the optimal phase shift for element $n$ is $\theta^*_n = \varphi_0 - \arg(h_{n,r}\, \bm{g}^H_n \bar{\bm{w}})$, which ensures that the cascaded AP→IRS→user signal adds in phase with the direct AP→user signal at the receiver [s:030][s:031]. We construct a tiny 3-element toy example with fixed complex channel values and verify that after applying these phase shifts, the reflected signal's phase equals the direct signal's phase $\varphi_0$, so the triangle-inequality bound is met with equality [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy 3-element IRS: fixed channel values
h_r = np.array([0.5+0.3j, 0.2-0.4j, 0.6+0.1j])   # IRS-to-user channel (3x1)
g_cols = np.array([[0.1+0.2j, 0.3+0.1j],           # AP-to-IRS row 1 (2 AP antennas)
                    [0.4-0.1j, 0.2+0.3j],           # AP-to-IRS row 2
                    [0.1+0.1j, 0.5+0.2j]])          # AP-to-IRS row 3
h_d = np.array([0.7+0.0j, 0.1+0.5j])               # direct AP-to-user channel
w_bar = np.array([1.0+0.0j, 0.0+1.0j]) / np.sqrt(2) # fixed beamforming direction

# Direct-link phase at receiver
phi0 = np.angle(h_d @ w_bar)

# Optimal phase shifts per eq. (28): theta_n = phi0 - arg(h_{r,n} * g_n^H * w_bar)
a = np.array([h_r[n] * (g_cols[n, :] @ w_bar) for n in range(3)])
theta_opt = phi0 - np.angle(a)

# Apply phase shifts and check coherent combining
v = np.exp(1j * theta_opt)
cascaded = np.sum(v * a)  # = sum |a_n| since phases are aligned
direct = h_d @ w_bar

# Verify: cascaded phase equals direct phase (triangle inequality equality)
assert np.isclose(np.angle(cascaded), phi0, atol=1e-10), "Phase alignment failed"
# Verify: |cascaded| equals sum of magnitudes (coherent addition)
assert np.isclose(abs(cascaded), np.sum(np.abs(a)), atol=1e-10), "Coherent gain failed"
```

## 6. Verification & Where It Breaks
The paper validates its designs through numerical simulations showing that the required AP transmit power to meet users' SINR targets is considerably reduced by deploying the IRS, for both single-user and multiuser setups [s:011]. The $N^2$ power-scaling law is derived analytically under the assumption of perfect CSI at the AP and i.i.d. Rayleigh fading on both the AP–IRS and IRS–user links, with the direct AP–user link ignored in the asymptotic regime [s:033][s:034][s:036]. The feasibility condition requires $\text{rank}(\bm{G}^H\bm{H}_r + \bm{H}_d) = K$, which is easier to satisfy with IRS than without because the additional reflected paths decorrelate users whose direct channels might otherwise be aligned [s:020][s:021]. Key limitations: the analysis assumes perfect CSI, quasi-static flat fading, and negligible double-bounce IRS reflections [s:015]. The alternating optimization converges to a suboptimal (not globally optimal) solution, and the SDR approach incurs high computational cost from solving an SDP [s:027][s:028]. The $N^2$ scaling holds only asymptotically as $N\to\infty$; at finite $N$ the gain depends on channel statistics and the quality of phase-shift estimation [s:037].
