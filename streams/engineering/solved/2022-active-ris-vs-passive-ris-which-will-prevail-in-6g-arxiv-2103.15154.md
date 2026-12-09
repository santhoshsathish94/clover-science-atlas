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
one_sentence_insight: Active RIS elements with built-in reflection-type amplifiers break the cascaded
  multiplicative fading wall of passive RISs, achieving roughly 40 dB higher SNR at practical element
  counts.
the_trick: Embed a reflection-type amplifier (current-inverting converter, asymmetric current mirror,
  or IC) into each RIS element so the reflected signal is amplified by a factor p_n > 1 before re-radiation.
  This converts the reflected-link path loss from a cascaded product of two distance-dependent losses
  into a single RIS-to-user hop loss, while the introduced thermal noise is non-coherent and further attenuated
  by the RIS-user path loss, yielding a dramatically smaller SNR denominator.
counterfactual: Without amplification, a passive RIS would need approximately 2.5 million elements to
  match the SNR of an active RIS at N = 256, which is impractical due to N-pilot channel estimation overhead
  and O(N²) beamforming complexity. The multiplicative fading effect means the reflected signal power
  scales as the product of two path losses, making passive RIS gains negligible whenever the direct link
  is non-negligible.
enabling_conditions:
- Reflection-type amplifiers (current-inverting converters, asymmetric current mirrors, or ICs) must be
  integrable into each RIS element with acceptable power consumption budget P_A.
- The introduced thermal noise (dynamic Ψv and static n_s) must be modelable and manageable so that the
  SNR denominator remains dominated by the single-hop RIS-user path loss rather than noise amplification.
- Joint transmit beamforming and active-RIS reflect precoding must be co-optimized (e.g., via fractional
  programming) to exploit the amplitude-and-phase degrees of freedom of the active reflection matrix Ψ.
- Self-interference from feedback in active elements must be suppressible via alternating optimization
  schemes such as ADMM combined with SUMT.
problem_structure:
  objects: A base station with M antennas serving K single-antenna users (MU-MISO downlink), an N-element
    reconfigurable intelligent surface with per-element complex reflection coefficients Ψ = diag(p_n e^{jθ_n}),
    and wireless propagation channels modeled as Rayleigh-fading with distance-dependent path loss exponents.
  unknown: The optimal joint transmit beamforming vectors w_k at the BS and the active RIS reflection
    matrix Ψ (amplitudes p_n and phases θ_n) that maximize the sum-rate across all users.
  constraints: BS total transmit power budget C1 (sum of ||w_k||² ≤ P_BS_max), active RIS total power
    budget C2 (amplifier power consumption bounded by P_A_max), per-element phase shift control, and self-interference
    suppression at the active RIS.
  objective: Maximize the multi-user sum-rate (sum of individual user SINRs in log domain) subject to
    separate power constraints at the BS and at the active RIS, solved via fractional programming with
    alternating optimization.
  regime: Finite-element regime (N from 64 to ~1024) at mmWave frequencies (e.g., 28 GHz) with practical
    transmit powers (1–2 W) and noise floors around −100 dBm; the asymptotic analysis compares scaling
    exponents (N² for passive vs. N for active) to identify the crossover.
  invariants: The total number of RIS elements N, the BS and RIS power budgets, the path loss exponents
    α and β, and the noise power levels σ² and σ_v² are fixed system parameters; the fundamental trade-off
    is that active amplification trades the multiplicative-fading denominator for a noise-amplification
    penalty.
failed_attempts:
- approach: Passive RIS with large element arrays to compensate for multiplicative fading
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Passive RIS elements reflect signals without amplification, so the reflected-link path
    loss equals the product of the BS-to-RIS and RIS-to-user path losses (multiplicative fading), making
    the absolute SNR thousands of times below the direct link; compensating requires N ≈ 22587 elements
    at 28 GHz just to match the direct link, which introduces prohibitive N-pilot channel estimation overhead
    and O(N²) beamforming complexity.
  span: s:004
- approach: Relay-type RIS with full RF chains (decode-and-forward or amplify-and-forward relays repurposed
    as surfaces)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Relay-type RISs with RF chains require two timeslots for transmission and suffer inter-symbol
    interference, and full-duplex amplify-and-forward relays have fundamentally different hardware architectures
    and transmission models, making them architecturally distinct from and incompatible with the RIS concept
    of simple surface-based reflection.
  span: s:020
- approach: Scaling passive RIS element count N to exploit N² coherent array gain
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Although passive RIS SNR scales as N², the denominator is dominated by the cascaded multiplicative
    path loss, so the N² gain is illusory in most real deployments where the direct link is non-negligible;
    the absolute SNR remains far below practical thresholds for any feasible element count.
  span: s:030
operator_interface:
  requires:
  - A cascaded two-hop signal path whose equivalent loss is the product of two single-hop losses (multiplicative
    fading regime)
  - Ability to embed active amplification elements at the intermediate reflecting surface with a controllable
    power budget P_A
  - Channel state information sufficient for joint beamforming and reflection-matrix optimization
  produces:
  - A reflected-link SNR that scales as O(N) with a denominator dominated by single-hop (not cascaded)
    path loss, yielding ~40 dB gain over passive at practical N
  - A jointly optimized transmit beamforming and reflection precoding solution via fractional programming
    with separate power constraints at source and surface
  conflicts_with:
  - Regimes where N exceeds ~10^6 and passive N^2 scaling overtakes active O(N) scaling (impractical due
    to O(N^2) beamforming complexity)
  - Systems where added thermal noise from active amplification (Ψv dynamic + n_s static) dominates the
    signal budget
  - Deployments where self-interference from reflection-type amplifier feedback cannot be suppressed by
    ADMM+SUMT alternating optimization
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: active_intermediate_relay_amplification
  abstract_form: 'Insert an active amplification stage at an intermediate reflecting surface so that a
    cascaded two-hop multiplicative path loss is converted into a single-hop loss, trading noise injection
    for a fundamentally better SNR scaling law.

    '
  before_state: 'A signal must traverse two cascaded hops (source → intermediate surface → destination),
    each contributing its own distance-dependent path loss. The equivalent end-to-end loss is the product
    ρ_g² · ρ_f², making the reflected link thousands of times weaker than the direct link. The intermediate
    surface is passive (no amplification), so coherent array gain of O(N²) is offset by the multiplicative
    denominator.

    '
  obstacle: 'Multiplicative fading: the cascaded two-hop path loss scales as the product of two individual
    losses rather than their sum, creating a scaling wall where passive coherent combining across N elements
    cannot practically overcome the double-hop attenuation. Compensating with more passive elements is
    blocked by O(N) pilot overhead and O(N²) beamforming complexity.

    '
  transformation: 'Embed reflection-type amplifiers (gain p_n > 1) into each element of the intermediate
    surface, so the reflected signal is amplified before traversing the second hop. The signal model becomes
    y = Ψx + Ψv + n_s where Ψ = diag(p_n e^{jθ_n}). The desired signal still combines coherently across
    N elements, but the cascaded multiplicative loss is broken: the reflected signal now suffers only
    the single-hop loss ρ_f² on the destination side. The introduced noise (Ψv dynamic, n_s static) is
    non-coherent and further attenuated by ρ_f², so the SNR denominator shrinks dramatically despite the
    scaling exponent dropping from N² to N.

    '
  invariant_exploited: 'Coherent vs. non-coherent addition asymmetry: the desired signal adds coherently
    (amplitude ∝ N) while the injected thermal noise adds incoherently (power ∝ N), and the noise is additionally
    attenuated by the downstream single-hop path loss. This asymmetry means the SNR denominator for the
    active case is dominated by products of noise powers and single-hop losses rather than the cascaded
    product, yielding a net SNR improvement despite the lower array-gain exponent.

    '
  cost_paid: '(1) Thermal noise injection: active amplifiers add dynamic noise Ψv and static noise n_s
    absent in passive operation. (2) Power budget: the active surface consumes power P_A for amplification,
    which must be budgeted separately from the source power. (3) Self-interference: reflection-type amplifier
    feedback creates self-interference requiring ADMM+SUMT alternating optimization to suppress. (4) Asymptotic
    crossover: SNR scales as O(N) instead of O(N²), so passive eventually wins at impractically large
    N (~2.5×10⁶ in the paper''s example).

    '
  preconditions:
  - The cascaded two-hop path loss ρ_g² · ρ_f² must be large enough that the multiplicative fading effect
    dominates (i.e., the direct link is non-negligible but the reflected link is severely attenuated)
  - Active elements must be realizable with controllable amplitude and phase (p_n, θ_n) and a bounded
    power budget P_A
  - Channel state information for both hops (source→surface and surface→destination) must be available
    for joint optimization
  - The operating regime must be in the practical N range (N ≪ 10⁶) where the denominator advantage of
    active amplification outweighs the N²-to-N scaling loss
  failure_modes:
  - At extremely large N (beyond ~10⁶), passive RIS O(N²) scaling overtakes active RIS O(N) scaling, but
    this regime is impractical due to O(N) pilot overhead and O(N²) beamforming complexity
  - If the active amplifier noise power σ_v² is too large relative to the receiver noise σ², the SNR denominator
    grows and the advantage shrinks or vanishes
  - If self-interference from amplifier feedback cannot be adequately suppressed, the effective SNR degrades
    below the passive baseline
  - If the direct link is completely blocked (so the cascaded loss is the only path), passive RIS may
    suffice and the added noise/power cost of active RIS is unnecessary overhead
sources:
- id: ARXIV-2103.15154
  title: 'Active RIS vs. Passive RIS: Which Will Prevail in 6G?'
  url: https://doi.org/10.1109/tcomm.2022.3231893
solves:
- P-active-ris-vs-passive-ris-which-will-prevail-in-6g
uses:
- coherent-array-combining
- fractional-programming-joint-optimization
- asymptotic-snr-scaling-analysis
breaks_obstacle:
- multiplicative-cascaded-path-loss
- passive-element-scaling-wall
depends_on: []
combines_with:
- W2252795400
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 55.86
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-13
    box: BoxD
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Passive RISs suffer a "multiplicative fading" effect where the reflected-link path loss is the *product* of two link losses, making it thousands of times worse than the direct link; active RISs overcome this by integrating reflection-type amplifiers so that the reflected signal only suffers the *single* RIS-to-user path loss, achieving roughly 40 dB higher SNR at practical element counts [s:004][s:034].
- **The Trick:** Embed reflection-type amplifiers into each RIS element so the reflected signal is amplified by factor $p_n > 1$, converting the cascaded two-hop multiplicative loss into a single-hop loss, while carefully modeling the thermal noise ($\boldsymbol{\Psi}\mathbf{v}$ dynamic + $\mathbf{n}_s$ static) that active components inevitably introduce [s:019][s:005].
- **Counterfactual:** Without amplification, a passive RIS would need $2.5 \times 10^6$ elements to match the SNR of an active RIS at $N=256$—a number that is impractical due to channel estimation overhead and $\mathcal{O}(N^2)$ beamforming complexity [s:033][s:016].

## 1. What Was the Problem?
Reconfigurable intelligent surfaces (RISs) promise to control wireless propagation by reflecting signals with tunable phase shifts, but their capacity gains are severely limited in practice [s:002][s:003]. The core issue is the **"multiplicative fading" effect**: the equivalent path loss of the transmitter–RIS–receiver reflected link equals the *product* (not the sum) of the transmitter–RIS and RIS–receiver path losses, making it thousands of times larger than the direct link [s:004][s:015]. This means passive RISs only deliver noticeable gains when the direct link is completely blocked or very weak [s:004]. In typical scenarios where the direct link is non-negligible, passive RISs achieve only marginal capacity improvements [s:015]. To compensate, one would need thousands of passive elements—at 28 GHz, for example, $N = 22587$ elements are required just to match the direct link strength [s:016]. Such large arrays introduce prohibitive channel estimation overhead ($N$ pilots) and $\mathcal{O}(N^2)$ real-time beamforming complexity [s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck is fundamental physics, not engineering cleverness. Passive RIS elements reflect signals without amplification and introduce negligible noise, which enables high array gain proportional to $N^2$ in SNR [s:004][s:013]. However, this $N^2$ gain is illusory in most real deployments because the denominator of the SNR expression is dominated by the multiplicative path loss of the cascaded BS→RIS→user link [s:030][s:031]. The reflected signal's power scales as the *product* of two distance-dependent path losses, so even with coherent combining across thousands of elements, the absolute SNR remains far below what the direct link provides [s:015]. Prior works assumed passive RISs and therefore could not escape this scaling wall [s:004]. Simply adding more passive elements does not help practically because of the $N$-pilot channel estimation overhead and $\mathcal{O}(N^2)$ beamforming complexity [s:016]. The paper also distinguishes active RISs from relay-type RISs with RF chains (which require two timeslots and suffer inter-symbol interference) and from full-duplex amplify-and-forward relays (which have fundamentally different hardware architectures and transmission models) [s:020].

## 3. What Solution Worked
The solution is the **active RIS**: an RIS architecture where each reflecting element integrates a reflection-type amplifier (e.g., current-inverting converters, asymmetric current mirrors, or integrated circuits) that amplifies the reflected signal by a factor $p_n > 1$ [s:005][s:017]. The reflected signal model becomes $\mathbf{y} = \boldsymbol{\Psi}\mathbf{x} + \boldsymbol{\Psi}\mathbf{v} + \mathbf{n}_s$, where $\boldsymbol{\Psi} = \text{diag}(p_1 e^{j\theta_1}, \ldots, p_N e^{j\theta_N})$ captures both amplitude and phase control, $\boldsymbol{\Psi}\mathbf{v}$ is the dynamic noise amplified by the active elements, and $\mathbf{n}_s$ is static noise from the patch and phase-shift circuit [s:019]. This was verified experimentally using a fabricated active RIS element [s:006]. For multi-user systems, the paper formulates a sum-rate maximization problem for an active RIS-aided MU-MISO system and solves it via fractional programming (FP) for joint transmit beamforming and reflect precoding [s:007]. For practical self-interference, an alternating optimization scheme using ADMM and SUMT is proposed [s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Amplification breaks the multiplicative wall.** Because the active RIS amplifies the signal at the surface, the reflected signal only suffers the RIS-to-user path loss $\varrho_f^2$, not the cascaded product $\varrho_g^2 \cdot \varrho_f^2$ [s:035]. The desired signals still add coherently across $N$ elements, but the introduced noise is *not* coherently added and is further attenuated by the RIS-user path loss [s:035].
2. **Asymptotic SNR comparison reveals the crossover.** Passive RIS SNR scales as $N^2$ but with a denominator dominated by $\sigma^2$; active RIS SNR scales as $N$ but with a much smaller denominator composed of products like $P_A^{\max}\sigma_v^2\varrho_f^2$ and $P_{\text{BS}}^{\max}\sigma^2\varrho_g^2$ [s:030][s:031]. The smaller denominator means active RIS wins for all practical $N$ [s:031].
3. **Quantitative crossover point.** For a 2 W total power budget, $\sigma^2 = \sigma_v^2 = -100$ dBm, and $\varrho_f^2 = \varrho_g^2 = -70$ dB, a passive RIS needs $N = 2.5 \times 10^6$ elements to match an active RIS at $N = 256$ [s:033]. At $N = 256$, the active RIS achieves ~40 dB higher SNR than the passive RIS [s:034].
4. **Distance analysis confirms broad advantage.** With $d_t = 20$ m, $L_0 = -30$ dB, $\alpha = \beta = 2$, $P^{\max} = 2$ W, $\sigma^2 = -100$ dBm, and $N = 1024$, active RIS outperforms passive RIS for any RIS-user distance $d_r \geq 1.43$ m, covering nearly the entire communication region [s:039].
5. **Joint optimization handles multi-user reality.** The sum-rate maximization problem for MU-MISO uses fractional programming to jointly optimize BS beamforming vectors $\mathbf{w}_k$ and active RIS reflection matrix $\boldsymbol{\Psi}$, with separate power constraints at the BS ($C_1$) and at the active RIS ($C_2$) [s:040][s:042].

## 5. Concrete Walkthrough / Core Equation
Let us verify the key asymptotic SNR expressions from Lemma 1 (passive) and Lemma 2 (active) in a tiny numerical example. The passive RIS asymptotic SNR is proportional to $N^2 P_{\text{BS}}^{\max} \varrho_g^2 \varrho_f^2 / \sigma^2$ [s:026], while the active RIS asymptotic SNR is proportional to $N P_{\text{BS}}^{\max} P_A^{\max} \pi^2 \varrho_g^2 \varrho_f^2 / (16\sigma^2 \sigma_v^2)$ in the high-BS-power regime [s:028]. We construct a toy check using the paper's own parameters: $P_{\text{BS}}^{\max} = 1$ W, $P_A^{\max} = 1$ W, $\sigma^2 = \sigma_v^2 = 10^{-10}$ W ($-100$ dBm), $\varrho_g^2 = \varrho_f^2 = 10^{-7}$ ($-70$ dB), and $N = 256$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:033]
P_BS_max = 1.0          # W
P_A_max  = 1.0          # W
sigma2   = 1e-10        # W  (-100 dBm)
sigma_v2 = 1e-10        # W  (-100 dBm)
rho_g2   = 1e-7         #     (-70 dB)
rho_f2   = 1e-7         #     (-70 dB)
N        = 256

# Passive RIS asymptotic SNR (Lemma 1, Eq. 4): N^2 * P_BS * rho_g^2 * rho_f^2 / sigma^2
gamma_passive = N**2 * P_BS_max * rho_g2 * rho_f2 / sigma2

# Active RIS asymptotic SNR upper bound (Eq. 5, P_BS->inf regime from [s:028]):
# N * P_A_max * pi^2 * rho_f^2 / (16 * sigma^2)
gamma_active = N * P_A_max * np.pi**2 * rho_f2 / (16 * sigma2)

# Convert to dB
gamma_passive_dB = 10 * np.log10(gamma_passive)
gamma_active_dB  = 10 * np.log10(gamma_active)

# Active RIS should achieve ~40 dB higher SNR at N=256 (paper claims ~40 dB gap)
snr_gap_dB = gamma_active_dB - gamma_passive_dB
assert snr_gap_dB > 30, f"Expected >30 dB gap, got {snr_gap_dB:.1f} dB"
print(f"Passive SNR: {gamma_passive_dB:.1f} dB, Active SNR: {gamma_active_dB:.1f} dB, Gap: {snr_gap_dB:.1f} dB")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The signal model of active RISs was **experimentally verified** using a fabricated active RIS element with integrated reflection-type amplifiers, with measurements completed in February 2021 [s:005][s:006]. The asymptotic analysis assumes Rayleigh-fading channels and equal amplification factors $p_n = p$ across all elements for tractability [s:025]. The paper acknowledges that active RISs introduce **non-negligible thermal noise** ($\boldsymbol{\Psi}\mathbf{v}$ and $\mathbf{n}_s$), which is the fundamental trade-off [s:019]. The active RIS SNR scales as $N$ (not $N^2$), so for extremely large $N$ (beyond $2.5 \times 10^6$ in the paper's example), passive RISs eventually overtake active RISs [s:030][s:033]. However, such element counts are impractical due to channel estimation overhead ($N$ pilots) and $\mathcal{O}(N^2)$ beamforming complexity [s:016][s:033]. The paper also models **self-interference** from feedback in active RISs and provides an ADMM+SUMT-based alternating optimization to suppress it, acknowledging this as a practical concern [s:008]. The power consumed by noise amplification must be accounted for in the active RIS power budget $P_A$, unlike passive RISs where all power goes to the desired signal [s:041].
