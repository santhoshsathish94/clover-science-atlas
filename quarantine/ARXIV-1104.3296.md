---
schema_version: '2.1'
id: ARXIV-1104.3296
kind: solved_problem
title: Quantum versus classical phase-locking transition in a driven-chirped oscillator
year: 2011
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: a99f69a7f347dbee9ced6e0fdfac4dc8974765ccb18fa217ba9b2e26e63ff48a
one_sentence_insight: A chirped nonlinear oscillator exhibits two distinct phase-locking pathways—classical
  autoresonance or quantum ladder climbing—separated by a sharp boundary in dimensionless parameter space.
the_trick: Transform the driven Schrödinger equation into a slow-time rotating frame using a chirped reference
  frequency, reducing the problem to a tridiagonal system governed by two dimensionless parameters P₁
  and P₂. This separation of fast and slow dynamics makes the Landau-Zener transition analysis tractable
  in the LC regime and recovers the classical AR threshold in the opposite limit.
counterfactual: Without the chirped rotating frame, the explicit time dependence of the drive prevents
  separation of fast and slow dynamics, making both the LZ transition analysis and the classical AR threshold
  inaccessible.
enabling_conditions:
- Weak-to-moderate drive strength so the rotating wave approximation holds
- Quartic anharmonicity small enough that energy levels remain approximately harmonic with a quadratic
  correction
- Zero or low temperature so quantum fluctuations dominate over thermal broadening
- Linear downward frequency chirp through resonance at constant rate α
- Ground-state initial condition to cleanly identify the capture threshold
problem_structure:
  objects: A quantum nonlinear oscillator with quartic anharmonicity, driven by a linearly chirped external
    force; the state is expanded in the energy eigenbasis of the undriven oscillator, yielding probability
    amplitudes Bₙ for each level.
  unknown: The phase diagram in (P₁, P₂) parameter space mapping which regime (LC vs AR) dominates, the
    capture threshold P₁ᶜʳ in each regime, and the transition width ΔP₁ accounting for quantum fluctuations.
  constraints: The drive frequency sweeps linearly downward through resonance; the rotating wave approximation
    filters counter-rotating terms; the energy-level spacing is approximately uniform with a small quadratic
    anharmonic correction β_q; no dissipation or decoherence is included.
  objective: Identify the boundary curve separating LC from AR in (P₁, P₂) space, compute the threshold
    drive strength P₁ᶜʳ for reliable phase-locking in each regime, and determine the transition width
    including quantum fluctuation corrections.
  regime: Weak-to-moderate quantum drive regime where discrete energy levels matter (LC) or many levels
    lock simultaneously (AR); zero-temperature limit with optional finite-temperature extension via effective
    temperature T_eff.
  invariants: The two dimensionless parameters P₁ = ε/√(2mℏω₀α) and P₂ = 3ℏβ/(4m√α) are conserved throughout
    the sweep; the total probability Σ|Bₙ|² = 1 is preserved by unitary evolution; the regime boundary
    P₂ = P₁ + 1 is a structural invariant of the slow equations.
failed_attempts:
- approach: Direct application of classical autoresonance threshold scaling εᶜʳ ~ β^{-1/2}α^{3/4} to the
    quantum regime
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The classical AR threshold scaling does not account for discrete quantum energy levels,
    so it cannot predict whether the system climbs the ladder via sequential Landau-Zener transitions
    or locks many levels simultaneously.
  span: s:005
- approach: Gilad et al. qualitative suggestion that quantum AR reduces to a sequence of Landau-Zener
    transitions without systematic parameter-space mapping
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work identified LC as a candidate mechanism but never systematically mapped the
    full (P₁, P₂) parameter space, leaving the LC-to-AR crossover boundary and the competing threshold
    scalings undetermined.
  span: s:006
- approach: Josephson junction experiments using thermal broadening T^{1/2} to explain transition width
    saturation at low temperature
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Experiments observed quantum saturation of the transition width and introduced an effective
    temperature T_eff, but lacked a unified theoretical framework connecting quantum and classical thresholds,
    so the underlying mechanism remained unexplained.
  span: s:009
operator_interface:
  requires:
  - A quantum or classical oscillator with discrete (or quasi-discrete) energy levels whose spacing varies
    slowly with level index (anharmonicity)
  - An external drive whose frequency sweeps linearly (or adiabatically slowly) through resonance with
    the system
  - Two dimensionless control parameters (drive-to-sweep ratio and nonlinearity-to-sweep ratio) that fully
    govern the dynamics in the slow frame
  produces:
  - A slow-time tridiagonal evolution system in a chirped rotating frame, free of fast oscillations
  - A phase diagram in parameter space separating discrete-transition from multi-level-locking regimes
    with explicit threshold curves
  - Capture probability as a function of drive strength, computable from a product of pairwise transition
    amplitudes
  conflicts_with:
  - Strong coupling where the rotating wave approximation breaks down (coupling energy comparable to level
    spacing)
  - Significant decoherence or dissipation not captured by the unitary slow-frame equations
  - Anharmonicity so large that the harmonic-level approximation for energy eigenvalues fails
operator_card:
  operator_class: change_of_representation
  abstract_form: 'Transform a time-driven oscillator into a co-moving rotating frame whose reference frequency
    tracks the instantaneous resonance of the drive, reducing the explicit time dependence to a slow detuning
    parameter and yielding a tridiagonal system governed by two dimensionless ratios.

    '
  before_state: 'A driven oscillator (quantum or classical) with an explicit time-dependent drive frequency
    sweeping through resonance, coupled to a discrete or quasi-discrete spectrum with level-dependent
    anharmonicity; the fast oscillation at the drive frequency obscures the slow population-transfer dynamics.

    '
  obstacle: 'The explicit fast time dependence of the drive prevents separation of fast and slow dynamics,
    making it impossible to directly apply adiabatic transition analysis or identify the threshold between
    discrete-level and multi-level locking regimes.

    '
  transformation: 'Apply a unitary (or canonical) transformation to a rotating frame whose phase accumulates
    at the instantaneous resonance frequency of each level, absorbing the fast oscillation into a phase
    factor and leaving a slow-time tridiagonal system where the only remaining time dependence enters
    through a linearly chirped detuning proportional to a single dimensionless nonlinearity-to-sweep parameter.

    '
  invariant_exploited: 'The rotating wave approximation isolates resonant level couplings; the linear
    chirp ensures that the detuning of each level pair crosses zero at a well-defined slow time, enabling
    pairwise adiabatic-landau-zener analysis in the regime where level spacing exceeds transition duration.

    '
  cost_paid: 'The rotating wave approximation discards counter-rotating (anti-resonant) terms, valid only
    when coupling strength is small compared to level spacing; the harmonic approximation for anharmonic
    level energies introduces an error growing quadratically with level index; the slow-frame truncation
    to a finite number of coupled levels is uncontrolled a priori.

    '
  preconditions:
  - Drive frequency must sweep adiabatically slowly through resonance (sweep rate small compared to coupling
    squared over level spacing)
  - Coupling strength must be small compared to the characteristic level spacing (rotating wave approximation
    validity)
  - Anharmonicity must be weak enough that the energy spectrum remains approximately linear-plus-small-quadratic
    in level index
  - System must start in a well-defined initial level (e.g., ground state) for the capture-probability
    product formula to apply
  failure_modes:
  - When coupling strength approaches the level spacing, the rotating wave approximation fails and counter-rotating
    terms generate spurious transitions
  - In the intermediate regime where level spacing is comparable to transition duration, multiple levels
    couple simultaneously and the independent pairwise transition formula breaks down, producing oscillatory
    corrections to the threshold
  - Strong decoherence or dissipation invalidates the unitary slow-frame evolution and washes out the
    sharp phase-locking threshold
  - Very large anharmonicity invalidates the harmonic-level approximation, shifting resonance crossing
    times and corrupting the threshold prediction
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-1104.3296
  title: Quantum versus classical phase-locking transition in a driven-chirped oscillator
  url: https://arxiv.org/abs/1104.3296
solves:
- P-quantum-versus-classical-phase-locking-transition-in-a-d
uses:
- chirped_rotating_frame_transform
- adiabatic_level_crossing_transition_analysis
- dimensionless_parameter_phase_diagram
breaks_obstacle:
- fast_oscillation_obscures_slow_dynamics
- quantum_discrete_levels_vs_classical_continuum_regime_boundary
depends_on: []
combines_with:
- ARXIV-1811.01019
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 55.08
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
    exec_on: eng-03
    box: BoxA
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A nonlinear oscillator driven by a chirped frequency exhibits two distinct phase-locking pathways—classical autoresonance (AR) or quantum ladder climbing (LC)—separated by the dimensionless boundary $P_2 = P_1 + 1$, where $P_1$ measures drive strength and $P_2$ measures nonlinearity relative to the sweep rate [s:002][s:016].
- **The Trick:** Map the driven Schrödinger equation into a slow-time rotating frame using a *chirped* reference frequency, reducing the problem to a tridiagonal system governed by $P_1$ and $P_2$, then identify the LC regime via successive Landau-Zener transitions between adjacent levels and the AR regime via multi-level classical phase-locking [s:015][s:017].
- **Counterfactual:** Without the chirped rotating frame, the explicit time dependence of the drive would prevent separation of fast and slow dynamics, making both the LZ transition analysis and the classical AR threshold inaccessible [s:015].

## 1. What Was the Problem?
Classical autoresonance—a robust nonlinear phase-locking phenomenon where an oscillator self-adjusts to track a chirped drive—was well understood [s:003]. However, its quantum-mechanical counterpart remained unclear: does a quantum oscillator starting in its ground state exhibit classical-like AR, or does it climb the energy ladder via discrete Landau-Zener transitions? [s:006] The system under study is a nonlinear oscillator with Hamiltonian $H = p^2/2m + m\omega_0^2(x^2/2 - \beta x^4/4) + \varepsilon x \cos\varphi_d$, driven by a frequency $\omega_d = \omega_0 - \alpha t$ that chirps downward through resonance [s:004]. Two dimensionless parameters govern the dynamics: $P_1 = \varepsilon/\sqrt{2m\hbar\omega_0\alpha}$ (drive strength relative to sweep rate) and $P_2 = 3\hbar\beta/(4m\sqrt{\alpha})$ (nonlinearity relative to sweep rate) [s:007][s:008]. The central question was to determine which regime dominates in which region of $(P_1, P_2)$ space, compute the phase-locking threshold and transition width in each regime, and account for quantum fluctuations at low temperature [s:009][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work by Gilad et al. suggested that the natural quantum limit of classical AR is a sequence of Landau-Zener transitions (LC), but had not systematically mapped the full parameter space separating LC from AR [s:006][s:016]. The classical AR threshold scales as $\varepsilon^{cr} \sim \beta^{-1/2}\alpha^{3/4}$, and thermal noise broadens it by $T^{1/2}$, but these scalings do not directly translate to the quantum regime where discrete levels matter [s:005]. Experiments on Josephson junctions showed quantum saturation of the transition width at low temperatures, with $k_B T$ replaced by an effective temperature $T_{\text{eff}} = (\hbar\omega_0/2k_B)\coth(\hbar\omega_0/2k_B T)$, but a unified theoretical framework connecting quantum and classical thresholds was missing [s:009][s:033]. The bottleneck was the lack of a single parameter-space description that simultaneously captures quantum initial conditions, the LC-to-AR crossover, and fluctuation-induced widths [s:008].

## 3. What Solution Worked
The authors derived slow evolution equations for the probability amplitudes $B_n$ in a chirped rotating frame, governed by $i dB_n/d\tau = \Gamma_n B_n + (P_1/2)(\sqrt{n+1}B_{n+1} + \sqrt{n}B_{n-1})$, where $\Gamma_n = n[\tau - (n+1)P_2/2]$ [s:015]. In the LC regime ($P_2 \gg P_1 + 1$), only two adjacent levels couple at a time, and the capture probability is $P = \prod_{k=1}^{N}(1 - r^k)$ with $r = e^{-\pi P_1^2/2}$, yielding a universal threshold $P_1^{cr} = 0.79$ independent of $P_2$ [s:025][s:026][s:027][s:028]. In the classical AR regime ($P_2 \ll P_1 + 1$), many levels lock simultaneously, and the threshold follows $P_1^{cr} = 0.82/\sqrt{P_2}$ [s:029][s:030]. The boundary $P_2 = P_1 + 1$ separates these regimes and crosses the threshold curve at $(P_1, P_2) \approx (0.8, 1.8)$ [s:023]. Transition widths are $\Delta P_1^{qm} = 0.66$ (LC, zero temperature) and $\Delta P_1^{cl} = 0.61$ (AR, zero temperature), remarkably similar despite different threshold scalings [s:034][s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Write the Schrödinger equation in the energy basis of the undriven quartic oscillator, approximating levels as $E_n \approx \hbar\omega_0(n + 1/2 - \beta_q(n^2 + n + 1/2))$ with $\beta_q = 3\beta\hbar/(8m\omega_0)$ [s:013][s:014].
2. Apply the rotating wave approximation and transform to a chirped rotating frame via $B_n = C_n e^{-i\int\gamma_n dt}$, eliminating fast oscillations and yielding the slow-time tridiagonal system with explicit $\tau$-dependence through $\Gamma_n$ [s:014][s:015].
3. Identify the LC regime by comparing the inter-level spacing $\Delta\tau = P_2$ with the LZ transition duration $\Delta\tau_{LZ} \sim \max(1, P_1)$; when $P_2 \gg P_1 + 1$, transitions are well-separated and each can be treated independently via the LZ formula [s:017].
4. Compute the cumulative LC capture probability as the product $\prod_{k=1}^{N}(1 - r^k)$ and solve $P = 0.5$ to obtain $P_1^{cr} = 0.79$ [s:026][s:027][s:028].
5. In the AR regime ($P_2 \ll 1$), recover the classical threshold $P_1^{cr} = 0.82/\sqrt{P_2}$ from the known classical autoresonance theory [s:029][s:030].
6. Verify numerically by solving the slow equations from ground-state initial conditions and computing capture probability $P = \sum_{n=n_c}^{\infty}|B_n|^2$ as a function of $P_1$ for various $P_2$ [s:022][s:023].
7. Confirm phase-space dynamics via the quantum Liouville equation for the Wigner function, showing single-level localization in LC and multi-level spreading in AR [s:037][s:040][s:019][s:021].

## 5. Concrete Walkthrough / Core Equation
Consider the LC threshold calculation: we verify that $P_1^{cr} = 0.79$ satisfies $\prod_{k=1}^{5}(1 - e^{-\pi P_1^2/2 \cdot k}) = 0.5$ [d:toy_check]. This is the product of Landau-Zener survival probabilities for five successive transitions, each with failure probability $r^k = e^{-\pi P_1^2 k/2}$ [s:026][s:027]. We solve numerically for the root.

```python
# [d:toy_check]
import numpy as np

def capture_prob(P1, N=5):
    """Cumulative LC capture probability: product of LZ success probabilities."""
    r = np.exp(-np.pi * P1**2 / 2)
    return np.prod([1 - r**k for k in range(1, N + 1)])

# Bisection root-find for P(P1) = 0.5 (no scipy needed)
lo, hi = 0.1, 2.0
for _ in range(200):
    mid = (lo + hi) / 2.0
    if capture_prob(mid) < 0.5:
        lo = mid
    else:
        hi = mid
P1_cr = (lo + hi) / 2.0

# Verify threshold matches paper's stated value P1_cr = 0.79 [s:028]
assert abs(P1_cr - 0.79) < 0.01, f"Threshold mismatch: {P1_cr}"

# Verify monotonicity: higher drive strength → higher capture probability
assert capture_prob(1.0) > capture_prob(0.5) > capture_prob(0.1)

# Verify capture probability at threshold is ≈ 0.5
assert abs(capture_prob(P1_cr) - 0.5) < 1e-6
```
[d:toy_check]

## 6. Verification & Where It Breaks
Numerical solutions of the slow evolution equations confirm the theoretical thresholds: full circles in the $(P_1, P_2)$ phase diagram agree with the dashed LC line ($P_1^{cr} = 0.79$) for $P_2 > 5$ and the dashed-dotted AR line ($P_1^{cr} = 0.82/\sqrt{P_2}$) for $P_2 \ll 1$ [s:023][s:028][s:030]. In the intermediate regime ($1 < P_2 < 5$), oscillations in $P_1^{cr}$ appear due to mixing of more than two neighboring levels during resonance passage [s:028]. The Wigner function simulations corroborate the energy-basis results: for $P_2 = 8$, only a single level is highly populated (LC), while for $P_2 = 0.2$, many levels are excited simultaneously (AR) [s:019][s:021]. The framework breaks down when the rotating wave approximation fails (strong coupling $\tilde{\varepsilon} \sim E_0$), when decoherence or dissipation becomes significant (the authors explicitly neglect these [s:037]), or when the quartic anharmonicity $\beta_q$ becomes too large for the harmonic-level approximation to hold [s:014]. The transition width predictions assume ground-state initial conditions; thermal initial states modify the width via $T_{\text{eff}}$ but leave the threshold unchanged [s:030][s:033].
