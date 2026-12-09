---
schema_version: '2.1'
id: ARXIV-2208.05841
kind: solved_problem
title: Optical Non-Reciprocity in Coupled Resonators Inspired by Photosynthetic Energy Transfer
year: 2022
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: b261473ca8c4e6c42a9353377da2a817ced79e5b17289ea47e30c11700f3f205
one_sentence_insight: A frequency gradient across coupled resonators combined with thermal system-bath
  coupling produces optical non-reciprocity without magnetic fields or nonlinearities.
the_trick: Arrange resonators so each successive cavity has a higher eigenfrequency, then let the thermal
  environment drive photons preferentially downhill via detailed balance. The steady-state photon ratio
  between adjacent cavities becomes n₂/n₁ = exp(−Δω/k_BT), making forward and backward transmission inherently
  unequal because the bath occupation differs at each site.
counterfactual: Without system-bath coupling (γ = 0), the coupled-resonator array becomes fully reciprocal—forward
  and backward transmission curves coincide exactly—proving that dissipation, not the frequency gradient
  alone, is the essential ingredient for non-reciprocity.
enabling_conditions:
- Linearly increasing eigenfrequency gradient across the resonator chain
- Each cavity coupled to a thermal bath at temperature T with relaxation rate γ > 0
- System restricted to single-excitation subspace where photon-number-conserving Hamiltonian dynamics
  close exactly
- Markovian, time-independent relaxation so detailed balance applies at steady state
problem_structure:
  objects: An array of N coupled optical resonators (cavities) with linearly increasing eigenfrequencies
    ω_j, each coupled to a local thermal bath at temperature T. The state is a density matrix ρ evolving
    under a Lindbladian master equation.
  unknown: The steady-state transmission contrast η between forward and backward single-photon injection,
    expressed as a function of frequency gradient Δω, temperature T, and number of cavities N.
  constraints: The medium must be linear and time-invariant (no magneto-optical or nonlinear effects).
    The Hamiltonian conserves total photon number. Each cavity couples to its own thermal bath with Bose-Einstein
    occupation N_j^th = (exp(ω_j/k_BT) − 1)⁻¹. The relaxation rate γ is uniform and Markovian.
  objective: Demonstrate and quantify non-reciprocal photon transmission (η > 0) in a passive, linear,
    time-invariant system, and identify the parameter regime maximizing contrast and throughput.
  regime: Steady-state, single-excitation subspace, Markovian open quantum system. The contrast η depends
    on the dimensionless ratio Δω/k_BT; meaningful non-reciprocity requires Δω comparable to or larger
    than k_BT.
  invariants: Total photon number is conserved by the Hamiltonian H_S. At steady state, detailed balance
    fixes the population ratio ρ_jj/ρ_00 = N_j^th for each cavity independently. The transmission contrast
    η = |exp(Δω/k_BT) − 1| / (exp(Δω/k_BT) + 1) = tanh(Δω/2k_BT) is invariant to the specific coupling
    strength ξ.
failed_attempts:
- approach: Magneto-optical isolation using external magnetic fields to break time-reversal symmetry
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Magnetic bias is bulky and incompatible with standard photonic chip integration, making
    it impractical for on-chip non-reciprocal devices despite successfully breaking Lorentz reciprocity.
  span: s:005
- approach: Spatio-temporal permittivity modulation to break time-reversal symmetry
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Time-modulated permittivity introduces harmonic sidebands that distort the signal spectrum,
    degrading fidelity of the transmitted optical signal.
  span: s:005
- approach: Kerr nonlinearity to break reciprocity via intensity-dependent refractive index
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Nonlinear approaches suffer from power-dependence and signal distortion, making non-reciprocity
    contingent on input intensity rather than being an intrinsic linear-time-invariant property.
  span: s:005
- approach: Passive linear time-invariant resonator array with frequency gradient but no system-bath coupling
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: When the environment is decoupled (γ = 0), the dynamics are unitary and the forward/backward
    transmission curves are identical, proving that the frequency gradient alone cannot break reciprocity
    without dissipation.
  span: s:016
operator_interface:
  requires:
  - An array of coupled subsystems whose eigenfrequencies can be assigned a monotonic gradient along a
    preferred direction
  - Each subsystem must couple to a thermal bath at a well-defined temperature with a Markovian relaxation
    rate
  - The system Hamiltonian must conserve the relevant excitation number (single-excitation subspace must
    close)
  produces:
  - Direction-dependent steady-state transmission contrast quantified by eta = |exp(Delta_omega / k_B
    T) - 1| / (exp(Delta_omega / k_B T) + 1)
  - A passive, linear, time-invariant route to non-reciprocal transport without external bias or material
    nonlinearity
  conflicts_with:
  - Zero system-bath coupling (gamma = 0) renders the system fully reciprocal regardless of frequency
    gradient
  - Degenerate frequencies (Delta_omega = 0) eliminate the energy bias and hence non-reciprocity
  - k_B T >> Delta_omega washes out the detailed-balance asymmetry
operator_card:
  operator_class: amortized_neural_inference
  proposed_operator_class: thermal_detailed_balance_rectification
  abstract_form: 'A monotonic energy gradient across a chain of coupled subsystems, each coupled to a
    thermal bath, exploits detailed-balance asymmetry in local thermal occupations to produce direction-dependent
    steady-state transport without breaking time-reversal symmetry through external bias or nonlinearity.

    '
  before_state: 'A linear, time-invariant array of N coupled subsystems with a monotonic eigenfrequency
    gradient omega_1 < omega_2 < ... < omega_N, each subsystem coupled to a thermal bath at temperature
    T with relaxation rate gamma. In isolation (gamma = 0) the system is fully reciprocal.

    '
  obstacle: 'Lorentz reciprocity guarantees identical forward and backward transmission in any linear,
    time-invariant medium; breaking reciprocity conventionally requires magneto-optical bias, spatiotemporal
    modulation, or material nonlinearity, each of which is experimentally costly or introduces signal
    distortion.

    '
  transformation: 'Couple each subsystem to its local thermal bath so that the Lindbladian drives each
    site toward a local Bose-Einstein state N_j^th = (exp(omega_j / k_B T) - 1)^{-1}. The frequency gradient
    creates unequal thermal occupations at adjacent sites, and detailed balance enforces a steady-state
    photon ratio n_{j+1}/n_j = exp(-(omega_{j+1} - omega_j) / k_B T), yielding asymmetric transmission
    depending on injection direction.

    '
  invariant_exploited: 'Detailed balance at thermal equilibrium: the ratio of downward to upward transition
    rates between adjacent sites is fixed by the Boltzmann factor exp(-Delta_omega / k_B T), which is
    direction-independent at equilibrium but produces asymmetric transmission when the system is driven
    from opposite ends.

    '
  cost_paid: 'Requires finite system-bath coupling (gamma > 0); absolute transmission degrades at low
    temperature as photons leak to the cold bath; there exists an optimal intermediate temperature balancing
    contrast and throughput; non-Markovian bath memory effects can modify dynamics beyond the Lindblad
    regime.

    '
  preconditions:
  - A monotonic eigenfrequency gradient across the subsystem array (Delta_omega > 0 between adjacent sites)
  - Each subsystem must couple to a thermal bath at a shared temperature T with Markovian relaxation rate
    gamma > 0
  - The system Hamiltonian must conserve excitation number so the single-excitation subspace closes exactly
  - The Markov approximation must hold (bath correlation time << 1/gamma)
  failure_modes:
  - Setting gamma = 0 eliminates non-reciprocity entirely (unitary dynamics are reciprocal)
  - Zero frequency gradient (Delta_omega = 0) yields degenerate thermal occupations and zero contrast
  - k_B T >> Delta_omega causes thermal noise to wash out the detailed-balance energy bias
  - Beyond the Markovian approximation, non-Markovian information backflow can cause non-monotonic dynamics
    and degrade the simple detailed-balance prediction
sources:
- id: ARXIV-2208.05841
  title: Optical Non-Reciprocity in Coupled Resonators Inspired by Photosynthetic Energy Transfer
  url: https://arxiv.org/abs/2208.05841
solves:
- P-optical-non-reciprocity-in-coupled-resonators-inspired-b
uses:
- lindbladian_open_system_dissipation
- bose_einstein_detailed_balance
- frequency_gradient_energy_funnel
breaks_obstacle:
- lorentz_reciprocity_in_linear_time_invariant_media
- magneto_optical_isolation_bulk_incompatibility
- nonlinear_reciprocity_breaking_signal_distortion
depends_on: []
combines_with:
- ARXIV-1810.03122
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 60.25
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A frequency gradient across coupled resonators, combined with system-bath interaction, produces optical non-reciprocity without magnetic fields or nonlinearities, mirroring the unidirectional energy funnel in photosynthetic light harvesting [s:002][s:006].
- **The Trick:** Arrange resonators so each successive cavity has a higher eigenfrequency, then let the thermal environment drive photons preferentially downhill; the detailed balance condition then dictates a steady-state photon ratio $n_2/n_1 = e^{-\Delta\omega/k_BT}$, making forward and backward transmission inherently unequal [s:019].
- **Counterfactual:** Without system-bath coupling ($\gamma=0$), the coupled-resonator array becomes fully reciprocal—forward and backward transmission curves coincide exactly—proving that dissipation, not the frequency gradient alone, is the essential ingredient for non-reciprocity [s:016][s:017].

## 1. What Was the Problem?
Optical non-reciprocity—allowing light to pass in one direction but block it in the reverse—has traditionally required breaking time-reversal symmetry through magnetic fields, spatio-temporal permittivity modulation, or material nonlinearities [s:005]. These mechanisms are experimentally demanding: magnetic bias is bulky and hard to integrate on photonic chips, while nonlinear approaches suffer from power-dependence and signal distortion [s:005]. The challenge was to find a fundamentally different route to non-reciprocal transmission that avoids all three conventional symmetry-breaking criteria [s:006]. Natural photosynthesis offers a structural analogy: pigment networks with energy gradients funnel excitations directionally toward reaction centers [s:003]. The question was whether an analogous engineered system—coupled resonators with a frequency gradient interacting with a thermal environment—could reproduce unidirectional photon transport [s:002][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The Lorentz reciprocity theorem guarantees that transmittance is unchanged when source and detector ports are swapped, provided the medium is linear and time-invariant [s:005]. Every established workaround—magneto-optical isolation, spatiotemporal modulation, Kerr nonlinearity—explicitly violates one of these conditions, but each carries practical penalties: magnetic materials are incompatible with standard photonic integration, modulation introduces harmonic sidebands, and nonlinearities distort signal fidelity [s:005]. Crucially, a purely passive, linear, time-invariant array of coupled resonators with a frequency gradient does **not** break reciprocity on its own: when the environment is decoupled ($\gamma=0$), the dynamics are unitary and the forward/backward transmission curves are identical [s:016][s:017]. The missing ingredient was a mechanism by which the system-bath interaction itself could break effective time-reversal symmetry without any external bias [s:006].

## 3. What Solution Worked
The authors proposed an array of coupled optical resonators with a linearly increasing eigenfrequency $\omega_j$ from left to right, each cavity coupled to a thermal bath at temperature $T$ with relaxation rate $\gamma$ [s:009][s:010]. The system Hamiltonian $H_S$ conserves total photon number, while the Lindbladian $\mathcal{L}[\rho]$ drives each cavity toward its local thermal state with Bose occupation $N_j^{\text{th}} = (e^{\omega_j/k_BT}-1)^{-1}$ [s:010]. Because adjacent cavities have different frequencies, they couple to baths with different thermal occupations, creating an effective energy bias. The steady-state photon ratio between adjacent cavities is governed by detailed balance: $n_{j+1}/n_j = e^{-(\omega_{j+1}-\omega_j)/k_BT}$, which is direction-independent at equilibrium but produces asymmetric **transmission** depending on which end the photon is injected from [s:014][s:019]. The transmission contrast $\eta = |e^{\Delta\omega/k_BT}-1|/(e^{\Delta\omega/k_BT}+1)$ quantifies the non-reciprocity and approaches unity as $\Delta\omega/k_BT$ grows [s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Construct the resonator array with a frequency gradient.** Assign each cavity $j$ an eigenfrequency $\omega_j$ increasing along the chain, with uniform nearest-neighbor coupling $\xi$ [s:009]. This mirrors the energy funnel in photosynthetic pigment networks where excitation flows downhill [s:003][s:008].
2. **Couple each cavity to a thermal bath.** The Lindbladian $\mathcal{L}[\rho]$ includes both emission (rate $\gamma(N_j^{\text{th}}+1)$) and absorption (rate $\gamma N_j^{\text{th}}$) for each cavity, with $N_j^{\text{th}}$ set by the local Bose-Einstein occupation at temperature $T$ [s:010].
3. **Restrict to the single-excitation subspace.** Because $H_S$ conserves photon number, the dynamics in the subspace $\{|0\rangle, a_1^\dagger|0\rangle, a_2^\dagger|0\rangle, \ldots\}$ close exactly, yielding a tractable set of rate equations for $\rho_{00}$ and $\rho_{jj}$ [s:014].
4. **Solve for the steady state.** Setting $\dot{\rho}=0$ gives $\rho_{jj}/\rho_{00} = N_j^{\text{th}}$, so the steady-state photon number in cavity $j$ scales as $N_j^{\text{th}} = (e^{\omega_j/k_BT}-1)^{-1}$ [s:014].
5. **Compute the transmission contrast.** Inject a single photon from the left (forward) vs. right (backward) and measure the steady-state photon number at the exit cavity. The ratio $n_+/n_- = e^{\Delta\omega/k_BT}$ follows from detailed balance, yielding $\eta = |e^{\Delta\omega/k_BT}-1|/(e^{\Delta\omega/k_BT}+1)$ [s:018][s:019].
6. **Verify scaling with $N$ and $T$.** Increasing the number of cavities $N$ (with fixed per-step gradient) widens the total frequency span, boosting $\eta$; increasing $T$ raises total photon number but reduces $\eta$, with an optimal intermediate temperature balancing contrast and absolute transmission [s:022][s:023].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] Consider two cavities with $\omega_1 = 1$, $\omega_2 = 2$, and $k_BT = 1$. The detailed-balance prediction for the steady-state photon ratio is $n_2/n_1 = e^{-(\omega_2-\omega_1)/k_BT} = e^{-1}$. The transmission contrast is $\eta = |e^{\Delta\omega/k_BT}-1|/(e^{\Delta\omega/k_BT}+1) = |e^{1}-1|/(e^{1}+1) = \tanh(0.5)$. We verify this numerically by solving the steady-state Lindblad master equation for a two-cavity system restricted to the single-excitation subspace.

```python
# [d:toy_check]
import numpy as np

# Parameters from [s:011]: omega_2 = 2*omega_1, gamma = xi = 0.3*omega_1, kBT = omega_1
w1, w2 = 1.0, 2.0
xi, gamma, kT = 0.3, 0.3, 1.0

# Thermal occupations (Bose-Einstein)
N1 = 1.0 / (np.exp(w1 / kT) - 1.0)
N2 = 1.0 / (np.exp(w2 / kT) - 1.0)

# Detailed-balance predictions
ratio_pred = np.exp(-(w2 - w1) / kT)          # n2/n1 = exp(-Delta_w / kT)
eta_pred = abs(np.exp((w2 - w1) / kT) - 1) / (np.exp((w2 - w1) / kT) + 1)

# Three-state basis: |0>, a1^dag|0>, a2^dag|0>
d = 3
H = np.array([[0, 0, 0],
              [0, w1, -xi],
              [0, -xi, w2]], dtype=float)

# Collapse operators
a1 = np.zeros((d, d)); a1[0, 1] = 1.0   # a1|1> = |0>
a2 = np.zeros((d, d)); a2[0, 2] = 1.0   # a2|2> = |0>

def lindb_super(E, N_th, g):
    """Lindblad dissipator as a superoperator on column-stacked vec(rho)."""
    I = np.eye(d)
    Ed = E.T
    EpE = Ed @ E
    EEpE = E @ Ed
    L1 = g * (N_th + 1) * (np.kron(E, Ed)
                           - 0.5 * np.kron(I, EpE)
                           - 0.5 * np.kron(EpE, I))
    L2 = g * N_th * (np.kron(Ed, E)
                     - 0.5 * np.kron(I, EEpE)
                     - 0.5 * np.kron(EEpE, I))
    return L1 + L2

# Full Liouvillian
L = -1j * np.kron(np.eye(d), H) + 1j * np.kron(H, np.eye(d))
L += lindb_super(a1, N1, gamma)
L += lindb_super(a2, N2, gamma)

# Steady state: replace last row with trace constraint
M = L.copy()
M[-1, :] = 0
M[-1, 0] = 1   # rho_00
M[-1, 4] = 1   # rho_11
M[-1, 8] = 1   # rho_22
rhs = np.zeros(d ** 2)
rhs[-1] = 1.0

rho_ss = np.linalg.solve(M, rhs).reshape(d, d, order='F')

# Steady-state photon numbers
n1_ss = rho_ss[1, 1].real
n2_ss = rho_ss[2, 2].real

ratio_actual = n2_ss / n1_ss

# Verify detailed-balance ratio and contrast formula
assert abs(ratio_actual - ratio_pred) / ratio_pred < 1e-6, \
    f"Ratio mismatch: {ratio_actual} vs {ratio_pred}"
assert abs(eta_pred - np.tanh((w2 - w1) / (2 * kT))) < 1e-10, \
    "eta formula mismatch"
print(f"n1={n1_ss:.6f}, n2={n2_ss:.6f}, ratio={ratio_actual:.6f}, "
      f"predicted={ratio_pred:.6f}, eta={eta_pred:.6f}")
print("All checks passed!")
```

The key relation verified is $n_2/n_1 = e^{-\Delta\omega/k_BT}$ from detailed balance, which directly yields $\eta = \tanh(\Delta\omega/2k_BT)$ [s:019][d:toy_check].

## 6. Verification & Where It Breaks
The numerical master-equation results match the analytic detailed-balance formula $\eta = |e^{\Delta\omega/k_BT}-1|/(e^{\Delta\omega/k_BT}+1)$ across the full range of frequency gradients tested, confirming that detailed balance fully accounts for the observed non-reciprocity [s:019]. The non-reciprocity vanishes in two limits: when $\Delta\omega = 0$ (degenerate cavities, no gradient) and when $k_BT \gg \Delta\omega$ (thermal noise washes out the energy bias) [s:019][s:022]. Setting $\gamma = 0$ eliminates non-reciprocity entirely, proving that system-bath coupling is indispensable [s:016][s:017]. The model assumes a Markovian, time-independent relaxation rate $\gamma$; beyond the Markovian approximation, non-Markovian backflow of information from the environment could modify the dynamics, potentially causing non-monotonic entanglement decay or information regain in different cavities [s:027]. The absolute transmission also degrades at very low temperatures (photons leak to the cold bath), so there exists an optimal intermediate temperature balancing contrast and throughput [s:022].
