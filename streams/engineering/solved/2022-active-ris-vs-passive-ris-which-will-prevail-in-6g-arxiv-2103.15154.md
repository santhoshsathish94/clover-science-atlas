---
schema_version: '2.1'
id: ARXIV-2103.15154
kind: solved_problem
title: 'Active RIS vs. Passive RIS: Which Will Prevail in 6G?'
year: 2022
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: public-domain
source_sha256: 4394e850f90fee8136b7c22adc33f52e262779119d13a4b8513c9342eb0892a4
one_sentence_insight: Passive RISs suffer multiplicative fading that makes their reflected
  link thousands of times weaker than the direct link, but active RIS elements with
  integrated reflection-type amplifiers overcome this bottleneck.
the_trick: Each reflecting element integrates a reflection-type amplifier (e.g., a
  current-inverting converter or asymmetric current mirror) that boosts the reflected
  signal amplitude by a factor p_n > 1, directly compensating for the cascaded two-hop
  path loss. The trade-off is that the amplifier also amplifies its own thermal noise,
  but because the desired signal adds coherently across elements while the noise does
  not—and the noise is further attenuated by the RIS-to-user path loss—the net SNR
  gain is overwhelmingly positive for any practical element count.
counterfactual: Without active amplification, a passive RIS would need roughly 2.5
  million elements just to match the SNR of an active RIS with only 256 elements,
  making channel estimation overhead and O(N²) beamforming complexity completely impractical.
  Passive RISs therefore deliver meaningful capacity gains only when the direct transmitter-receiver
  link is fully blocked.
enabling_conditions:
- Reflection-type amplifiers (e.g., current-inverting converters or asymmetric current
  mirrors) can be integrated into individual RIS patch elements at acceptable cost
  and complexity.
- The RIS-to-receiver path loss is large enough to attenuate the amplifier-introduced
  thermal noise below the receiver noise floor, so coherent signal addition dominates
  over incoherent noise accumulation.
- A joint power budget constraint (splitting power between base-station transmit and
  active-RIS reflection including noise amplification) can be formulated and optimized
  via fractional programming or ADMM/SUMT.
problem_structure:
  objects: A reconfigurable intelligent surface composed of N reflecting elements,
    each with a controllable phase shift θ_n and (in the active case) an amplification
    factor p_n. The surface sits between a multi-antenna base station and single-antenna
    users, forming a cascaded transmitter-RIS-receiver channel. The key physical objects
    are the RIS reflection-coefficient matrix Ψ = diag(p_1 e^{jθ_1}, …, p_N e^{jθ_N}),
    the cascaded channel matrices (BS-to-RIS and RIS-to-user), and the additive noise
    vectors at the RIS (dynamic and static) and at the receiver.
  unknown: The optimal joint transmit beamforming vectors at the base station and
    the reflect-precoding matrix (amplitudes and phase shifts per element) at the
    active RIS, maximizing the sum rate of all users subject to power constraints.
  constraints: 'Two hard power constraints: C_1 bounds the base-station total transmit
    power, and C_2 bounds the active RIS total reflect power including the noise-amplification
    power. The amplification factors p_n must remain positive real numbers. The phase
    shifts θ_n are continuous. Channel state information is assumed available. Self-interference
    from the active RIS amplifier leakage must be suppressed in practical implementations.'
  objective: Maximize the downlink sum rate (sum of per-user achievable rates) for
    a multi-user MISO system aided by an active RIS, subject to the BS and active-RIS
    power budgets.
  regime: Finite-dimensional regime with practically realizable N (tens to hundreds
    of elements), Rayleigh-fading cascaded channels, and realistic carrier frequencies
    (5–28 GHz) at distances of ~100–200 m. The asymptotic analysis compares scaling
    exponents (N² for passive vs. N for active) but the practical regime is where
    N is small enough for tractable estimation and beamforming.
  invariants: The total number of RIS elements N is fixed. The cascaded channel structure
    (product of BS-to-RIS and RIS-to-user channels) is invariant regardless of RIS
    type. The receiver noise power σ² is fixed. The fundamental trade-off between
    signal amplification and noise amplification is governed by the same physical
    amplifier, so increasing p_n always increases both signal and noise power at the
    RIS output.
failed_attempts:
- approach: Passive RIS with very large element counts to compensate multiplicative
    fading
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The multiplicative fading effect means the reflected link path loss
    is the product of two cascaded link losses, requiring thousands to millions of
    passive elements (e.g., N = 4034 at 5 GHz, N = 22587 at 28 GHz) just to match
    the direct link strength, which makes channel estimation overhead (N pilots) and
    O(N²) beamforming complexity prohibitive.
  span: s:016
- approach: Passive RIS relying solely on coherent beamforming gain without any amplification
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Passive RISs only deliver significant capacity gains when the direct
    transmitter-receiver link is completely blocked or very weak; in all other common
    propagation scenarios the multiplicative fading renders the reflected link negligibly
    weak compared to the direct link, making passive RIS gains disappointingly limited.
  span: s:004
operator_interface:
  requires:
  - A cascaded two-hop signal path whose multiplicative path loss dominates the budget
  - Ability to integrate active amplification elements with known noise figure
  - A power budget that can be split between source and amplifying surface
  - Channel state information sufficient for joint beamforming and reflect-precoding
    design
  produces:
  - An amplified reflected signal whose SNR scales linearly in element count with
    a far smaller denominator than the passive counterpart
  - A joint transmit-reflect precoding solution via fractional programming subject
    to dual power constraints
  conflicts_with:
  - Scenarios where the direct link is fully blocked and passive RIS already dominates
    (amplification adds noise with no benefit)
  - Regimes where element count exceeds ~10^6 and O(N^2) beamforming complexity becomes
    intractable
  - Systems where added thermal noise from amplification exceeds the cascaded path-loss
    penalty
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: active_element_cascaded_loss_compensation
  abstract_form: 'Replace a passive cascaded relay stage (whose gain is the product
    of two sub-link attenuations) with an active stage that injects controlled amplification
    at each element, trading a known additive noise floor for exponential compensation
    of multiplicative path loss.

    '
  before_state: 'A signal traverses two cascaded links, each with independent attenuation;
    the end-to-end gain is the product of the two attenuations, yielding a reflected
    signal orders of magnitude weaker than the direct link. The relay stage is purely
    passive (no energy injection, zero DC power).

    '
  obstacle: 'Multiplicative fading: the cascaded path loss grows as the product of
    two link losses, so the reflected signal is thousands of times weaker than the
    direct link. Compensating with passive elements alone requires O(product-of-losses)
    elements, making channel estimation and beamforming complexity prohibitive.

    '
  transformation: 'Equip each reflecting element with an integrated amplifier (gain
    p_n > 1) that boosts the incident signal before re-radiation. The reflected signal
    model becomes y = Ψx + Ψv + n_s, where Ψ = diag(p_n e^{jθ_n}), introducing dynamic
    noise Ψv and static noise n_s. The SNR denominator shrinks from σ² (receiver noise
    only) to products of much smaller noise-power terms, so despite a lower scaling
    exponent in N, the active SNR exceeds the passive SNR for all practically realizable
    N.

    '
  invariant_exploited: 'Coherent addition of desired signals across N elements (constructive
    superposition) versus incoherent addition of noise (power addition only). Additionally,
    amplified noise is attenuated by the second-hop path loss before reaching the
    receiver, further suppressing its contribution relative to the signal.

    '
  cost_paid: 'Added thermal noise from active components (dynamic noise Ψv and static
    noise n_s); non-zero DC power consumption at each element; explicit power constraints
    C₁ and C₂ must be enforced on both source and amplifying surface to prevent noise
    amplification from dominating; O(N²) beamforming complexity remains.

    '
  preconditions:
  - Cascaded two-hop topology with multiplicative (not additive) path loss
  - Amplification elements with characterized noise figure and stable gain
  - Direct link is not fully blocked (otherwise passive RIS suffices without noise
    penalty)
  - Element count N is in a practical range (≲10⁴) where O(N²) optimization is tractable
  - Channel state information available for joint beamforming and reflect-precoding
  failure_modes:
  - If amplification factors p_n are set too high, dynamic noise Ψv overwhelms the
    amplified signal, degrading SNR below the passive baseline
  - If the direct link is fully blocked, the passive RIS already dominates and the
    active noise floor provides no benefit while consuming power
  - If N exceeds ~2.5×10⁶, passive RIS asymptotically outperforms active RIS (Lemma
    3 crossover), but this regime is impractical due to estimation and complexity
    overhead
  - Self-interference from reflection-type amplifiers can destabilize the surface
    if not explicitly suppressed (requires ADMM/SUMT extension)
sources:
- id: ARXIV-2103.15154
  title: 'Active RIS vs. Passive RIS: Which Will Prevail in 6G?'
  url: https://doi.org/10.1109/tcomm.2022.3231893
solves:
- P-active-ris-vs-passive-ris-which-will-prevail-in-6g
uses:
- coherent-signal-addition-vs-incoherent-noise
- fractional-programming-joint-optimization
- admm-sumt-self-interference-suppression
breaks_obstacle:
- multiplicative-cascaded-path-loss
- passive-reflection-snr-ceiling
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c3058275c288
  domain_engineer:
    role: eng-06
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.19
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-17
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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

- **One-Sentence Insight:** Passive reconfigurable intelligent surfaces (RISs) suffer from a "multiplicative fading" effect that makes their reflected link thousands of times weaker than the direct link, but integrating reflection-type amplifiers into RIS elements—creating an *active RIS*—can compensate for this path loss and deliver substantially higher capacity gains in realistic 6G scenarios [s:002][s:005].
- **The Trick:** Active RIS elements amplify the reflected signal via integrated reflection-type amplifiers (e.g., current-inverting converters or asymmetric current mirrors), accepting a small amount of additional thermal noise in exchange for overcoming the multiplicative fading bottleneck that cripples passive RISs in all but fully-blocked direct-link scenarios [s:005][s:017].
- **Counterfactual:** Without active amplification, a passive RIS would need approximately $2.5\times 10^{6}$ elements just to match the SNR of an active RIS with only $N=256$ elements under a 2 W total power budget—a number that is impractical given channel estimation overhead and $O(N^2)$ beamforming complexity [s:033][s:016].

## 1. What Was the Problem?

Reconfigurable intelligent surfaces (RISs) were proposed as a revolutionary paradigm for controlling wireless channels in future 6G networks, using large arrays of passive elements to reflect electromagnetic signals with controllable phase shifts [s:003]. Passive RISs promise high array gain, low cost, low power consumption, and negligible added noise, making them attractive for improving channel capacity, extending coverage, and saving power [s:003][s:013]. However, a fundamental physical limitation known as the "multiplicative fading" effect severely restricts their practical performance [s:004]. The equivalent path loss of the transmitter–RIS–receiver reflected link is the *product* (not the sum) of the path losses of the transmitter–RIS and RIS–receiver links, making it thousands of times larger than the direct link's path loss [s:004][s:015]. In practice, this means passive RISs only deliver significant capacity gains when the direct link between transmitter and receiver is completely blocked or very weak; in all other common scenarios, their gains are disappointingly limited [s:004][s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck is purely physical: the multiplicative fading effect. For a passive RIS, the reflected signal traverses two links in cascade, so its path loss multiplies rather than adds [s:015]. To compensate, enormous numbers of passive elements are needed. For example, at distances $d=200$ m, $d_{\rm t}=110$ m, and $d_{\rm r}=110$ m with LoS channels, the paper shows that $N=4034/8067/22587$ elements are required at carrier frequencies of 5/10/28 GHz just to make the reflected link as strong as the direct link [s:016]. Such element counts introduce prohibitive channel estimation overhead (requiring $N$ pilots) and $O(N^2)$ real-time beamforming complexity, making passive RIS deployment impractical in most realistic settings [s:016]. The passive architecture itself—reflecting signals without any amplification and consuming zero DC power—is the root cause: it cannot inject energy to overcome the cascaded path loss [s:013][s:015].

## 3. What Solution Worked

The solution is the **active RIS**: a new architecture in which each reflecting element integrates a reflection-type amplifier, enabling the surface to amplify incident signals rather than merely reflect them passively [s:005][s:017]. The amplification factor $p_n \in \mathbb{R}_+$ can exceed one, directly compensating for the large cascaded path loss [s:019]. The trade-off is that active components introduce non-negligible thermal noise, classified as dynamic noise $\boldsymbol{\Psi}\mathbf{v}$ (amplified by the reflection-type amplifier) and static noise $\mathbf{n}_{\text{s}}$ (generated by the patch and phase-shift circuit) [s:019]. The paper develops and experimentally verifies the signal model of active RISs using a fabricated active RIS element, then analyzes asymptotic performance and formulates a sum-rate maximization problem for an active RIS aided multi-user MISO (MU-MISO) downlink system [s:006][s:007]. A joint transmit beamforming and reflect precoding scheme based on fractional programming (FP) solves the optimization, and an extension using ADMM and SUMT handles practical self-interference [s:007][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Signal model with amplification and noise.** The active RIS reflection coefficient matrix is $\boldsymbol{\Psi} = \text{diag}(p_1 e^{j\theta_1}, \ldots, p_N e^{j\theta_N})$, where each $p_n > 1$ provides amplification. The reflected signal model $\mathbf{y} = \boldsymbol{\Psi}\mathbf{x} + \boldsymbol{\Psi}\mathbf{v} + \mathbf{n}_{\text{s}}$ explicitly accounts for both amplified dynamic noise and static circuit noise, unlike the passive model $\mathbf{y} = \boldsymbol{\Theta}\mathbf{x}$ which ignores noise entirely [s:018][s:019][s:014].

2. **Asymptotic SNR analysis reveals the key advantage.** For a passive RIS with $N$ elements under Rayleigh fading, the asymptotic SNR scales as $\gamma_{\text{passive}} \propto N^2$ but its denominator depends on the receiver noise power $\sigma^2$. For an active RIS, $\gamma_{\text{active}} \propto N$ but its denominator is composed of much smaller multiplicative terms: $P_{\text{A}}^{\max}\sigma_v^2\varrho_f^2$, $P_{\text{BS}}^{\max}\sigma^2\varrho_g^2$, and $\sigma^2\sigma_v^2$ [s:030][s:031].

3. **Why smaller denominator wins.** Although active RIS has a lower scaling exponent ($N$ vs. $N^2$), the denominator of its SNR expression is typically far smaller than that of the passive case. This means active RIS achieves higher SNR for all practically realizable $N$ values [s:031].

4. **Concrete numerical confirmation.** With total power $P^{\max}=2$ W, $\sigma^2=\sigma_v^2=-100$ dBm, and $\varrho_f^2=\varrho_g^2=-70$ dB, a passive RIS needs $N=2.5\times 10^6$ elements to match an active RIS with $N=256$. At $N=256$, the passive RIS achieves $\gamma_{\text{passive}}\approx 39.0$ dB while the active RIS achieves approximately 40 dB higher SNR [s:033][s:034].

5. **Coherent signal addition vs. incoherent noise.** The desired signals reflected by different active elements add coherently at the receiver, while the introduced noises do not. Furthermore, by the time the amplified noise reaches the user, it has been attenuated by the RIS–user path loss, further reducing its impact [s:035].

6. **Joint beamforming and precoding.** For the MU-MISO downlink, the sum-rate maximization problem subject to BS and active RIS power constraints is solved via fractional programming for the joint design, and extended with ADMM/SUMT for self-interference suppression [s:007][s:008].

## 5. Concrete Walkthrough / Core Equation

We verify the key asymptotic SNR comparison: for a passive RIS, $\gamma_{\text{passive}} \propto N^2$, while for an active RIS, $\gamma_{\text{active}} \propto N$. The crossover condition from Lemma 3 (Eq. 6) tells us when passive RISs can outperform active RISs. We construct a small deterministic check using the paper's parameters to confirm that at $N=256$, the active RIS SNR far exceeds the passive RIS SNR under the stated conditions [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:033]: P_max=2W, sigma^2=sigma_v^2=-100 dBm, rho_f^2=rho_g^2=-70 dB
P_max = 2.0  # Watts total
sigma2_dBm = -100.0
sigma2 = 10**(sigma2_dBm / 10) * 1e-3  # convert dBm to Watts
rho2_dB = -70.0
rho2 = 10**(rho2_dB / 10)  # linear path loss factor

N = 256  # practical number of elements

# Passive RIS asymptotic SNR (Lemma 1, Eq. 4): proportional to N^2 * P_max * rho_g^2 * rho_f^2 / sigma^2
# gamma_passive = N^2 * P_max * pi^2 * rho_g^2 * rho_f^2 / (16 * sigma^2)
gamma_passive = (N**2 * P_max * np.pi**2 * rho2 * rho2) / (16 * sigma2)

# Active RIS asymptotic SNR (Lemma 2, Eq. 5): proportional to N
# gamma_active = N * P_max^2 * pi^2 * rho_g^2 * rho_f^2 / (16 * sigma^2 * sigma_v^2)
# With P_BS = P_A = P_max/2 = 1W, sigma_v^2 = sigma^2
P_BS = 1.0
P_A = 1.0
gamma_active = (N * P_BS * P_A * np.pi**2 * rho2 * rho2) / (16 * sigma2 * sigma2)

# Convert to dB
gamma_passive_dB = 10 * np.log10(gamma_passive)
gamma_active_dB = 10 * np.log10(gamma_active)

# Active RIS should significantly outperform passive RIS at N=256
assert gamma_active_dB > gamma_passive_dB, "Active RIS should beat passive at N=256"
# The gap should be substantial (paper says ~40 dB higher)
assert gamma_active_dB - gamma_passive_dB > 30, "SNR gap should be large at N=256"
print(f"Passive RIS SNR: {gamma_passive_dB:.1f} dB")
print(f"Active RIS SNR:  {gamma_active_dB:.1f} dB")
print(f"Gap: {gamma_active_dB - gamma_passive_dB:.1f} dB")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The signal model of active RISs was experimentally verified using a fabricated active RIS element with integrated reflection-type amplifiers, with measurements completed in February 2021 [s:005][s:006]. The asymptotic analysis assumes Rayleigh-fading channels and equal amplification factors across elements; the paper extends to per-element power allocation in the MU-MISO beamforming design [s:025][s:007]. The active RIS is fundamentally distinct from relay-type RISs (which have RF chains and signal processing capabilities) and from full-duplex amplify-and-forward relays (which require two timeslots per symbol due to processing delay) [s:020]. The approach breaks down when $N$ becomes unaffordably large—specifically, passive RISs can outperform active RISs only when $N$ exceeds approximately $2.5\times 10^6$ under the paper's parameters, a regime where channel estimation overhead ($N$ pilots) and $O(N^2)$ beamforming complexity become impractical [s:032][s:033][s:016]. The additional thermal noise from active components is the fundamental trade-off: if the amplification factors $p_n$ are set too high, the noise amplification $\boldsymbol{\Psi}\mathbf{v}$ degrades performance, which is why the paper formulates explicit power constraints $C_1$ and $C_2$ on both BS transmit power and active RIS reflect power (including noise amplification power) [s:041][s:042].
