---
schema_version: '2.1'
id: ARXIV-1102.3841
kind: solved_problem
title: Rare earth spin ensemble magnetically coupled to a superconducting resonator
year: 2011
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: bf56bd15f8d342f2e7ecb4ee39a52c168079a036cefd39fce8da904dd18180ff
one_sentence_insight: A dilute erbium spin ensemble magnetically coupled to a superconducting
  resonator achieves collective coupling strong enough to bridge microwave and optical
  quantum domains.
the_trick: Erbium-167 ions possess a large unquenched orbital angular momentum yielding
  a magnetic moment of roughly 7 Bohr magnetons, which gives a spin tuning rate of
  about 200 GHz per Tesla. This enormous tuning rate lets the spin transitions be
  swept into resonance with GHz superconducting resonators at bias fields as low as
  55 mT, well within the superconducting operating window. Combined with the collective
  sqrt(N) enhancement from the spin ensemble, the coupling strength exceeds the resonator
  decay rate, pushing the system into the strong-coupling regime.
counterfactual: Without the large unquenched orbital moment of Er³⁺, one would need
  prohibitively high magnetic fields to tune spin transitions into the microwave range,
  destroying superconductivity in the resonator. Without the collective sqrt(N) enhancement,
  single-spin coupling would be far too weak to overcome resonator losses, making
  quantum state transfer impossible.
enabling_conditions:
- Er³⁺ unquenched orbital moment (~7 μB) providing ~200 GHz/T spin tuning rate compatible
  with superconducting field limits
- High-Q superconducting coplanar resonator (Q ≈ 32000) to minimize photon loss rate
  κ
- Precise crystal orientation (θ=90°, φ=−60°) to maximize g-factor and align spin
  transitions with the resonator mode
- Dilute doping (0.02% Er³⁺ in Y₂SiO₅) to maintain spin coherence while enabling collective
  coupling
- Er³⁺ intrinsic telecom C-band optical transition (1.54 μm) for eventual fiber-network
  compatibility
problem_structure:
  objects: A dilute paramagnetic spin ensemble (Er³⁺:Y₂SiO₅) magnetically coupled
    to a superconducting coplanar-waveguide resonator, described by the Tavis-Cummings
    Hamiltonian with electronic Zeeman, hyperfine, nuclear quadrupole, and nuclear
    Zeeman terms.
  unknown: The collective spin-resonator coupling strength v, the effective spin linewidth
    Γ*, and the cooperativity C = v²/(κΓ*), which together determine whether strong
    coupling and a viable hybrid quantum interface are achievable.
  constraints: The bias magnetic field must remain below ~100 mT to preserve superconductivity
    of the Nb resonator. The spin ensemble linewidth Γ* must be narrow enough relative
    to v for meaningful coupling. Crystal misalignment must stay below ~0.4° to avoid
    inhomogeneous broadening. The probe power must remain at the single-photon level
    (~1 fW) to stay in the linear-response regime.
  objective: Maximize the cooperativity C = v²/(κΓ*) to demonstrate strong magnetic
    coupling between the spin ensemble and the resonator, enabling coherent microwave-optical
    transduction.
  regime: Dilute-spin, low-temperature (0.3–1.5 K), low-field (≤55 mT), single-photon-probe,
    linear-response regime where the Tavis-Cummings dispersive approximation holds
    and collective coupling scales as sqrt(N).
  invariants: Total spin number N in the ensemble is fixed by doping concentration
    and crystal volume. The resonator frequency ω₀ and intrinsic quality factor Q
    are set by geometry and fabrication. The g-factor anisotropy is fixed by crystal
    orientation relative to the magnetic field. The hyperfine structure of ¹⁶⁷Er (I
    = 7/2) provides a fixed spectral fingerprint.
failed_attempts:
- approach: Standard paramagnetic spin ensembles with small magnetic moments integrated
    with superconducting circuits
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Ions with small magnetic moments require very high bias magnetic
    fields to tune their spin transitions into the GHz microwave range, which exceeds
    the critical field of superconducting materials and destroys the resonator's superconductivity
    or demands prohibitively complex magnetic shielding.
  span: s:011
- approach: Direct microwave-to-optical frequency conversion without a shared matter
    interface
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The vast frequency mismatch between microwave photons (~GHz) and
    optical photons (~hundreds of THz) makes direct coupling impossible; no material
    or mechanism existed that simultaneously couples to both frequency regimes to
    enable reversible quantum state transfer.
  span: s:005
- approach: Single-spin coupling to superconducting resonators without collective
    enhancement
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The single-spin coupling strength to a resonator is orders of magnitude
    too weak to overcome the resonator decay rate κ, making the cooperativity C ≪
    1 and preventing any observable strong-coupling effect without the sqrt(N) collective
    enhancement provided by a macroscopic spin ensemble.
  span: s:007
operator_interface:
  requires:
  - A dilute spin ensemble with a large unquenched orbital moment yielding a high
    magnetic tuning rate (GHz/T) compatible with low bias fields
  - A high-Q superconducting resonator whose decay rate kappa is well below the collective
    coupling strength v (cooperativity C > 1)
  - Precise crystallographic orientation to maximize the g-factor projection along
    the applied field
  - Spin ensemble linewidth Gamma* and collective coupling v extractable from dispersive
    Lorentzian fitting of transmission spectra
  produces:
  - A hybrid quantum interface with verified avoided level crossings between spin
    transitions and a resonator mode, enabling reversible microwave-optical state
    transfer
  - Quantified cooperativity C = v^2 / (kappa * Gamma*) confirming strong coupling
    regime
  - Temperature-dependent coupling strength following tanh(hbar*omega_0 / 2*k_B*T),
    certifying spin-ensemble origin
  conflicts_with:
  - High excitation photon numbers (>10^5) where linear Tavis-Cummings response breaks
    down
  - Crystal misalignment beyond ~0.4 degrees causing inhomogeneous broadening that
    swamps the coupling
  - Spin linewidth Gamma* exceeding collective coupling v, preventing normal-mode
    splitting even at C > 1
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A dilute ensemble of N two-level quantum emitters with large individual
    coupling constants is collectively coupled to a single high-Q resonant mode, reducing
    a cross-domain transduction problem (incompatible frequency regimes) to a single
    hybridized quantum system whose eigenfrequencies are tunable via an external control
    parameter.

    '
  before_state: 'Two quantum subsystems operating in disjoint frequency domains (microwave
    and optical) with no direct coupling pathway; each subsystem individually satisfies
    its own coherence requirements but cannot exchange quantum states.

    '
  obstacle: 'The vast frequency mismatch between the two domains prevents direct state
    transfer, and standard emitters lack sufficient magnetic moment to tune transitions
    into the shared resonator''s frequency range at bias fields compatible with one
    subsystem''s operating constraints.

    '
  transformation: 'Select an emitter species with a large unquenched angular momentum
    (high magnetic moment), orient its host crystal to maximize the coupling g-factor
    projection, and exploit sqrt(N) collective enhancement of the ensemble-resonator
    coupling so that the hybridized system''s coupling strength exceeds both subsystem
    decay rates, creating avoided level crossings that mediate bidirectional state
    transfer.

    '
  invariant_exploited: 'The collective coupling strength scales as sqrt(N) times the
    single-emitter coupling, exploiting the permutation symmetry of identical emitters
    coupled to a common photonic mode (Tavis-Cummings symmetry). The dispersive frequency
    shift formula preserves the sign and magnitude relationship between detuning and
    coupling strength, enabling parameter extraction from transmission spectroscopy.

    '
  cost_paid: 'Requires cryogenic temperatures (sub-Kelvin) to maintain spin polarization;
    precise crystallographic alignment (sub-degree tolerance); dilute doping to avoid
    inhomogeneous broadening; the spin ensemble linewidth Gamma* remains finite and
    inhomogeneous, limiting the regime where normal-mode splitting is observable (v
    > Gamma* not achieved).

    '
  preconditions:
  - Emitter species possesses a large unquenched orbital moment yielding a magnetic
    tuning rate high enough to reach target frequencies at low bias fields
  - Host crystal can be grown or doped at sufficient dilution to maintain narrow inhomogeneous
    linewidth
  - A high-Q resonator exists at the target frequency with decay rate kappa sufficiently
    small relative to achievable collective coupling
  - External magnetic field can be applied with precise angular control relative to
    crystal axes
  failure_modes:
  - High excitation photon numbers drive the system beyond the linear-response Tavis-Cummings
    regime, invalidating the dispersive shift model
  - Crystal misalignment beyond sub-degree tolerance lifts degeneracy of magnetic
    sublevels, broadening the spin linewidth beyond the coupling strength
  - Forbidden transitions (e.g., quadrupole-allowed) introduce spurious spectral features
    that complicate parameter extraction
  - If the spin ensemble linewidth Gamma* exceeds the collective coupling v, normal-mode
    splitting is unobservable even when cooperativity C > 1, restricting the system
    to the dispersive regime only
sources:
- id: ARXIV-1102.3841
  title: Rare earth spin ensemble magnetically coupled to a superconducting resonator
  url: https://arxiv.org/abs/1102.3841
solves:
- P-rare-earth-spin-ensemble-magnetically-coupled-to-a-super
uses:
- collective-coupling-enhancement
- dispersive-frequency-shift-spectroscopy
- crystal-orientation-tuning
breaks_obstacle:
- microwave-optical-frequency-mismatch
- high-field-incompatibility-with-superconducting-circuits
- weak-single-spin-coupling-below-resonator-loss
depends_on: []
combines_with:
- ARXIV-2304.00093
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 62.37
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
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A dilute Er³⁺:Y₂SiO₅ spin ensemble magnetically coupled to a high-Q superconducting coplanar resonator achieves a collective coupling strength $v_S/2\pi = 13.8 \pm 0.1$ MHz that exceeds the resonator decay rate $\kappa/2\pi = 0.3$ MHz, yielding a cooperativity $C_S = 5.2$ for a hybrid microwave-optical quantum interface [s:005][s:022][s:023].
- **The Trick:** The unquenched total orbital moment $J$ of Er³⁺ produces a large magnetic moment of nearly $7\mu_B$, giving a spin tuning rate $\sim 200$ GHz/T that places spin transitions in the GHz range at low bias fields compatible with superconducting circuits [s:011].
- **Counterfactual:** Without the collective enhancement of the spin ensemble — where the coupling strength increases with respect to a single spin by the square root of the number of spins — and without the crystal orientation chosen to maximize the g-factor, the coupling would be too weak to overcome resonator losses [s:007][s:012].

## 1. What Was the Problem?
Interfacing superconducting quantum processors, which work in the GHz frequency range, with optical quantum networks and atomic qubits is a challenging task for distributed quantum information processing and quantum communication [s:005]. Network nodes can be implemented by superconducting circuits operated in the GHz range, whereas fiber optics operated at near-infrared can link them over long distances [s:007]. For reversible transfer of quantum states between systems operating at GHz and optical frequency ranges one must use a hybrid system, and spin ensembles coupled to a microwave resonator represent one possible implementation [s:007]. Erbium ions are distinct from other spin ensembles because they have an optical transition at telecom C-band, inside the "Erbium window" at 1.54 $\mu$m wavelength, and a long measured optical coherence time [s:008]. The concrete task was therefore to demonstrate magnetic coupling of Er³⁺ spins doped in a Y₂SiO₅ crystal to a high-Q coplanar superconducting resonator [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The magnetic properties of Erbium ions are associated with an unquenched total orbital moment $J$ in a crystal field, which results in a large magnetic moment of nearly $7\mu_B$ at particular orientations of the applied magnetic field [s:011]. This matters because superconducting qubits can be operated only at relatively low magnetic field, so a spin species with a large spin tuning rate $\sim 200$ GHz/T is favorable for integration with superconducting circuits [s:011]. A second bottleneck is that the collective coupling strength of a spin ensemble is increased with respect to a single spin by the square root of the number of spins, so a dilute ensemble must still be dense enough to matter [s:007]. A third bottleneck is spectral crowding: the odd isotope $^{167}$Er (natural abundance 22.9%) with nuclear spin $I = 7/2$ splits the electronic states into 8 hyperfine levels, producing many overlapping transitions in the spectrum [s:010][s:015]. Finally, the crystal field splits the ground state $^4$I$_{15/2}$ into eight Kramers doublets, so only at cryogenic temperature is the lowest doublet Z$_1$ populated and the ion describable as an effective spin $S = 1/2$ [s:010].

## 3. What Solution Worked
The experiment used a single Y₂SiO₅ crystal doped with 0.02% of Er³⁺ (Er:YSO), with dimensions $1 \times 1.5 \times 3$ mm³, glued on top of a silicon chip carrying a $\lambda/2$-coplanar Niobium superconducting resonator [s:012]. The resonance frequency of the rare-earth ion chip was $\omega_0 = 2\pi \times 8.9$ GHz with quality factor $Q \approx 32000$ at the magnetic field of the Erbium transitions [s:012]. The crystal orientation was specified by angles $\theta$ and $\phi$ between the optical extinction axes **b** and **D**$_1$ and the applied magnetic field, with **b** perpendicular to **B** ($\theta = 90^{\circ}$) and $\phi = -60^{\circ}$, chosen to maximize the g-factor [s:012]. The resonator-spin ensemble interaction was described by the Tavis-Cummings Hamiltonian, and because the number of photons is much smaller than the number of spins $N$, the ensemble behaves as a harmonic oscillator coupled to a cavity, producing an avoided level crossing when spins are tuned into resonance [s:013]. The rotating component of the spin magnetization perturbs the resonator inductance, $L' = L_0(1 + \chi\xi)$, where $\chi = \chi' - i\chi''$ is the dynamic susceptibility and $\xi$ is a geometric filling factor [s:013].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The Er³⁺ electronic configuration is $4f^{11}$ with a $^4$I term; spin-orbit coupling splits it into fine structure levels, and the optical transition at telecom wavelength occurs between $^4$I$_{15/2}$ and $^4$I$_{13/2}$ [s:010].
2. At cryogenic temperature only the lowest Kramers doublet Z$_1$ is populated, so the system is described as an effective electronic spin $S = 1/2$, with $^{167}$Er further split into 8 hyperfine levels [s:010].
3. The spin Hamiltonian $H = \mu_B \textbf{B}\cdot\textbf{g}\cdot\textbf{S} + \textbf{I}\cdot\textbf{A}\cdot\textbf{S} + \textbf{I}\cdot\textbf{Q}\cdot\textbf{I} - \mu_n g_n \textbf{B}\cdot\textbf{I}$ was numerically diagonalized using tensor values taken from a previous ESR study of Er:YSO [s:017][s:018].
4. Microwave transmission spectroscopy measured $S_{21}$ versus bias field at probing power $\sim 1$ fW, corresponding to $\sim 100$ microwave photons in the resonator [s:015].
5. A large avoided level crossing appeared at $B = 55$ mT, associated with the magnetic dipole transition between electronic states with $m_S = \pm 1/2$ [s:015].
6. A regular pattern of six dark interruptions was attributed to allowed hyperfine transitions of the odd isotope with $m_I = 7/2, 5/2, \ldots, -1/2, -3/2$, while $m_I = -5/2$ and $-7/2$ fell outside the scanning range [s:015].
7. Each spectral line $|S_{21}|$ was fitted to a Lorentzian at every magnetic field value, and the dispersive frequency shift was fitted with Eq. (1) to extract $v$ and $\Gamma_2^*$ [s:019].
8. For the hyperfine transition "7/2" the fit gave $v_{7/2}/2\pi = 2.1 \pm 0.3$ MHz, exceeding $\kappa/2\pi = 0.3$ MHz, but with $\Gamma^*_{7/2}/2\pi = 70 \pm 1$ MHz [s:019].
9. Fitting the quality factor via $Q = \omega_0/\kappa'_0$ with Eq. (2) yielded $v_{7/2}/2\pi = 2.5 \pm 0.3$ MHz, $\Gamma^*_{7/2}/2\pi = 65 \pm 3$ MHz, $v_S/2\pi = 13.8 \pm 0.1$ MHz and $\Gamma^*_S/2\pi = 141 \pm 3$ MHz [s:022].
10. Weak absorption dips between the hyperfine transitions were interpreted as forbidden quadrupole transitions satisfying $\Delta m_I = \pm 1$, labeled "Q1", "Q2" and "Q3" [s:021].
11. The cooperativity $C = v^2/\kappa\Gamma^*$ was measured as $C_{7/2} = 0.4$ and $C_S = 5.2$, so microwave photons coherently interact with the spin ensemble at the electronic transition [s:023].
12. The temperature dependence of $v_S$ at 0.3, 0.5, 1 and 1.5 K was fit to $v_S = v_S(0)[\tanh(\hbar\omega_0/2k_BT)]^{1/2}$ with $v_S(0)/2\pi = 17.3 \pm 0.2$ MHz as the only fitted parameter [s:024].

## 5. Concrete Walkthrough / Core Equation
The core relation is the dispersive shift of the resonator frequency caused by the spin ensemble, $\omega'_0 = \omega_0 + v^2(\omega_0-\omega_s)/[(\omega_0-\omega_s)^2 + \Gamma_2^{*\,2}]$, valid when $\chi\xi \ll 1$ [s:013]. [d:toy_check]
[d:toy_check] Take the electronic transition "S" numbers reported in the paper: $v_S/2\pi = 13.8$ MHz and $\Gamma^*_S/2\pi = 141$ MHz [s:022], with resonator frequency $\omega_0/2\pi = 8.9$ GHz [s:012]. [d:toy_check]
[d:toy_check] Pick a detuning $\Delta = \omega_0 - \omega_s$ of 10 MHz, i.e. a spin slightly below the cavity. [d:toy_check]
[d:toy_check] Because $|\Delta| \ll \Gamma^*_S$, the denominator is dominated by $\Gamma^{*2}$, so the shift reduces to $v_S^2\Delta/\Gamma_S^{*2} \approx (13.8^2 \times 10)/141^2 \approx 0.095$ MHz, a small positive pull-up of $\omega'_0$ [s:013][s:022]. [d:toy_check]
[d:toy_check] The same formula with $\Delta = 0$ gives zero shift, which is why the observed feature is a dispersive frequency pull rather than a resolved normal-mode splitting — consistent with $\Gamma^*_S = 141$ MHz exceeding $v_S = 13.8$ MHz, so the condition $2v > (\kappa, \Gamma^*)$ is not fulfilled [s:022][s:023]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Values taken verbatim from the paper [s:012][s:022]
f0_Hz        = 8.9e9      # resonator frequency omega_0/2pi  [s:012]
v_S_freq_Hz  = 13.8e6     # coupling strength v_S/2pi        [s:022]
Gamma_S_freq = 141e6      # spin linewidth Gamma*_S/2pi      [s:022]

# Convert to angular frequencies (rad/s)
v_S     = 2.0 * np.pi * v_S_freq_Hz
Gamma_S = 2.0 * np.pi * Gamma_S_freq

# Dispersive shift formula, Eq. (1) [s:013]
def omega_prime_shift(delta_f_Hz):
    """Return (omega'_0 - omega_0) in Hz for detuning delta = omega_0 - omega_s."""
    delta = 2.0 * np.pi * delta_f_Hz
    return (v_S**2 * delta) / (delta**2 + Gamma_S**2) / (2.0 * np.pi)

# Case 1: 10 MHz detuning -> small positive pull-up
shift_10MHz = omega_prime_shift(10e6)

# Case 2: exact resonance -> zero shift (no normal-mode splitting here)
shift_resonance = omega_prime_shift(0.0)

# Case 3: dispersive-tail analytic estimate v^2 * delta / Gamma^2
# Valid because |delta| = 10 MHz << Gamma_S = 141 MHz, so delta^2 << Gamma_S^2
analytic_10MHz = (v_S_freq_Hz**2 * 10e6) / Gamma_S_freq**2

# Case 4: exact formula evaluated in frequency units (no 2*pi needed, it cancels)
exact_10MHz = (v_S_freq_Hz**2 * 10e6) / ((10e6)**2 + Gamma_S_freq**2)

assert shift_resonance == 0.0, "Shift must vanish exactly at resonance"
assert shift_10MHz > 0.0, "Positive detuning must pull the resonator frequency up"
# The dispersive-tail approximation is valid to ~0.5% since (delta/Gamma)^2 ~ 0.005
assert abs(shift_10MHz - exact_10MHz) / exact_10MHz < 0.01, \
    "Dispersive-tail approximation should agree with exact formula to <1%"
assert abs(shift_10MHz - 0.095e6) < 0.01e6, "Shift should be ~0.095 MHz for 10 MHz detuning"
assert v_S_freq_Hz < Gamma_S_freq, "Paper reports Gamma*_S > v_S, so 2v > Gamma* fails"

print(f"Exact shift at 10 MHz detuning:  {shift_10MHz/1e3:.2f} kHz")
print(f"Dispersive-tail approximation:   {analytic_10MHz/1e3:.2f} kHz")
print(f"Relative error:                  {abs(shift_10MHz-analytic_10MHz)/analytic_10MHz*100:.3f}%")
```

## 6. Verification & Where It Breaks
Verification came from two independent fits: the dispersive frequency shift $\omega'_0$ fitted with Eq. (1), and the quality factor $Q = \omega_0/\kappa'_0$ fitted with Eq. (2), where each magnetic transition contributes independently to the cavity decay rate [s:019][s:022]. The slight differences between the parameters obtained from $\omega'_0$ versus $Q$ are probably due to an admixture of two magnetic classes into one anticrossing [s:022]. Data points between transitions "Q1" and "5/2", and after transition "-1/2", are not fit well due to the presence of additional magnetic transitions related to another crystallographic site [s:022]. The linewidths of different spin ensembles grow with magnetic field, explained by a small misalignment of the crystal with respect to the field: when $\theta$ deviates from $90^{\circ}$, the degeneracy due to C$_2$ symmetry is lifted and each transition splits into two magnetic subclasses [s:025]. Using the "Easyspin" package, the maximum misalignment was bounded to $\Delta\theta < 0.4^{\circ}$, giving an extra linewidth contribution of about 30 MHz that cannot be completely attributed to spin dephasing [s:025]. Pure dephasing times measured by Hahn echo at 7 K were $T_2^{(7/2)} \approx 540$ ns and $T_2^{(S)} \approx 200$ ns [s:025]. Finally, normal-mode splitting is not observed because the condition $2v > (\kappa, \Gamma^*)$ is not fulfilled [s:023].
