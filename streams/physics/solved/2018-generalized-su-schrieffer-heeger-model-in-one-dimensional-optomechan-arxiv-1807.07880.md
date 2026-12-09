---
schema_version: '2.1'
id: ARXIV-1807.07880
kind: solved_problem
title: Generalized Su-Schrieffer-Heeger model in one dimensional optomechanical arrays
year: 2018
streams:
- physics
solved_by: Human
epistemic_status: theoretical
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 5672202c7205df756ca45110144e198cab79ac0ad34a1ca1acf63e2fef26d32c
one_sentence_insight: Driving each cavity in a one-dimensional optomechanical array
  with two optical fields produces a generalized SSH model with three complex hoppings,
  yielding three topological phases and four edge-state types tunable by field phase.
the_trick: By applying two laser tones at distinct frequencies to each cavity mode,
  the linearized optomechanical Hamiltonian acquires a complex intracell hopping Je^{iφ}
  alongside two real intercell hoppings v and z, mapping the array onto a generalized
  SSH model. The tunable phase φ shifts the center of the Bloch-vector ellipse in
  momentum space, enabling continuous control of the winding number through three
  distinct topological phases (W = 0, +1, −1) rather than the two phases available
  in the standard SSH model.
counterfactual: Without the third complex hopping z ≠ 0, the model collapses to the
  standard SSH dimerized chain with only two real hoppings, which supports at most
  one nontrivial topological phase and cannot produce four distinct edge-state types
  or phase-controlled topological transitions.
enabling_conditions:
- Each cavity mode must be driven by two optical fields at distinct frequencies with
  independently controllable amplitudes and phases.
- Linearization requires large classical steady-state amplitudes (|α_j| ≫ 1) with
  optomechanical couplings small compared to mechanical frequencies.
- No direct photon-photon or phonon-phonon hopping between same-type neighboring sites;
  only optomechanical couplings link cavity and mechanical modes.
- Adiabatic pumping protocols require modulation frequencies slow compared to the
  bulk band gap to avoid Landau-Zener transitions.
problem_structure:
  objects: A one-dimensional chain of N cavity (photon) modes a_j and N mechanical
    (phonon) modes b_j, coupled pairwise by optomechanical interactions under external
    optical driving fields.
  unknown: The topological phase diagram (winding number W as a function of hopping
    magnitudes J, v, z and phase φ), the edge-state spectrum in an open chain, and
    adiabatic pumping protocols connecting edge-state types.
  constraints: Only optomechanical couplings between cavity and mechanical modes (no
    direct same-type hopping). Linearization demands |α_j| ≫ 1 and weak optomechanical
    coupling relative to mechanical frequencies. The effective Hamiltonian must preserve
    the bipartite SSH structure with three hoppings.
  objective: Identify all topological phases characterized by integer winding numbers,
    classify edge-state types in an open chain, and demonstrate adiabatic pumping
    between them by tuning driving-field parameters.
  regime: One-dimensional tight-binding regime with N sites, linearized optomechanics
    around large classical amplitudes, and zero-energy edge states well-separated
    from bulk bands when one hopping dominates.
  invariants: The winding number W is a topological invariant that remains constant
    within each phase and changes only at critical parameter values where the Bloch
    vector d(k) passes through the origin (gap closing). The chiral symmetry of the
    bipartite SSH structure protects zero-energy edge states.
failed_attempts:
- approach: Two-dimensional optomechanical crystals for Chern insulators and other
    topological phases
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior optomechanical topological work relied on two-dimensional optomechanical
    crystals, which are far more difficult to fabricate and tune than one-dimensional
    chains, limiting experimental accessibility and parameter control.
  span: s:005
- approach: One-dimensional optomechanical arrays mapped to the standard SSH model
    with two real hoppings
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Previous one-dimensional optomechanical implementations mapped only
    to the standard SSH model with two real hopping amplitudes, restricting the topological
    phase diagram to a single nontrivial phase and precluding richer phase structure
    or phase-controlled transitions.
  span: s:006
- approach: SSH model with three real hopping amplitudes (no complex phase)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Without a complex phase-carrying hopping amplitude, there is no mechanism
    to imprint a controllable phase on the effective photon-phonon coupling, so the
    winding number cannot be tuned through a continuous phase parameter and the two
    distinct nontrivial phases remain inaccessible.
  span: s:007
operator_interface:
  requires:
  - A bipartite lattice with at least two inequivalent sublattice sites per unit cell
  - A linearization regime where classical steady-state amplitudes dominate quantum
    fluctuations
  - Independent external control over at least three distinct hopping amplitudes (magnitudes
    and at least one phase)
  - Tunable external drive parameters (frequency, amplitude) that map continuously
    onto effective coupling phases
  produces:
  - A generalized SSH Bloch Hamiltonian parameterized by three hopping amplitudes
    with a tunable complex phase
  - A winding-number-classified phase diagram with up to three distinct topological
    sectors (W = -1, 0, +1)
  - Multiple localized edge-state types in an open-boundary realization, distinguishable
    by sublattice and boundary
  - Adiabatic pumping protocols connecting all edge-state types via cyclic parameter
    modulation
  conflicts_with:
  - Linearization breaks down when classical amplitudes are not much larger than quantum
    fluctuations
  - Adiabatic pumping fails when modulation frequency approaches the bulk band gap
    (Landau-Zener leakage)
  - Edge-state spectral distinction degrades when intercell hopping asymmetry vanishes
    (z ≈ v)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A multi-parameter-driven bipartite lattice system is reduced via
    linearization and external-field phase imprinting to a generalized tight-binding
    model with three complex hopping amplitudes, whose topological classification
    is captured by a winding number that depends on both coupling magnitudes and a
    continuously tunable phase.

    '
  before_state: 'A bipartite lattice with only two real nearest-neighbor hopping amplitudes,
    supporting at most one nontrivial topological phase (winding number ±1) and a
    single type of boundary-localized state.

    '
  obstacle: 'The two-real-hopping constraint limits the topological phase diagram
    to a single nontrivial sector; no continuous phase parameter exists to drive transitions
    between distinct topological classes, and only one edge-state type can appear
    at each boundary.

    '
  transformation: 'Apply multiple external drives at distinct frequencies to each
    lattice site, linearize around large classical steady-state amplitudes to generate
    a complex intracell hopping Je^{iφ} alongside two real intercell hoppings v and
    z, then map to a Bloch Hamiltonian H''(k) = d(k)·σ whose winding number W is computed
    from the trajectory of d(k) in the Brillouin zone.

    '
  invariant_exploited: 'The winding number W = (1/2π) ∫ d/dk arg[d_x + i d_y] dk is
    a topological invariant of the map from the Brillouin-zone circle to the punctured
    plane, remaining quantized under continuous deformations of (J, v, z, φ) that
    do not close the bulk gap.

    '
  cost_paid: 'Requires strong classical driving fields (|α| ≫ 1) to justify linearization;
    the effective model is valid only in the weak-coupling fluctuation regime; adiabatic
    pumping protocols require modulation slow compared to the bulk gap, limiting operational
    speed.

    '
  preconditions:
  - Bipartite lattice structure with two inequivalent sublattice sites per unit cell
  - At least two independent external drive tones per site to generate a complex hopping
    phase
  - Linearization regime satisfied (classical amplitudes ≫ quantum fluctuations, couplings
    ≪ characteristic frequencies)
  - Bulk band gap remains open throughout the parameter trajectory (no gap closing
    except at topological transitions)
  failure_modes:
  - Linearization invalid when classical steady-state amplitudes are not dominant,
    causing higher-order terms to corrupt the effective SSH mapping
  - Topological invariant becomes ill-defined at gap-closing critical points where
    d(k) passes through the origin
  - Adiabatic pumping fidelity degrades when modulation frequency approaches the bulk
    gap, inducing non-adiabatic (Landau-Zener) transitions between edge and bulk states
  - Edge-state spectral distinction collapses when the intercell hopping asymmetry
    vanishes, merging previously distinct edge-state types
sources:
- id: ARXIV-1807.07880
  title: Generalized Su-Schrieffer-Heeger model in one dimensional optomechanical
    arrays
  url: https://arxiv.org/abs/1807.07880
solves:
- P-generalized-su-schrieffer-heeger-model-in-one-dimensiona
uses:
- linearized-fluctuation-expansion
- multi-tone-phase-imprinting
- bloch-momentum-space-decomposition
- winding-number-topological-invariant
breaks_obstacle:
- two-real-hopping-topological-phase-limitation
- absent-complex-phase-in-effective-coupling
depends_on: []
combines_with:
- ARXIV-2303.07346
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 50.17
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
    exec_on: eng-17
    box: BoxE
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A one-dimensional optomechanical array with three complex hopping amplitudes realizes a generalized SSH model hosting three distinct topological phases (one trivial, two nontrivial) whose transitions are controlled by tuning the strengths and phases of external driving fields [s:002][s:007].
- **The Trick:** By driving each cavity mode with two optical fields at different frequencies, the linearized optomechanical Hamiltonian acquires a complex intracell hopping $Je^{i\phi}$ alongside real intercell hoppings $v$ and $z$, mapping the array onto a generalized SSH model whose winding number depends on both the magnitudes and the phase $\phi$ of the couplings [s:012][s:016].
- **Counterfactual:** Without the third complex hopping $z \neq 0$, the model reduces to the standard SSH model with only two real hoppings, which supports at most two phases (one trivial, one topological) and cannot produce the four distinct edge-state types or the phase-controlled topological transitions demonstrated here [s:012][s:007].

## 1. What Was the Problem?
Topological phases in one-dimensional systems had been demonstrated in various platforms—cold atoms, photonic lattices, mechanical systems, and superconducting circuits—but most optomechanical-array demonstrations of topological physics relied on two-dimensional optomechanical crystals, which are experimentally complex to fabricate and control [s:005]. The standard SSH model, while the simplest one-dimensional topological model, has only two real hopping amplitudes and therefore supports only a single nontrivial topological phase characterized by winding number $W = \pm 1$ or trivial $W = 0$ [s:006][s:015]. A generalized SSH model with three complex hopping amplitudes was known theoretically, but no concrete experimental platform had been proposed to realize it with tunable complex phases, richer phase diagrams, and multiple edge-state types [s:007]. The challenge was to find a physical system where all three hopping amplitudes—including a complex one—could be independently controlled, and where the resulting topological phases and edge states could be observed and manipulated [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior optomechanical topological work focused on two-dimensional optomechanical crystals to engineer Chern insulators and other topological phases, which are far more difficult to fabricate and tune than one-dimensional chains [s:005]. Even in one-dimensional optomechanical arrays, previous implementations mapped to the standard SSH model with only two real hopping amplitudes, limiting the topological phase diagram to a single nontrivial phase [s:006][s:012]. A SSH model with three real hopping amplitudes had been discussed, but the critical missing ingredient was a complex (phase-carrying) hopping amplitude, which requires a mechanism to imprint a controllable phase on the effective photon-phonon coupling [s:007]. Without such a complex hopping, the winding number cannot be tuned through a continuous phase parameter, and the richer phase structure—two distinct nontrivial phases plus a trivial phase—remains inaccessible [s:015][s:019].

## 3. What Solution Worked
The authors proposed a one-dimensional optomechanical array of $N$ cavity modes coupled to $N$ mechanical modes via optomechanical interactions only, with no direct photon-photon or phonon-phonon hopping between neighboring sites [s:010]. Each cavity mode is driven by two external optical fields at distinct frequencies, and after linearization around large classical steady-state amplitudes, the effective Hamiltonian takes the form of a generalized SSH model with three hopping amplitudes: a complex intracell hopping $Je^{i\phi}$, a real intercell hopping $v$ (cavity-to-next mechanical), and a real intercell hopping $z$ (mechanical-to-next cavity) [s:012]. The phase $\phi$ and all three magnitudes $J$, $v$, $z$ are controlled by the strengths and frequencies of the driving fields [s:002][s:011]. This mapping yields a three-phase topological diagram with winding numbers $W = 0, +1, -1$, four types of edge states in an open chain, and adiabatic pumping protocols that transfer excitations between all four edge-state types [s:015][s:025][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Setup the optomechanical array.** Arrange $N$ cavity modes $a_j$ and $N$ mechanical modes $b_j$ in a linear chain, coupled only by optomechanical interactions (no direct photon or phonon hopping between same-type neighbors) [s:010].
2. **Drive each cavity with two optical fields.** Apply two laser tones at frequencies $\omega_{j,0}$ and $\omega_{j,\pm}$ with amplitudes $\Omega_{j,0}$ and $\Omega_{j,\pm}$ to each cavity mode, generating optomechanical coupling terms with distinct phases [s:010][s:011].
3. **Linearize around large classical amplitudes.** Replace $a_j \to \alpha_j(t) + a_j$ where $|\alpha_j| \gg 1$, keeping only first-order quantum fluctuation terms; this requires $\min[|\alpha_{j,0}|, |\alpha_{j,\pm}|] \gg 1$ and that optomechanical couplings are small compared to mechanical frequencies [s:011].
4. **Obtain the generalized SSH Hamiltonian.** The linearized Hamiltonian in the interaction picture becomes $H = \sum_j [Je^{i\phi} a_j^\dagger b_j + v a_{j+1}^\dagger b_j + z b_{j+1}^\dagger a_j] + \text{H.c.}$, where $J$, $v$, $z$ are real and $\phi$ is a tunable phase set by the driving-field parameters [s:012].
5. **Compute the topological invariant.** Under periodic boundary conditions, Fourier-transform to momentum space and write $H'(k) = \mathbf{d}(k) \cdot \hat{\boldsymbol{\sigma}}$ with $d_x(k) = J\cos\phi + (v+z)\cos k$ and $d_y(k) = J\sin\phi + (z-v)\sin k$ [s:016]. The winding number $W$ counts how many times $\mathbf{d}(k)$ winds around the origin as $k$ traverses the Brillouin zone [s:015][s:016].
6. **Map the three-phase diagram.** For $\phi = 0$: $W = +1$ when $z > v$ and $z + v > J$; $W = -1$ when $z < v$ and $z + v > J$; $W = 0$ when $z + v < J$ [s:015]. Tuning $\phi$ away from zero shifts the center of the $d_x$-$d_y$ ellipse to $(J\cos\phi, J\sin\phi)$, inducing topological phase transitions at a critical phase $\phi_c$ [s:019].
7. **Identify four edge-state types in an open chain.** For $N = 8$ sites, four zero-energy edge states appear: left-cavity (LC), left-mechanical (LM), right-cavity (RC), and right-mechanical (RM), each exponentially localized with decay length $\xi$ [s:025].
8. **Demonstrate adiabatic pumping.** By periodically modulating $J(t)$ and $u(t)$ (or $v(t)$ and $z(t)$), edge states are adiabatically pumped from one type to another across the chain, cycling through all four types with two different modulation sequences [s:032][s:035][s:040].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the winding number formula for the generalized SSH model. The Bloch Hamiltonian is $H'(k) = \mathbf{d}(k)\cdot\hat{\boldsymbol{\sigma}}$ with $d_x(k) = J\cos\phi + (v+z)\cos k$ and $d_y(k) = J\sin\phi + (z-v)\sin k$ [s:016]. The winding number is $W = \frac{1}{2\pi}\int_{-\pi}^{\pi} \frac{d}{dk}\arg[d_x + i d_y]\, dk$ [s:015]. We pick three parameter sets: (1) $J=0.5, v=1, z=0.8, \phi=0$ → expect $W=-1$ (since $z < v$ and $z+v > J$); (2) $J=0.5, v=0.8, z=1, \phi=0$ → expect $W=+1$ (since $z > v$ and $z+v > J$); (3) $J=3, v=0.8, z=1, \phi=0$ → expect $W=0$ (since $z+v < J$). We compute $W$ numerically by tracking the angle of $\mathbf{d}(k)$ on a dense $k$-grid and measuring the total winding.

```python
# [d:toy_check]
import numpy as np

def winding_number(J, v, z, phi, Nk=100000):
    k = np.linspace(-np.pi, np.pi, Nk)
    dx = J * np.cos(phi) + (v + z) * np.cos(k)
    dy = J * np.sin(phi) + (z - v) * np.sin(k)
    # Compute angle differences along the loop
    angles = np.unwrap(np.arctan2(dy, dx))
    W = (angles[-1] - angles[0]) / (2 * np.pi)
    return int(np.round(W))

# Case 1: z < v, z+v > J → W = -1
assert winding_number(0.5, 1.0, 0.8, 0.0) == -1, "Case 1 failed"

# Case 2: z > v, z+v > J → W = +1
assert winding_number(0.5, 0.8, 1.0, 0.0) == 1, "Case 2 failed"

# Case 3: z+v < J → W = 0 (trivial)
assert winding_number(3.0, 0.8, 1.0, 0.0) == 0, "Case 3 failed"

# Case 4: verify phase dependence — with phi != 0, phase transition occurs
# At phi=0, J=1.2, v=1, z=0.8 → z<v, z+v=1.8>J=1.2 → W=-1
assert winding_number(1.2, 1.0, 0.8, 0.0) == -1, "Case 4a failed"
# At large phi, the ellipse center moves away from origin → W=0
assert winding_number(1.2, 1.0, 0.8, 0.5) == 0, "Case 4b failed"

print("All winding number checks passed.")
```

## 6. Verification & Where It Breaks
The winding number computation is verified numerically for multiple parameter regimes, confirming the three-phase diagram: $W = +1$, $W = -1$, and $W = 0$ as predicted analytically [s:015][s:016]. The phase transition at critical $\phi_c$ is confirmed by the condition $\tan\phi_c = \frac{z-v}{z+v}\tan k$ with $\cos^2 k = \frac{J^2 - (z-v)^2}{(z+v)^2 - (z-v)^2}$, where the winding number becomes ill-defined because $\mathbf{d}(k)$ passes through the origin [s:019]. The linearization step requires $|\alpha_j| \gg 1$ and that optomechanical couplings $|g_{j,\mu}\alpha_{j,\mu}|$ are much smaller than mechanical frequencies $\omega_{m,j}$ [s:011]; if these conditions are violated, the effective SSH mapping breaks down. The adiabatic pumping protocols require slow modulation ($\omega$ small compared to the bulk band gap) to avoid Landau-Zener transitions between edge and bulk states, which degrade the pumping fidelity [s:034][s:037]. The four edge-state types are well-separated only when one hopping dominates ($z \ll v$ or $z \gg v$); at $z = v$, avoided level crossings for next-nearest-neighbor eigenmodes disappear, reducing the spectral distinction between edge-state types [s:024].
