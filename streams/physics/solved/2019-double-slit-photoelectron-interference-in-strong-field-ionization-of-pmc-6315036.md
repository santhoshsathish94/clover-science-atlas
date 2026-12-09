---
schema_version: '2.1'
id: PMC-6315036
kind: solved_problem
title: Double-slit photoelectron interference in strong-field ionization of the neon
  dimer
year: 2019
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: e6c725c3e69b31456530edcf28eb855f9c2f20114faf09fa107aeafe4a8fc1d2
one_sentence_insight: Two-center photoelectron interference survives strong-field
  tunneling ionization of the neon dimer, and postselecting the dissociation channel
  switches between gerade and ungerade fringe patterns.
the_trick: Coincident detection of fragment ions via COLTRIMS reveals the molecular
  axis orientation for every ionization event, allowing projection of the photoelectron
  momentum onto the bond axis. The kinetic energy release of the fragments separates
  gerade from ungerade dissociation channels, so gating on KER isolates events from
  a single orbital symmetry and preserves a definite phase offset Δϕ, yielding clean
  interference fringes instead of washed-out averages.
counterfactual: Without coincidence ion detection, randomly oriented gas-phase molecules
  would average the molecular-frame interference to a featureless lab-frame distribution.
  Mixing both dissociation channels would superimpose fringes (Δϕ = 0) with anti-fringes
  (Δϕ = π), converting the pattern into a flat background and destroying the signal
  entirely.
enabling_conditions:
- Neon dimer dissociates rapidly along the bond axis into Ne⁰ and Ne⁺, so the Ne⁺
  recoil direction directly encodes the molecular axis at the moment of ionization.
- The two dissociation channels (gerade ~0.15 eV KER, ungerade ~1.3 eV KER) are energetically
  separated enough to be gated by ion momentum magnitude.
- COLTRIMS provides 3D momentum measurement of both electron and ion in coincidence,
  enabling molecular-frame reconstruction.
- Normalization by the monomer photoelectron spectrum removes intrinsic tunneling-ionization
  weighting, exposing the interference modulation.
- A cold molecular beam with matter-wave diffraction selection raises the Ne₂ fraction
  from ~2% to ~20%, providing sufficient coincidence statistics.
problem_structure:
  objects: Photoelectron wavefunctions emitted coherently from two atomic centers
    of a homonuclear dimer, each carrying a definite orbital symmetry (gerade or ungerade)
    and a phase factor e^(±ik·R/2) set by the internuclear separation vector R.
  unknown: The molecular-frame photoelectron momentum distribution P(k∥, k⊥) as a
    function of bond-axis projection k∥, and the internuclear distance R encoded in
    the fringe spacing.
  constraints: The electron is born at a tunnel exit displaced from the atomic centers,
    not at the nuclei themselves. The Coulomb field of the parent ion deforms the
    electron phase front. For homonuclear dimers, gerade and ungerade channels carry
    a relative phase offset of Δϕ = π, so mixing them cancels the interference.
  objective: Resolve and identify clean two-center interference fringes in the molecular-frame
    photoelectron momentum distribution, separated by orbital symmetry, and extract
    the internuclear bond length from fringe spacing.
  regime: Strong-field tunneling ionization regime (Keldysh γ ≈ 0.4–0.72) for a weakly
    bound van der Waals dimer (Ne₂) at ~60 K, with 40 fs, 780 nm laser pulses at intensities
    of 7.3×10¹⁴–1.2×10¹⁵ W cm⁻².
  invariants: The total photoelectron flux (summed over both symmetry channels) is
    conserved. The fringe spacing is inversely proportional to the internuclear distance
    R. The gerade channel always has a constructive maximum at k∥ = 0; the ungerade
    channel always has a destructive minimum there.
failed_attempts:
- approach: Direct extension of weak-field (single-photon) two-center interference
    to the strong-field tunneling regime
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: In strong-field ionization the electron is born at a tunnel exit
    displaced from the atomic centers by a distance comparable to the bond length,
    making the effective slit separation ambiguous, and the Coulomb field of the parent
    ion causes massive deformation of the electron phase front, potentially scrambling
    the two-center interference coherence.
  span: s:005
- approach: Observing two-center interference in lab-frame photoelectron spectra of
    randomly oriented gas-phase molecules
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Randomly oriented molecules in a gas-phase target average over all
    molecular axis directions, washing out the molecular-frame interference fringes
    in the lab-frame momentum distribution, so the two-center signal is unresolvable
    without coincidence reconstruction of the molecular axis.
  span: s:013
- approach: Mixing both dissociation channels (gerade and ungerade) in a single measurement
    for homonuclear dimers
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Electrons from gerade and ungerade orbitals carry a relative phase
    difference of Δϕ = π, which converts interference fringes into anti-fringes; mixing
    both channels superimposes constructive and destructive patterns that cancel,
    destroying the interference signal entirely.
  span: s:013
- approach: Using only H₂ (or similar one-symmetry molecules) to avoid the gerade/ungerade
    mixing problem
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: H₂ has only one symmetry type, so it avoids the channel-mixing problem
    but cannot demonstrate the symmetry-dependent switching between gerade and ungerade
    interference patterns, limiting the generality of the two-center interference
    demonstration.
  span: s:013
operator_interface:
  requires:
  - A two-center emitter whose bond axis can be reconstructed per-event from a coincident
    fragment measurement
  - Two or more distinguishable dissociation channels separable by kinetic energy
    release, each mapping to a definite orbital symmetry with a known relative phase
    Δϕ
  - A single-center reference spectrum (monomer) to divide out the intrinsic emission
    envelope
  - Coherent emission from both centers with a fixed phase relationship set by the
    bond vector R and orbital parity
  produces:
  - Molecular-frame photoelectron momentum distribution with resolved interference
    fringes whose spacing encodes the internuclear distance
  - Channel-isolated fringe patterns with definite constructive or destructive character
    at k∥ = 0, determined by orbital symmetry parity
  conflicts_with:
  - When both symmetry channels are mixed, fringes and anti-fringes cancel and the
    interference pattern is destroyed
  - When the bond axis cannot be resolved per-event, the ensemble average washes out
    the molecular-frame fringe structure
  - When the strong field shifts potential curves enough that the bond length extracted
    from fringe spacing disagrees with spectroscopic values
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Coincident detection of a probe particle and a tagged fragment reconstructs
    the source-frame orientation for each event, enabling postselection by a conserved
    quantum number (kinetic energy release) that isolates a single symmetry channel,
    after which normalization by a single-source reference reveals interference fringes
    encoding the inter-source separation.

    '
  before_state: 'An ensemble of two-center emitters with random orientations, each
    capable of emitting a probe particle from either of two sites with a definite
    but unknown relative phase; the lab-frame momentum distribution is a superposition
    of orientation-averaged patterns with mixed symmetry channels, yielding no visible
    fringe structure.

    '
  obstacle: 'Three compounding obstructions: (1) random orientation of the two-center
    system in the lab frame averages away the interference pattern; (2) mixing of
    two symmetry channels with opposite intrinsic phase (Δϕ = 0 vs Δϕ = π) converts
    constructive fringes into destructive anti-fringes, canceling the signal; (3)
    the probe particle''s emission point is displaced from the source centers by a
    field-dependent tunnel exit, making the effective slit separation ambiguous.

    '
  transformation: 'Step 1 — Coincident fragment detection tags the bond-axis direction
    for every ionization event, projecting the probe momentum onto the molecular frame.
    Step 2 — Kinetic energy release of the fragments sorts events into discrete symmetry
    channels, each with a definite Δϕ. Step 3 — Division by the single-center reference
    spectrum removes the intrinsic emission envelope, leaving only the two-center
    interference term 1 + cos(k∥R + Δϕ).

    '
  invariant_exploited: 'The parity of the initial-state orbital symmetry (gerade Δϕ
    = 0, ungerade Δϕ = π) is a conserved quantum number that survives ionization and
    dissociation, allowing postselection by kinetic energy release to isolate a single
    definite phase offset. The interference phase k∥R is invariant under the strong-field
    acceleration and Coulomb distortion because both centers experience the same field,
    so the relative phase between the two emission amplitudes is preserved.

    '
  cost_paid: 'Coincident detection drastically reduces count rate (only events with
    both fragments detected are usable). Kinetic energy release gating discards events
    in the intermediate KER region and excludes parts of the ground-state bond-length
    distribution, biasing the measured bond-length distribution. The monomer normalization
    assumes the single-center emission envelope is identical in the dimer, which neglects
    inter-site scattering corrections that reduce fringe contrast.

    '
  preconditions:
  - The two-center system must dissociate rapidly enough that the fragment momentum
    direction is locked to the bond axis at the moment of ionization
  - The two dissociation channels must be resolvable in kinetic energy release with
    sufficient separation to avoid channel mixing
  - The coherence length of the emitted probe must exceed the inter-center separation
    (i.e., the probe wavepacket must overlap both centers)
  - A single-center reference spectrum must be available under identical emission
    conditions
  failure_modes:
  - If the strong field shifts the potential energy curves asymmetrically, the bond
    length extracted from fringe spacing disagrees with the field-free spectroscopic
    value
  - If the two symmetry channels are not cleanly separated by kinetic energy release,
    residual mixing reduces fringe contrast toward zero
  - If the probe emission point displacement varies significantly event-to-event,
    the effective slit separation becomes uncertain and fringe spacing is smeared
  - If the inter-site scattering of the outgoing probe is not negligible, the simple
    two-center superposition model underestimates contrast reduction
sources:
- id: PMC-6315036
  title: Double-slit photoelectron interference in strong-field ionization of the
    neon dimer
  url: https://doi.org/10.1038/s41467-018-07882-8
solves:
- P-double-slit-photoelectron-interference-in-strong-field-i
uses:
- coincident-momentum-tagging
- kinetic-energy-release-channel-sorting
- monomer-normalized-interference-extraction
- coherent-two-center-superposition
breaks_obstacle:
- random-orientation-ensemble-washout
- mixed-symmetry-channel-fringe-antifringe-cancellation
- tunnel-exit-displacement-ambiguity
- coulomb-wavefront-distortion
depends_on: []
combines_with:
- ARXIV-2111.01886
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 62.05
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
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
- **One-Sentence Insight:** Two-center photoelectron interference survives strong-field tunneling ionization of the neon dimer, and by postselecting the dissociation channel of the residual ion one can switch between gerade and ungerade interference patterns in the molecular-frame photoelectron momentum distribution [s:002][s:006].
- **The Trick:** Coincident detection of fragment ions via COLTRIMS reveals the molecular axis for every ionization event, allowing projection of the photoelectron momentum onto the bond axis and separation of gerade/ungerade channels by kinetic energy release [s:008][s:013].
- **Counterfactual:** Without coincidence ion detection, randomly oriented gas-phase molecules would wash out the interference pattern in the lab frame, and mixing both dissociation channels would convert fringes to anti-fringes, destroying the signal entirely [s:013][s:008].

## 1. What Was the Problem?
The double-slit experiment is the canonical demonstration of wave-particle duality, but extending it to strong-field ionization of molecules faced fundamental obstacles [s:004]. In strong-field ionization, the electron is born at a tunnel exit displaced from the atomic centers by a distance comparable to the molecular bond length, and is then accelerated by the laser field to its final momentum at an even larger distance [s:005]. This raises the question of which momentum is relevant for setting the fringe spacing of the interference pattern [s:005]. Furthermore, the Coulomb field of the parent ion causes massive deformation of the electron's phase front, particularly for linearly polarized light, which could scramble the two-center interference [s:005]. Prior to this work, experimental evidence for double-slit interference in the strong-field regime was limited to suppression of ionization efficiency in oxygen and xenon dimers, not direct observation of molecular-frame interference fringes [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Two-center interference had been observed in weak-field (single-photon) ionization of H₂, N₂, O₂, weakly bound Ne₂, and simple hydrocarbons, but transferring this to strong-field ionization raised serious concerns [s:004][s:005]. The tunnel exit position is not at the atomic centers, so the effective slit separation is ambiguous [s:005]. Laser-driven acceleration and Coulomb interaction with the parent ion distort the electron wavefront, potentially destroying coherence between the two emission centers [s:005]. Additionally, for homonuclear molecules, electrons from gerade and ungerade orbitals carry a relative phase difference of Δϕ = π, which converts interference fringes to anti-fringes and washes out the pattern if both channels are mixed [s:013]. Most molecular double-slit experiments therefore used H₂, which has only one symmetry type, avoiding this problem [s:013].

## 3. What Solution Worked
The key advance was using COLTRIMS (cold target recoil ion momentum spectroscopy) to measure the 3D momenta of both the electron and the fragment ion in coincidence, enabling reconstruction of the photoelectron momentum distribution in the molecular frame [s:008][s:025]. Neon dimers dissociate rapidly along the bond axis into Ne⁰ and Ne⁺, so the emission direction of the Ne⁺ ion directly gives the molecular axis orientation [s:008]. The kinetic energy release (KER) of the fragments separates two dissociation pathways: a low-energy channel (~0.15 eV) from the gerade 2pσ_g orbital (direct dissociation) and a higher-energy channel (~1.3 eV) from the ungerade 2pσ_u orbital (indirect dissociation) [s:011]. By gating on KER, the experiment isolates events from a single orbital symmetry, preserving a definite Δϕ and yielding clean interference fringes [s:013]. Normalizing the dimer spectra by the monomer photoelectron spectrum removes the intrinsic tunneling ionization weighting, revealing the interference stripes [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Neon dimers were prepared in a molecular beam at 60 K and selected by matter-wave diffraction through a 100 nm transmission grating, increasing the Ne₂ yield from ~2% to 20% relative to monomer [s:024].
2. The dimers were singly ionized by a 40 fs, 780 nm laser field at intensities of 7.3×10¹⁴ W cm⁻² (circular, Keldysh γ = 0.72) or 1.2×10¹⁵ W cm⁻² (linear, γ = 0.4) [s:009].
3. COLTRIMS detected charged fragments in coincidence, recording 3D momenta of both the electron and the Ne⁺ ion [s:025].
4. The Ne⁺ ion momentum direction defined the molecular axis; the electron momentum was projected onto this axis to obtain k∥ and k⊥ components [s:008].
5. Events were sorted by ion momentum magnitude into direct dissociation (3.5–17 a.u., gerade channel) and indirect dissociation (37–46 a.u., ungerade channel) [s:027].
6. Each channel's photoelectron spectrum was divided by the monomer spectrum to remove tunneling ionization weighting, revealing interference fringes perpendicular to the molecular axis [s:014].
7. Theoretical reproduction was achieved by coherently superimposing two copies of a single-atom TDSE-computed photoelectron distribution with phase factors e^(±ik·R/2) and a ±1 sign for gerade/ungerade symmetry [s:015][s:028].
8. The fringe spacing varied with internuclear distance (encoded in ion momentum), confirming the two-center interference mechanism and enabling bond-length measurement [s:019].

## 5. Concrete Walkthrough / Core Equation
The core equation for two-center interference is the probability distribution from superposition of two spherical waves with momentum **k** emerging from centers separated by **R** [s:007]. For a simple two-slit setup, the interference term is proportional to 1 + cos(k∥R + Δϕ), where k∥ is the momentum component along the slit separation and Δϕ is the initial phase difference [s:007]. For gerade symmetry, Δϕ = 0 (constructive at k∥ = 0); for ungerade, Δϕ = π (destructive at k∥ = 0) [s:013]. Below is a toy check verifying that the interference formula produces a minimum at k∥ = 0 for Δϕ = π and a maximum for Δϕ = 0, with a specific bond length R [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two-center interference: P(k_par) = 1 + cos(k_par * R + delta_phi)
# Bond length R = 2.93 a.u. (from [s:028])
R = 2.93  # a.u.

# Case 1: gerade symmetry, delta_phi = 0 → constructive max at k_par = 0
delta_phi_g = 0.0
k_par = 0.0
P_g = 1 + np.cos(k_par * R + delta_phi_g)
assert np.isclose(P_g, 2.0), f"Expected constructive max 2.0, got {P_g}"

# Case 2: ungerade symmetry, delta_phi = pi → destructive min at k_par = 0
delta_phi_u = np.pi
P_u = 1 + np.cos(k_par * R + delta_phi_u)
assert np.isclose(P_u, 0.0), f"Expected destructive min 0.0, got {P_u}"

# Case 3: first fringe maximum for gerade at k_par = 2*pi/R
# (cos completes one full cycle: cos(2*pi) = 1)
k_first_max = 2.0 * np.pi / R
P_first = 1 + np.cos(k_first_max * R + delta_phi_g)
assert np.isclose(P_first, 2.0), f"Expected first max 2.0, got {P_first}"

# Case 4: first fringe minimum for ungerade at k_par = 2*pi/R
# (cos(2*pi + pi) = cos(3*pi) = -1)
P_first_u = 1 + np.cos(k_first_max * R + delta_phi_u)
assert np.isclose(P_first_u, 0.0), f"Expected first min 0.0, got {P_first_u}"
```

The constructive maximum at k∥ = 0 for gerade and destructive minimum for ungerade directly reproduce the experimental observation: the gerade channel shows a maximum along k⊥ at k∥ = 0, while the ungerade channel shows a minimum there [s:013][s:014].

## 6. Verification & Where It Breaks
The experimental interference patterns were well reproduced by a theoretical model that coherently superimposed two atomic photoelectron distributions computed by solving the 3D TDSE in the single-active-electron approximation, with phase factors e^(±ik·R/2) and |R|/2 = 2.93 a.u. [s:015][s:028]. The agreement held for both circular and linear polarizations, confirming that two-center interference survives strong-field ionization despite tunnel-exit displacement and Coulomb distortion [s:006][s:017]. However, the fringe contrast was not perfect — the more complete theory attributes reduced contrast to interaction of the outgoing electron with the neighboring atom in the dimer [s:015]. A discrepancy was found between bond lengths extracted from interference fringe spacing and those from potential-curve mapping of ion momenta: the interference method gave ~2.8–3.25 Å, while high-resolution spectroscopy gives 3.337 ± 0.001 Å [s:022]. This mismatch likely arises because the strong laser field shifts the II(1/2)_g and I(1/2)_u potential curves (bond-hardening/softening), biasing the potential-mapping approach [s:021]. Additionally, momentum gating thresholds exclude parts of the ground-state distance distribution, further skewing the measured bond-length distribution [s:022].
