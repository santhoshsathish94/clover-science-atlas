---
schema_version: '2.1'
id: ARXIV-2109.11742
kind: solved_problem
title: Anomalous Loss Reduction Below Two-Level System Saturation in Aluminum Superconducting Resonators
year: 2021
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 839bdb4278dd3ed6ecafee3ffcc3d3b154e750b93e9ad8131237c755d45f133e
one_sentence_insight: Discrete TLS with finite bandwidths drop out of the loss sum as temperature narrows
  their Lorentzian response, causing anomalous loss reduction below saturation.
the_trick: Replace the continuous integral over TLS energy splittings with a discrete sum over individual
  coherent TLS, each contributing a Lorentzian whose width depends on temperature through Γ₂(T). When
  a TLS's bandwidth shrinks below its detuning from the resonator frequency, that TLS's contribution to
  loss vanishes rather than being averaged into a smooth constant, producing net loss reduction with cooling.
counterfactual: Without the discrete-TLS modification, both the standard tunneling model and the generalized
  tunneling model predict constant loss at low power and low temperature, making it impossible to reproduce
  the experimentally observed decrease of internal quality-factor loss with decreasing temperature below
  40 mK.
enabling_conditions:
- Approximately one coherent TLS resides within the resonator bandwidth for a TLS volume of about 100
  μm³, justifying discrete rather than continuous treatment.
- The transverse relaxation rate Γ₂(T) must be temperature-dependent and comparable to individual TLS
  detunings so that bandwidth narrowing causes discrete TLS to drop out.
- Excitation power must remain low enough that saturation broadening parameter κ stays near zero, preserving
  the narrow Lorentzian linewidths.
- Temperature must stay below roughly 150 mK so that thermal quasiparticles do not dominate loss and obscure
  the TLS mechanism.
problem_structure:
  objects: A discrete ensemble of two-level system (TLS) electric dipoles in amorphous dielectrics and
    metal-dielectric interfaces, each characterized by an energy splitting εₙ, transverse relaxation rate
    Γ₂, longitudinal relaxation rate Γ₁, and coupling to a superconducting coplanar-waveguide resonator
    mode at frequency ω.
  unknown: The internal quality-factor loss Qᵢ⁻¹ as a function of temperature and microwave excitation
    power, specifically its anomalous non-monotonic temperature dependence at low power.
  constraints: TLS are treated as quantum two-level systems with Lorentzian spectral response; the resonator
    operates in the few-photon regime (⟨n⟩ < 10⁶); temperature spans 6–150 mK; power spans the saturation
    and sub-saturation regimes; TLS are weakly coupled to fluctuators with jump rates γ below the resonator
    frequency scale.
  objective: Reproduce the experimentally measured temperature and power dependence of TLS dissipation,
    including the anomalous loss decrease below 40 mK at low power that prior models cannot explain.
  regime: Low-temperature (6–150 mK), low-to-moderate microwave power (⟨n⟩ < 10⁶), single-mode superconducting
    CPW resonator regime where TLS dissipation dominates over quasiparticle and BCS losses.
  invariants: Total number of TLS in the resonator volume is fixed; each TLS's energy splitting εₙ is
    a fixed material property; the resonator geometry and coupling are constant; the fundamental sum rule
    that TLS loss integrates over all TLS energies is preserved in the discrete reformulation.
failed_attempts:
- approach: Standard Tunneling Model (STM) with continuous TLS energy distribution
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The STM assumes a continuous distribution of TLS energies, which smooths out individual
    TLS resonances and predicts constant loss at low power and low temperature, making it structurally
    incapable of capturing the observed temperature-dependent loss reduction below saturation.
  span: s:028
- approach: Generalized Tunneling Model (GTM) with random telegraph noise from fluctuators
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The GTM successfully explains logarithmic power dependence at high excitation through
    fluctuator jump rates, but it still predicts the same temperature dependence as STM in the low-power
    limit because it retains the continuous TLS integral and cannot capture bandwidth-limited discrete
    TLS response.
  span: s:038
- approach: STM high-power saturation prediction (δ ∝ Ω⁻¹)
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The STM predicts that beyond TLS saturation the loss scales as Ω⁻¹ proportional to P_ab
    to the power of −0.5, but the measured power dependence shows a much slower exponent of about −0.15,
    indicating the continuous-distribution saturation model breaks down in the actual experimental regime.
  span: s:028
operator_interface:
  requires:
  - A continuous distribution of resonant two-level degrees of freedom that can be truncated to a finite
    discrete ensemble within the probe bandwidth
  - Each ensemble member has a Lorentzian response whose linewidth is a tunable function of an external
    control parameter (temperature, drive power)
  - The probe frequency is fixed and known, so detuning of each member from the probe is well-defined
  produces:
  - A control-parameter-dependent aggregate response that is non-monotonic, exhibiting sharp drops when
    individual members fall outside the probe bandwidth
  - '{''Per-member spectral assignment'': ''which discrete resonators contribute, which drop out, as a
    function of control parameter''}'
  conflicts_with:
  - High drive power where saturation broadening washes out discrete linewidth structure and restores
    continuous-distribution behavior
  - Regime where thermal quasiparticles or other broadband loss channels dominate and obscure the discrete-TLS
    spectral features
operator_card:
  operator_class: renormalization_or_coarse_graining
  abstract_form: 'Replace a continuous integral over a distribution of resonant two-level responses with
    a discrete sum over individual members, exploiting the fact that each member''s finite response bandwidth
    can fall below its detuning from the probe, causing it to drop out of the aggregate rather than being
    averaged into a smooth constant.

    '
  before_state: 'A continuous distribution of resonant two-level systems, each contributing a Lorentzian
    response to an aggregate observable, integrated over energy splittings to yield a smooth, temperature-independent
    loss at low drive and low temperature.

    '
  obstacle: 'The continuous integral smooths over individual resonances, making the aggregate response
    insensitive to the finite bandwidth of any single resonant element; the integral always yields a constant
    loss below saturation regardless of temperature, contradicting measurements that show anomalous loss
    reduction with cooling.

    '
  transformation: 'Discretize the integral over resonant energy splittings into a sum over individual
    coherent two-level systems whose number within the probe bandwidth is approximately finite (order
    unity per coherence volume). Each discrete member contributes a Lorentzian whose width scales with
    a temperature-dependent relaxation rate; as the control parameter reduces the linewidth below a member''s
    detuning, that member''s contribution vanishes, producing a net decrease in aggregate response.

    '
  invariant_exploited: 'The Lorentzian lineshape identity: for a fixed detuning Δ, the response scales
    as Γ/(Γ² + Δ²), which transitions from ∝ 1/Γ (near-resonant, Δ ≪ Γ) to ∝ Γ/Δ² (far-detuned, Δ ≫ Γ)
    as Γ decreases. The sign change in Γ-dependence across the detuning threshold is the structural invariant
    that enables net loss reduction when the ensemble is discrete.

    '
  cost_paid: 'Requires knowledge of individual resonant-element parameters (energy splittings, relaxation
    rates) rather than just their continuous distribution; valid only when the number of coherent elements
    within the probe bandwidth is small enough that discreteness matters (order-unity per coherence volume);
    breaks down when saturation broadening or external noise restores effective continuity.

    '
  preconditions:
  - The number of coherent resonant elements within the probe bandwidth is finite and small (order unity
    per coherence volume), so that individual spectral features are resolvable
  - Each element has a Lorentzian response whose linewidth depends on a tunable external control parameter
  - The probe frequency is fixed and known, enabling computation of per-element detuning
  - The control parameter range spans the linewidth-to-detuning crossover for at least some ensemble members
  failure_modes:
  - At high drive power, saturation broadening widens each element's response beyond its detuning, washing
    out the discrete-dropout effect and restoring continuous-distribution behavior
  - When the number of resonant elements within the bandwidth is large, the discrete sum reverts to a
    continuous integral and the anomalous effect vanishes
  - When a competing broadband loss mechanism (e.g., thermal quasiparticles) dominates, the discrete-TLS
    spectral features are obscured
  - When fluctuator-induced broadening exceeds the detuning spread, all elements remain in-band and no
    dropout occurs
sources:
- id: ARXIV-2109.11742
  title: Anomalous Loss Reduction Below Two-Level System Saturation in Aluminum Superconducting Resonators
  url: https://arxiv.org/abs/2109.11742
solves:
- P-anomalous-loss-reduction-below-two-level-system-saturati
uses:
- lorentzian_resonance_response
- discrete_ensemble_summation
- temperature_dependent_linewidth_scaling
breaks_obstacle:
- continuous_integral_smoothing_of_discrete_resonances
- constant_loss_prediction_below_saturation
depends_on: []
combines_with:
- ARXIV-1903.02560
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 51.79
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
    exec_on: eng-04
    box: BoxB
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** In aluminum superconducting coplanar-waveguide resonators, TLS loss can *decrease* as temperature is lowered below the TLS saturation regime, contrary to the long-standing expectation of constant loss, because a discrete ensemble of TLS has finite response bandwidths that shrink with temperature and power [s:002].
- **The Trick:** Replace the continuous TLS integral over energy splittings with a discrete sum over individual resonant TLS, so that when each TLS's Lorentzian response bandwidth $\Gamma_2 + \Gamma_\text{f}/\sqrt{1+\kappa}$ drops below its detuning $|\varepsilon_n/\hbar - \omega|$, that TLS's contribution to loss vanishes rather than being averaged into a smooth constant [s:042].
- **Counterfactual:** Without the discrete-TLS modification, the standard tunneling model predicts constant loss at low power and low temperature, and the generalized tunneling model with fluctuators also predicts the same temperature dependence as STM in the low-power limit, failing to reproduce the observed loss reduction [s:038].

## 1. What Was the Problem?
Superconducting resonators used in qubit readout and kinetic inductance detectors suffer from two-level system (TLS) dissipation that dominates loss in the few-photon, low-temperature regime [s:002]. TLS are ubiquitous electric dipoles in amorphous solids and defects at metal-vacuum, metal-dielectric, and dielectric-vacuum interfaces [s:004]. For decades, TLS loss was believed to be constant at low microwave power and low temperature below TLS saturation [s:005]. However, measurements on a capacitively-coupled aluminum half-wavelength CPW resonator on sapphire revealed that at low excitation powers ($\langle n \rangle < 10^6$), the internal loss $Q_\text{i}^{-1}$ anomalously *increases* from the base temperature of 6 mK to a peak at 40 mK, then *decreases* with further cooling from 40 mK down to 10 mK [s:015]. This loss decrease with decreasing temperature had not been explicitly acknowledged in prior work on microwave superconducting resonators [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard tunneling model (STM) predicts that TLS loss is constant at low power and low temperature, following $\delta_\text{TLS} \propto \tanh(\hbar\omega / 2k_\text{B}T) / \sqrt{1 + (\Omega/\Omega_\text{c})^2}$ [s:028]. At high power beyond saturation, STM predicts $\delta_\text{TLS} \sim \Omega^{-1} \propto P_\text{ab}^{-0.5}$, but the measured power dependence is much slower, with a fitted exponent around $-0.15$ [s:028]. The generalized tunneling model (GTM), which adds random telegraph noise from fluctuators, successfully explains the logarithmic power dependence at high excitation [s:034], but it still predicts the same temperature dependence as STM in the low-power limit [s:038]. No existing model predicted a strong temperature dependence of loss below TLS saturation [s:021]. The core bottleneck was that all prior models assumed a *continuous* distribution of TLS energies, which smooths out individual TLS resonances and cannot capture the bandwidth-limited response of a small discrete ensemble [s:038].

## 3. What Solution Worked
The authors proposed replacing the continuous integral over TLS energy splittings with a discrete sum over individual coherent TLS near the resonance frequency [s:042]. The key equation becomes $\delta_\text{TLS} = \frac{P_0 d_0^2 \Delta\varepsilon}{3\hbar\epsilon_\text{r}\epsilon_0}\ln\left(\frac{\Gamma_1}{\gamma_\text{min}}\right)\sum_n \tanh\left(\frac{\varepsilon_n}{2k_\text{B}T}\right)\frac{\Gamma_2 + \Gamma_\text{f}/\sqrt{1+\kappa}}{(\Gamma_2\sqrt{1+\kappa}+\Gamma_\text{f})^2 + (\varepsilon_n/\hbar - \omega)^2}$ [s:042]. This discrete formulation is justified because the number of coherent TLS inside the resonator bandwidth is approximately 1 for a TLS volume around $100\;\mu\text{m}^3$, and individual TLS have been observed in microwave resonators in many prior works [s:042]. The discrete sum naturally produces temperature-dependent loss because each TLS's Lorentzian response has a temperature-dependent width $\Gamma_2(T)$, and when this width falls below the detuning from the resonator frequency, that TLS's contribution to loss drops sharply [s:042].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Device fabrication and measurement:** A 70 nm aluminum half-wavelength CPW resonator on sapphire was fabricated with a tapered center conductor (50 μm down to 1 μm) and capacitively coupled through 5 μm gaps, with a fundamental resonance near 3.644 GHz [s:008][s:011]. Very low power microwave measurements used a 1 Hz IF bandwidth and 400 kHz span with 5 averages for high SNR [s:010].
2. **Observation of anomalous loss:** At low power ($\langle n \rangle < 10^6$), loss peaked at 40 mK and then decreased with further cooling, while at high power ($\langle n \rangle > 10^6$) loss was constant at low temperatures as expected [s:015].
3. **STM baseline:** The standard tunneling model predicts constant loss at low power and low temperature, which fails to capture the observed temperature dependence [s:028]. The power dependence also deviates, showing a slower-than-predicted exponent of about $-0.15$ instead of $-0.5$ [s:028].
4. **GTM fluctuator mechanism:** Fluctuators with jump rates $\gamma \gtrsim \Omega, \Gamma_1, \Gamma_2$ produce logarithmic power dependence $\delta \propto m\delta_0 \ln(\gamma_\text{max}/\Omega)$ at high power, matching the data's high-power behavior [s:034]. But GTM still predicts STM-like temperature dependence at low power [s:038].
5. **Discrete TLS modification:** By replacing the continuous integral with a discrete sum over individual TLS, each TLS contributes a Lorentzian whose width $\Gamma_2\sqrt{1+\kappa} + \Gamma_\text{f}$ is temperature-dependent [s:042]. As temperature decreases, $\Gamma_2$ decreases, narrowing each TLS's response. For a discrete TLS with detuning $|\varepsilon_n/\hbar - \omega|$ larger than its bandwidth, the loss contribution from that TLS drops, producing the observed anomalous loss reduction [s:042].

## 5. Concrete Walkthrough / Core Equation
Consider a simplified discrete-TLS loss model with two TLS near resonance, each contributing a Lorentzian term whose width depends on temperature through $\Gamma_2(T)$ [d:toy_check]. We set up two TLS with energy splittings $\varepsilon_1$ and $\varepsilon_2$ detuned from the resonator frequency $\omega$, and compute how the total loss changes as $\Gamma_2$ decreases with temperature. When $\Gamma_2$ is large (high temperature), both TLS contribute significantly. When $\Gamma_2$ becomes small (low temperature), the detuned TLS drops out of the sum, reducing total loss.

```python
# [d:toy_check]
import numpy as np

# --- Parameters (all in Hz, converted to rad/s where needed) ---
omega = 2.0 * np.pi * 3.644e9          # resonator angular frequency (rad/s)

# Two TLS slightly detuned from resonance
eps1 = omega * 1.001                    # TLS 1: detuning = 0.001 * omega
eps2 = omega * 1.005                    # TLS 2: detuning = 0.005 * omega

# Temperature-dependent transverse relaxation rate (rad/s)
Gamma2_high = 2.0 * np.pi * 5.0e6      # high-T: broad Lorentzian (5 MHz half-width)
Gamma2_low  = 2.0 * np.pi * 0.5e6      # low-T:  narrow Lorentzian (0.5 MHz half-width)

Gamma_f = 0.0                           # no fluctuator broadening in this toy
kappa   = 0.0                           # low power, no saturation broadening

def lorentzian_loss(eps, Gamma2):
    """Single-TLS Lorentzian loss (tanh factor set to 1 for simplicity)."""
    return Gamma2 / (Gamma2**2 + (eps - omega)**2)

# --- Compute per-TLS contributions at both temperatures ---
L1_high = lorentzian_loss(eps1, Gamma2_high)
L1_low  = lorentzian_loss(eps1, Gamma2_low)
L2_high = lorentzian_loss(eps2, Gamma2_high)
L2_low  = lorentzian_loss(eps2, Gamma2_low)

# --- Assertions ---

# 1. On-resonance-like TLS: loss INCREASES as Gamma2 shrinks (1/Gamma2 scaling)
#    Only true when detuning << Gamma2, so detuning must be much smaller than Gamma2_low
assert eps1 - omega < Gamma2_low, \
    "Precondition: detuning of TLS 1 must be smaller than Gamma2_low for loss to increase"
assert L1_low > L1_high, \
    "TLS near resonance: loss must increase when Gamma2 decreases (1/Gamma2 scaling)"

# 2. Far-detuned TLS: loss DECREASES as Gamma2 shrinks (Lorentzian tail)
assert L2_low < L2_high, \
    "Far-detuned TLS: loss must decrease when Gamma2 drops below detuning"

# 3. Net effect: total loss DECREASES because the far-detuned TLS drops out
#    more than the near-resonant TLS rises
total_high = L1_high + L2_high
total_low  = L1_low  + L2_low
assert total_low < total_high, \
    "Total discrete-TLS loss must decrease when Gamma2 shrinks below detunings"

# 4. The decrease is driven by the far-detuned TLS dropping out:
#    its loss reduction exceeds the near-resonant TLS loss increase
assert (L2_high - L2_low) > (L1_low - L1_high), \
    "Far-detuned TLS loss reduction must exceed near-resonant TLS loss increase"

# 5. Verify the 1/Gamma2 scaling for an exactly-on-resonance TLS
eps_res = omega
L_res_high = lorentzian_loss(eps_res, Gamma2_high)
L_res_low  = lorentzian_loss(eps_res, Gamma2_low)
ratio = L_res_low / L_res_high
assert abs(ratio - Gamma2_high / Gamma2_low) < 1e-10, \
    "On-resonance TLS loss must scale as 1/Gamma2"

print("All assertions passed. Discrete TLS model reproduces anomalous loss reduction.")
```
[d:toy_check]

## 6. Verification & Where It Breaks
The model was verified by fitting the measured internal loss $Q_\text{i}^{-1}$ as a function of power at multiple temperatures on the aluminum CPW resonator [s:022]. The discrete-TLS formula reproduces the observed anomalous loss decrease below 40 mK at low power, which neither STM nor GTM can explain [s:038][s:042]. The model's validity rests on the assumption that only approximately one coherent TLS lies within the resonator bandwidth for a volume of about $100\;\mu\text{m}^3$, consistent with prior observations of individual TLS in microwave resonators [s:042]. The model breaks down at high excitation power where $\Omega \gtrsim \Gamma_2$, because TLS saturation broadens the response width via $\kappa = \Omega^2\Gamma_1^{-1}\Gamma_2^{-1}$, washing out the discrete-TLS effect and restoring the continuous-distribution behavior [s:026][s:034]. Above 150 mK, thermal quasiparticles dominate the loss and obscure the TLS mechanism entirely [s:015]. The model also assumes weakly-coupled low-$\gamma$ fluctuators; strongly-coupled fluctuators with $\gamma \gtrsim \Omega, \Gamma_1, \Gamma_2$ produce a separate logarithmic power regime that saturates to a constant at low power and does not affect the anomalous temperature dependence [s:034].
