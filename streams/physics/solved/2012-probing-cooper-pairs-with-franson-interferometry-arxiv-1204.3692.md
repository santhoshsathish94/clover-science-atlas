---
schema_version: '2.1'
id: ARXIV-1204.3692
kind: solved_problem
title: Probing Cooper Pairs with Franson Interferometry
year: 2012
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 413fa4f1589259e5dffefecfb84d1e4df62a61bfe168295808356117d3e362a3
one_sentence_insight: A Franson interferometer fed by Cooper-pair electrons reveals
  spatial pair coherence through coincidence oscillations whose period distinguishes
  genuine two-particle interference from single-electron effects.
the_trick: Tune the interferometer path imbalance δL relative to the pair coherence
  length Δx so that single-particle contributions either vanish (high imbalance, δL
  ≫ Δx) or can be averaged away by randomizing the relative phase φ. In the high-imbalance
  regime the coincidence rate oscillates with period π—half the single-particle period—because
  only the LL+SS two-particle paths survive, directly encoding the Cooper-pair de
  Broglie wavelength λ_pair = λ_F/2.
counterfactual: Without the imbalance tuning or phase randomization, the coincidence
  signal oscillates with period 2π, which is indistinguishable from ordinary single-electron
  interference and carries no information about the pair as a composite object.
enabling_conditions:
- Superconducting source biased inside the quasiparticle gap (0 < eV ≤ |Δ|) so only
  Cooper-pair emission is allowed
- Two unbalanced Mach-Zehnder interferometers with controlled path imbalance δL and
  phases φ_L, φ_R
- Coincidence detection between output ports (L,−) and (R,−) with sufficient time
  resolution to resolve bunching
- Formal equivalence between BCS state and fermionic two-mode squeezed state enabling
  Franson rate mapping
problem_structure:
  objects: Cooper pairs emitted from a superconducting BCS source into two one-dimensional
    metallic leads, each lead feeding an unbalanced Mach-Zehnder interferometer with
    path imbalance δL and phase offsets φ_L, φ_R.
  unknown: The spatial two-particle wave function of the emitted Cooper pair, specifically
    the center-of-mass de Broglie wavelength and the internal coherence length proportional
    to Pippard's length ξ.
  constraints: Bias voltage must stay inside the quasiparticle gap to block single-quasiparticle
    emission. The pair coherence length Δx (~10 μm) is much larger than the Fermi
    wavelength λ_F (~0.5 nm), making high-imbalance operation experimentally challenging.
    Coincidence counts must be distinguished from single-particle interference patterns.
  objective: Identify the period of coincidence oscillations (π vs 2π) as a diagnostic
    that separates genuine two-particle Cooper-pair interference from single-electron
    interference.
  regime: Mesoscopic superconducting hybrid regime where the superconducting gap Δ
    is nonzero, the Fermi wavelength is sub-nanometer, and the pair coherence length
    spans micrometers, requiring careful tuning of interferometer imbalance relative
    to Δx.
  invariants: The sum phase φ_L + φ_R controls the surviving two-particle interference
    term and is held fixed during randomization. The coincidence rate structure maps
    onto the optical Franson formula via k₀ → k_F and c → v_F, preserving the LL+SS
    versus LS/SL decomposition.
failed_attempts:
- approach: Low-imbalance coincidence measurement (δL ≪ Δx) to observe pair coherence
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In the low imbalance regime the coincidence rate oscillates with
    period 2π, which is identical to the single-particle interference period, so the
    signal cannot be attributed to genuine two-particle Cooper-pair coherence rather
    than independent electron interference.
  span: s:016
- approach: Spin-entanglement proposals targeting Cooper-pair correlations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Prior proposals focused on spin degrees of freedom of the Cooper
    pair, leaving the spatial two-particle wave function—including Pippard-length
    coherence and center-of-mass de Broglie wavelength—unmeasured.
  span: s:005
- approach: High-imbalance regime (δL ≫ Δx) as a direct experimental strategy
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Although high imbalance cleanly isolates period-π pair interference
    by suppressing LS and SL terms, the required path difference Δx ~ 10 μm is enormous
    compared to λ_F ~ 0.5 nm, making fabrication and phase control of such unbalanced
    electron interferometers extremely difficult in practice.
  span: s:034
operator_interface:
  requires:
  - A correlated two-particle source emitting into two separate detection channels
  - Two unbalanced interferometers with independently tunable path-length difference
    δL and phase φ
  - Coincidence-detection capability with time resolution finer than the correlation
    bunching timescale
  - A controllable relative phase between the two interferometer arms (or ability
    to randomize it)
  produces:
  - Coincidence oscillations whose period (π vs 2π) unambiguously distinguishes genuine
    two-particle coherence from single-particle interference
  - Quantitative access to the spatial coherence length of the correlated pair source
  conflicts_with:
  - Detector time resolution coarser than the pair-bunching timescale, destroying
    coincidence discrimination
  - Inability to achieve δL ≫ Δx AND inability to randomize φ, leaving both regimes
    inaccessible
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Two correlated signals are routed through separate unbalanced interferometers
    so that tuning the path-length imbalance and randomizing relative phases selectively
    suppresses single-channel interference terms, leaving only coincidence oscillations
    whose period reveals the coherence structure of the correlated source.

    '
  before_state: 'A correlated pair source emits into two channels, each feeding an
    interferometer; coincidence counts between output ports contain a mixture of single-particle
    interference (period 2π) and genuine two-particle interference (period π), but
    the two contributions are entangled in the same signal and cannot be distinguished
    by single-channel detection alone.

    '
  obstacle: 'Single-particle interference produces the same functional form of oscillation
    as two-particle interference in the low-imbalance regime, making it impossible
    to attribute observed coherence to the composite pair rather than to independent
    constituents; additionally, the path-length imbalance needed to suppress single-particle
    terms may be orders of magnitude larger than the coherence length scale, creating
    a practical scale-mismatch barrier.

    '
  transformation: '(1) Set the interferometer path-length imbalance δL so that single-particle
    cross-terms (LS, SL) are either suppressed by δL ≫ Δx or averaged away by randomizing
    the relative phase φ while holding the sum phase fixed; (2) measure coincidence
    rates as a function of the controlled phase; (3) identify the oscillation period—period
    π confirms two-particle coherence, period 2π indicates residual single-particle
    contamination.

    '
  invariant_exploited: 'The coincidence rate of a two-mode squeezed (or BCS-pair)
    state factorizes into LL+SS terms oscillating at period π and LS+SL terms oscillating
    at period 2π; these terms occupy distinct frequency sectors in the phase domain,
    so sufficiently large δL or phase randomization acts as a high-pass filter that
    isolates the π-period component.

    '
  cost_paid: 'Requires either a large path-length imbalance (δL ≫ Δx, which may be
    experimentally demanding when Δx is much larger than the constituent wavelength)
    or ensemble averaging over randomized relative phases; also requires coincidence
    detection with time resolution finer than the correlation timescale, which limits
    the accumulation time and increases statistical noise.

    '
  preconditions:
  - A source that emits correlated pairs into two distinguishable output channels
  - Two interferometers with independently tunable path lengths and phases
  - Coincidence-detection electronics with sufficient time resolution
  - The pair coherence length Δx must be well-defined and finite (nonzero)
  failure_modes:
  - Detector time resolution too coarse to resolve pair bunching, collapsing coincidence
    information into a flat rate
  - Both δL ≫ Δx and phase randomization simultaneously infeasible, leaving only the
    ambiguous low-imbalance regime
  - Source emits uncorrelated particles (no pair coherence), yielding no π-period
    component regardless of tuning
  - Interferometer phase instability during measurement washes out both single-particle
    and pair interference fringes
sources:
- id: ARXIV-1204.3692
  title: Probing Cooper Pairs with Franson Interferometry
  url: https://arxiv.org/abs/1204.3692
solves:
- P-probing-cooper-pairs-with-franson-interferometry
uses:
- unbalanced-path-interferometry
- coincidence-rate-filtering
- phase-randomization-suppression
breaks_obstacle:
- single-particle-interference-mimics-pair-coherence
- path-imbalance-scale-mismatch
depends_on: []
combines_with:
- W2252795400
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 48.64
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A Franson interferometer—two unbalanced Mach-Zehnder interferometers fed by the two electrons of a Cooper pair—can reveal the pair’s spatial coherence through current-current coincidences, separating single-electron interference from genuine two-particle interference [s:002][s:005].
- **The Trick:** Tune the interferometer imbalance $\delta L$ and phase $\phi$ so that single-particle contributions either dominate or cancel, leaving coincidence oscillations whose period identifies the Cooper-pair de Broglie wavelength $\lambda_{\text{pair}}=\pi/k_F=\lambda_F/2$ [s:032].
- **Counterfactual:** If the setup stayed only in the low imbalance regime $\delta L\ll\Delta x$, the coincidence oscillation would have period $2\pi$ and could be explained by independent single-electron interference, not by the Cooper pair as one composite object [s:016][s:021].

## 1. What Was the Problem?
The problem was to detect coherence properties of Cooper pairs emitted by tunneling from a superconductor into two one-dimensional channels, not merely to observe that pairs are emitted [s:002]. The relevant target was the spatial two-particle wave function, including both the internal coherence proportional to Pippard’s length and the center-of-mass de Broglie wavelength [s:002][s:033]. Prior proposals mentioned in the paper focused on spin degrees of freedom, while this work targeted spatial coherence of the emitted Cooper pair [s:005]. The measurement had to work with current-current correlations after Mach-Zehnder interferometers, where ordinary single-particle interference could mimic pair coherence [s:003][s:016]. The practical obstacle was that the useful pair length scale could be much larger than the electron wavelength scale, making direct high-imbalance operation difficult [s:034].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not the absence of a Cooper-pair source; electron emission into separate metallic leads had already been realized [s:037]. The bottleneck was distinguishing genuine two-particle coherence from single-particle interference in coincidence counts [s:013][s:021]. In the low imbalance regime $\delta L\ll\Delta x$, the coincidence rate oscillates with period $2\pi$, but the same oscillation appears in single-particle detection, so it is not a distinctive pair signature [s:016]. In the high imbalance regime $\delta L\gg\Delta x$, single-particle terms vanish and the coincidence rate oscillates with period $\pi$, but requiring such a large path difference is challenging because $\Delta x\sim10\,\mu\text{m}$ while $\lambda_F\sim0.5\,\text{nm}$ [s:017][s:034]. Spin-entanglement proposals also did not address the spatial wave function targeted here [s:005].

## 3. What Solution Worked
The working solution was to apply Franson interferometry to Cooper pairs emitted from a superconductor into two metallic leads, using the formal equivalence between the BCS state and a fermionic version of a two-mode squeezed state [s:023][s:036]. The experiment measures coincidences between output ports $(L,-)$ and $(R,-)$ after each electron passes through its own unbalanced Mach-Zehnder interferometer [s:010][s:030]. The coincidence rate has the same structural form as the optical Franson rate after substituting $k_0\to k_F$ and $c\to v_F$ [s:030]. The paper then gives two operating strategies: use high imbalance $\delta L\gg\Delta x$ to expose period-$\pi$ pair interference, or randomize $\varphi=(\varphi_L-\varphi_R)/2$ while keeping $\varphi_L+\varphi_R$ fixed to suppress single-particle coherence even in low imbalance [s:031][s:032][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. A superconducting source $S$ is attached to two one-dimensional leads $L$ and $R$, and the BCS state is treated as a fermionic two-mode squeezed state for Cooper-pair emission [s:023][s:024].  
2. The leads are biased inside the quasiparticle gap, $0<eV_L=eV_R=eV\le|\Delta|$, so quasiparticle emission is blocked and Cooper-pair emission is the allowed process [s:027].  
3. After propagation through the Mach-Zehnder interferometers, the coincidence rate contains LL+SS, LS, and SL contributions, with phases controlled by $\phi$ and $\delta L$ [s:015][s:030].  
4. In low imbalance $\delta L\ll\Delta x$, the coincidence rate has period $2\pi$, matching single-electron interference and therefore failing to isolate pair coherence [s:016][s:031].  
5. In high imbalance $\delta L\gg\Delta x$, LS and SL terms are negligible, leaving period-$\pi$ oscillations that identify the Cooper pair as a single composite object [s:017][s:032].  
6. The transition between regimes measures $\Delta x$, which is proportional to Pippard’s length $\xi$ [s:033].  
7. If high imbalance is impractical, randomizing $\varphi$ suppresses single-particle coherence while preserving period-$\pi$ pair interference [s:022][s:034].

## 5. Concrete Walkthrough / Core Equation
Toy check: choose $k_F=1$, $\delta L=10$, and $\varphi_L=\varphi_R=0$, so $\phi=k_F\delta L=10$ [d:toy_check]. The paper’s high-imbalance coincidence rate is proportional to $\cos^2\phi$, while the low-imbalance rate is proportional to $(1-\cos\phi)^2$ [s:017][s:016]. The key relation is that high imbalance removes LS and SL terms, leaving only LL+SS interference with half the period [s:017][s:032]. The code below evaluates the phase factor and checks that a half-period phase shift flips the high-imbalance coincidence signal, which is the mathematical signature used to identify pair interference [d:toy_check].
```python
# [d:toy_check]
import numpy as np

kF = 1.0
deltaL = 10.0
phiL = 0.0
phiR = 0.0

phi = kF * deltaL + 0.5 * (phiL + phiR)

# High-imbalance coincidence term from Eq. (high): N2 ~ |Phi(0)|^2 cos^2(phi).
# Set |Phi(0)|^2 = 1 for a dimensionless toy check. [s:017]
high = np.cos(phi)**2

# A half-period phase shift must flip cos^2(phi) about its mean. [d:toy_check]
phi_half = phi + np.pi
high_half = np.cos(phi_half)**2

assert np.isclose(high, high_half)
assert np.isclose(np.cos(phi_half), -np.cos(phi))

# Low-imbalance term from Eq. (low): N2 ~ |Phi(0)|^2 (1 - cos(phi))^2. [s:016]
low = (1 - np.cos(phi))**2
low_half = (1 - np.cos(phi_half))**2

# The low-imbalance signal is not invariant under a half-period shift. [d:toy_check]
assert not np.isclose(low, low_half)
```

## 6. Verification & Where It Breaks
Verification is built into the coincidence pattern: period $2\pi$ signals single-electron interference, while period $\pi$ signals two-particle interference from LL+SS paths [s:016][s:017][s:032]. The high imbalance condition $\delta L\gg\Delta x$ is the cleanest check because it suppresses LS and SL contributions and makes single-particle counts constant [s:017]. The randomization procedure is a fallback when $\delta L\gg\Delta x$ is hard to realize, because it keeps $\varphi_L+\varphi_R$ fixed while randomizing $\varphi=(\varphi_L-\varphi_R)/2$ [s:022][s:034]. The scheme breaks when time resolution is too coarse for bunching detection, since bunching is lost if detector time resolutions are not very fine and accumulation time $T$ is relatively long [s:035]. It also faces experimental challenges in realizing electron beam splitters and controlling relative phases in Mach-Zehnder interferometers [s:037].
