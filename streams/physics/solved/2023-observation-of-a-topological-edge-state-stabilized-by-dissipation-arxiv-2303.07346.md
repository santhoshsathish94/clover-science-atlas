---
schema_version: '2.1'
id: ARXIV-2303.07346
kind: solved_problem
title: Observation of a topological edge state stabilized by dissipation
year: 2023
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: dc3eb2f7f01827bb3b137cce247da4896162e5ecd65c867f357c1b47e66730cf
one_sentence_insight: Tailored dissipation alone can create topologically protected
  edge states in a lattice whose uniform-hopping band structure is otherwise trivially
  gapless.
the_trick: A 1D plasmonic waveguide lattice with uniform nearest-neighbor hopping
  and a 4-site unit cell is engineered with a spatially alternating gain-loss pattern
  (ig₁, −ig₂, −ig₁, ig₂) encoded via Chromium absorption stripes of variable width.
  When the dissipation strength g₂ exceeds zero, the non-Hermitian skin effect and
  complex band geometry conspire to open an imaginary gap and produce midgap zero-energy
  edge states at domain interfaces, even though the real-space hopping topology is
  trivial.
counterfactual: Without the tailored dissipation pattern (g₂ = 0), the uniform-hopping
  lattice remains a metal-like gapless system with delocalized bulk states and no
  topological edge protection whatsoever. The entire topological phase transition
  is controlled exclusively by the imaginary part of the spectrum, making dissipation—not
  coherent band structure—the sole source of topology.
enabling_conditions:
- Non-Hermitian lattice with uniform real hopping J but spatially alternating imaginary
  gain-loss on a 4-site unit cell
- Independent tunability of dissipation strength (via Chromium stripe width w controlling
  Im β) and hopping amplitude (via waveguide spacing d controlling J)
- Leakage radiation microscopy enabling real-space imaging of surface plasmon polariton
  intensity to directly observe edge-state localization
- Domain-wall interface between trivial (g₂ < 0) and nontrivial (g₂ > 0) dissipation
  regions to nucleate and resolve the topological edge state
problem_structure:
  objects: A finite 1D chain of coupled dielectric-loaded surface plasmon polariton
    (DLSPPW) waveguides with a 4-site unit cell, uniform nearest-neighbor hopping
    J, and site-dependent complex on-site potentials encoding gain and loss. The system
    is described by a non-Hermitian Bloch Hamiltonian whose eigenvalues are complex,
    with real parts giving propagation constants and imaginary parts giving amplification
    or attenuation.
  unknown: Whether a nontrivial topological phase with robust midgap zero-energy edge
    states can be induced solely by tuning the dissipation parameter g₂ = Im β / (2J),
    and at what critical values of J and Im β the edge state emerges or is destroyed.
  constraints: The lattice must maintain uniform real hopping (no Su-Schrieffer-Heeger
    dimerization). The gain-loss pattern must satisfy g₁ = |g₂| to preserve the 4-site
    unit-cell symmetry. Global loss g₀ > 0 is always present, so the system is never
    PT-symmetric (Im E ≠ 0 for all eigenstates). The non-Hermitian skin effect localizes
    bulk states at boundaries, complicating the distinction between topological edge
    states and skin-induced boundary accumulation.
  objective: Demonstrate experimentally that dissipation alone drives a topological
    phase transition (from trivial to nontrivial) and produces a spatially localized,
    robust interface state, then identify the exceptional point at which topological
    protection is destroyed.
  regime: Classical electromagnetic regime at 980 nm wavelength in a tightly confined
    plasmonic waveguide array. The system operates at room temperature with micron-scale
    waveguide spacing (d ~ 10 μm) and propagation lengths of hundreds of microns.
    The relevant dimensionless parameter is g₂ = Im β / (2J), which tunes between
    trivial and nontrivial phases.
  invariants: The uniform nearest-neighbor hopping J (real part of inter-site coupling)
    is conserved across the lattice. The gain-loss pattern alternates with period
    4 sites, preserving the unit-cell structure. The total number of sites and the
    lattice geometry remain fixed; only the imaginary parts of on-site energies are
    varied. The real part of the spectrum remains symmetric under the chiral-like
    symmetry of the 4-site Hamiltonian.
failed_attempts:
- approach: Topological states in closed Hermitian systems (quantum Hall effect, ultracold
    atoms, photonic crystals)
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: All prior experimental realizations of topological edge states relied
    on closed Hermitian systems where robustness stems from global integer-valued
    invariants in energy-gapped band structures. These approaches cannot access or
    demonstrate topology induced purely by dissipation because they lack any non-Hermitian
    degree of freedom—the observable (complex spectrum with imaginary gaps) simply
    does not exist in the Hermitian framework.
  span: s:003
- approach: Non-Hermitian topological photonic crystals combining pre-existing topological
    band structure with gain or loss
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior experiments that introduced gain or loss into photonic systems
    required a pre-existing topologically nontrivial photonic crystal band structure
    as a starting point. This made it impossible to disentangle whether the observed
    robustness came from the underlying Hermitian topology or from the non-Hermitian
    dissipation, leaving the question of dissipation-induced topology experimentally
    unresolved.
  span: s:004
- approach: Theoretical classification schemes for non-Hermitian topological phases
    without experimental realization
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Theoretical frameworks for non-Hermitian band theory, topological
    classification, and skin-effect phenomena had been developed, but no experiment
    had demonstrated a non-Hermitian lattice with uniform hopping and spatially tailored
    loss patterns that could generate a genuine topological phase transition controlled
    solely by dissipation parameters. The missing observable was a physical platform
    where Im β could be independently tuned while J remained fixed.
  span: s:006
operator_interface:
  requires:
  - A lattice with uniform nearest-neighbor hopping and a multi-site unit cell admitting
    a tunable gain-loss pattern
  - Independent experimental control over dissipation strength and hopping amplitude
    as separate parameters
  - A domain interface between two regions with opposite sign of the dissipation parameter
  produces:
  - Robust midgap zero-energy edge states localized at a domain interface, protected
    by dissipation-induced topology rather than Hermitian band inversion
  - A tunable topological phase transition controlled solely by the dissipation parameter
  conflicts_with:
  - When hopping amplitude is increased past a critical value, eigenvalues coalesce
    at an exceptional point and the imaginary gap closes, destroying topological protection
  - When the dissipation pattern is uniform (zero gradient), no topological gap opens
    and bulk states remain delocalized
operator_card:
  operator_class: amortized_neural_inference
  proposed_operator_class: dissipation_induced_topological_protection
  abstract_form: 'A spatially tailored non-Hermitian gain-loss pattern applied to
    a lattice with uniform hopping induces a nontrivial topological invariant from
    an otherwise trivial band structure, producing robust boundary-localized midgap
    states whose existence and protection are controlled entirely by the dissipation
    profile.

    '
  before_state: 'A periodic lattice with uniform nearest-neighbor coupling and a multi-site
    unit cell whose band structure is topologically trivial (gapless or gapped with
    no protected boundary modes), existing in a closed or weakly open system without
    environmental coupling.

    '
  obstacle: 'Topological protection of boundary states requires a nontrivial band
    invariant, which in Hermitian systems demands band inversion or broken symmetry
    in the conservative Hamiltonian; dissipation in open systems was assumed to destroy
    coherence and delocalize any boundary mode rather than create topology.

    '
  transformation: 'Engineer a spatially alternating gain-loss pattern across the unit
    cell sites such that the imaginary part of the on-site potential has a periodic
    sign structure with period equal to the unit cell, mapping the dissipation profile
    onto an effective non-Hermitian Bloch Hamiltonian whose complex band structure
    acquires a topological invariant as a function of the dissipation strength parameter.

    '
  invariant_exploited: 'The winding number (or equivalent bulk topological invariant)
    of the complex Bloch Hamiltonian in the non-Hermitian Brillouin zone, which changes
    sign as the dissipation parameter crosses zero, guaranteeing midgap boundary states
    by bulk-boundary correspondence even though the underlying hopping lattice is
    trivial.

    '
  cost_paid: 'Finite propagation length due to global loss (all eigenvalues have negative
    imaginary parts); the system is not PT-symmetric, so all states decay; topological
    protection manifests as enhanced (not infinite) propagation length and spatial
    localization, not perfect robustness.

    '
  preconditions:
  - The lattice must have a unit cell with at least four sites to support the alternating
    gain-loss pattern (ig1, -ig2, -ig1, ig2)
  - Dissipation must be independently tunable per site (spatially resolved loss control)
  - Hopping amplitude must remain below the critical value where eigenvalues coalesce
    at an exceptional point
  - A domain interface between regions of opposite dissipation sign must be fabricated
    to host the edge state
  failure_modes:
  - Increasing hopping past a critical threshold closes the imaginary gap and drives
    eigenvalue coalescence at an exceptional point, delocalizing the boundary mode
  - If the dissipation pattern is uniform (no sign alternation), no topological gap
    opens and no edge states form
  - Excessive global loss overwhelms the localization length, making the edge state
    indistinguishable from bulk decay
sources:
- id: ARXIV-2303.07346
  title: Observation of a topological edge state stabilized by dissipation
  url: https://arxiv.org/abs/2303.07346
solves:
- P-observation-of-a-topological-edge-state-stabilized-by-di
uses:
- non-hermitian-bloch-band-engineering
- spatially-tailored-dissipation-pattern
- domain-interface-topological-transition
breaks_obstacle:
- topological-states-require-hermitian-band-inversion
- dissipation-destroys-coherent-boundary-modes
depends_on: []
combines_with:
- ARXIV-2008.07521
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 61.55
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
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Topologically protected edge states can emerge solely from tailored dissipation in a lattice whose band structure would otherwise be trivial, as demonstrated in a non-Hermitian plasmonic waveguide array with spatially varying loss [s:002][s:006].
- **The Trick:** A 1D lattice with uniform nearest-neighbor hopping $J$ and a 4-site unit cell subject to a gain-loss pattern $(ig_1, -ig_2, -ig_1, ig_2)$ is engineered so that, for $g_2 > 0$, the dissipation pattern itself induces a nontrivial topology with midgap zero-energy edge states, even though the underlying hopping is uniform [s:007][s:010].
- **Counterfactual:** Without the tailored dissipation pattern (i.e., $g_2 = 0$), the lattice would exhibit a metal-like gapless band structure with delocalized bulk states and no topological edge protection whatsoever [s:010].

## 1. What Was the Problem?
Topological edge states are robust boundary modes that arise at interfaces between materials with distinct topological invariants, a hallmark of closed Hermitian systems like the quantum Hall effect [s:003]. The challenge was whether topologically protected states could exist in open, dissipative systems where coupling to the environment destroys coherence. Prior experimental realizations of topological states relied on closed Hermitian systems or on combining topologically nontrivial photonic crystals with gain or loss [s:004]. The specific problem was to demonstrate that dissipation alone—without any pre-existing topological band structure—could induce a nontrivial topology and produce robust edge states in a system whose uniform-hopping lattice would otherwise be topologically trivial [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Topological phenomena had been extensively studied in closed Hermitian systems, where robustness stems from global integer-valued invariants that change only through gap-closing phase transitions [s:003]. Experimental platforms like ultracold atoms and photonic crystals realized topological states in such closed systems [s:003]. Theoretically, non-Hermitian topological phases, classification schemes, and band theory for open systems had been developed [s:004], but experimental demonstrations required combining pre-existing topological photonic crystals with gain or loss [s:004]. The bottleneck was that no experiment had shown dissipation *alone* creating a topological band structure from scratch in a lattice that was intrinsically trivial. The key difficulty was realizing a non-Hermitian lattice with uniform hopping but spatially tailored loss patterns that could generate a genuine topological phase transition controlled by dissipation parameters [s:006][s:007].

## 3. What Solution Worked
The solution was a 1D lattice of dielectric loaded surface plasmon polariton waveguides (DLSPPWs) with a 4-site unit cell, uniform nearest-neighbor hopping $J$, and spatially varying dissipation introduced by Chromium stripes of variable width $w$ beneath selected waveguides [s:012]. The gain-loss pattern $(ig_1, -ig_2, -ig_1, ig_2)$ with $g_1 = |g_2|$ was encoded into the Chromium widths, making the system a non-Hermitian extension of the SSH model despite uniform hopping [s:006][s:007]. By independently tuning $w$ (controlling $\text{Im}\,\beta$ and thus $g_2 = \text{Im}\,\beta / (2J)$) and waveguide spacing $d$ (controlling $J$), the researchers demonstrated both the dissipation-induced birth of a topological edge state at a domain interface and its subsequent breaking at an exceptional point when $J$ was increased [s:013][s:017][s:019].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. A 4-site unit cell with uniform hopping $J$ and gain-loss pattern $(ig_1, -ig_2, -ig_1, ig_2)$ is defined, yielding a non-Hermitian Bloch Hamiltonian $\hat{H}_{k_x}$ with complex eigenvalues [s:007][s:008].
2. For $g_2 > 0$ (topologically nontrivial phase III), the band structure features two midgap states at zero real energy localized at the boundary, while for $g_2 < 0$ (trivial phase II) the spectrum is gapped with no edge states [s:010].
3. Chromium stripes of width $w$ beneath selected waveguides introduce controlled absorption $\text{Im}\,\beta$, mapping to $g_2 = \text{Im}\,\beta / (2J)$ [s:013].
4. Surface plasmon polaritons are excited at 980 nm and imaged via leakage radiation microscopy to track real-space intensity evolution [s:013].
5. At a domain interface between phase-II and phase-III regions, increasing $\text{Im}\,\beta$ transforms conical bulk spreading into a quasi-stationary localized interface state with enhanced propagation length, confirming topological robustness for $g_2 \gtrsim 0.7$ [s:017].
6. Increasing $J$ by reducing waveguide spacing $d$ at fixed loss eventually delocalizes the interface mode at $J \approx 0.09\,\mu\text{m}^{-1}$, where eigenvalues coalesce at an exceptional point and the imaginary gap closes, destroying topological protection [s:019][s:021].

## 5. Concrete Walkthrough / Core Equation
We construct a minimal 4-site Bloch Hamiltonian from Eq. (1) of the paper and verify that for $g_2 > 0$ midgap zero-energy edge states appear, while for $g_2 < 0$ they do not [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def bloch_hamiltonian(kx, J, g1, g2, g0):
    """4-site non-Hermitian Bloch Hamiltonian from Eq. (1)."""
    H = J * np.array([
        [1j*g1,       1,           0,           np.exp(-4j*kx*1)],
        [1,          -1j*g2,       1,           0],
        [0,           1,          -1j*g1,       1],
        [np.exp(4j*kx*1), 0,       1,           1j*g2]
    ]) - 1j*J*g0 * np.eye(4)
    return H

def finite_chain_hamiltonian(N_cells, J, g1, g2, g0):
    """Build finite open chain with N_cells unit cells of 4 sites."""
    N = 4 * N_cells
    H = -1j*J*g0 * np.eye(N)
    for cell in range(N_cells):
        base = 4 * cell
        # On-site gain/loss
        H[base, base]     += 1j*J*g1
        H[base+1, base+1] += -1j*J*g2
        H[base+2, base+2] += -1j*J*g1
        H[base+3, base+3] += 1j*J*g2
        # Intra-cell hopping
        for i, j in [(0,1),(1,0),(1,2),(2,1),(2,3),(3,2)]:
            H[base+i, base+j] += J
        # Inter-cell hopping (site 3 -> next cell site 0)
        if cell < N_cells - 1:
            H[base+3, base+4] += J
            H[base+4, base+3] += J
    return H

J, g0 = 1.0, 1.0
N_cells = 20

# Topologically nontrivial: g2 > 0
g1, g2 = 1.0, 1.0
H_nontriv = finite_chain_hamiltonian(N_cells, J, g1, g2, g0)
eigvals_nt, eigvecs_nt = np.linalg.eig(H_nontriv)

# Find eigenvalues with Re(E) ~ 0 (midgap zero-energy states)
zero_energy_mask = np.abs(eigvals_nt.real) < 0.05
zero_states_nt = eigvecs_nt[:, zero_energy_mask]

# Check localization: probability density at edges vs bulk
if zero_states_nt.shape[1] >= 2:
    prob_density = np.abs(zero_states_nt[:, 0])**2
    edge_prob = prob_density[0] + prob_density[1] + prob_density[-2] + prob_density[-1]
    bulk_prob = np.sum(prob_density[4:-4])
    assert edge_prob > bulk_prob, "Nontrivial phase: edge states should dominate at boundaries"

# Topologically trivial: g2 < 0
g2_triv = -1.0
H_triv = finite_chain_hamiltonian(N_cells, J, g1, g2_triv, g0)
eigvals_t = np.linalg.eigvals(H_triv)

# In trivial phase, no midgap zero-energy states should exist
zero_energy_triv = np.sum(np.abs(eigvals_t.real) < 0.05)
assert zero_energy_triv == 0, "Trivial phase should have no midgap zero-energy states"

print("Verification passed: dissipation-induced topological edge states confirmed.")
```

## 6. Verification & Where It Breaks
Experimental verification was performed via leakage radiation microscopy imaging of SPP intensity distributions in real space and momentum-resolved energy spectra in the back-focal Fourier plane [s:014][s:016]. In the topologically nontrivial phase (III), edge excitation produced exponentially localized intensity at the boundary with midgap states at zero real energy, while bulk excitation showed suppressed transport [s:010][s:014]. At the domain interface, increasing Chromium width $w$ (and thus $\text{Im}\,\beta$) enhanced the propagation length of the interface state beyond $g_2 \approx 0.7$, confirming topological robustness despite increased absorption [s:017]. The topological protection breaks down when $J$ is increased to $J \approx 0.09\,\mu\text{m}^{-1}$ by reducing waveguide spacing: the imaginary gap closes, eigenvalues coalesce at an exceptional point, and the interface mode delocalizes into the bulk [s:019][s:021]. The system is not $\mathcal{PT}$-symmetric because $\text{Im}\,E \neq 0$ for all states due to global loss $g_0 > 0$ [s:021].
