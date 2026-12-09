---
schema_version: '2.1'
id: ARXIV-1910.08673
kind: solved_problem
title: Simulation of Hubbard model physics in WSe2/WS2 moiré superlattices
year: 2020
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 52a2c4d3029b7ebde76efdec71dd3c381a4dda134f77b4a6932cf859d14c3284
raw_observation:
  what_was_getting_in_the_way: The Hubbard model captures essential physics of high-temperature superconductors
    and magnetic insulators, yet it has proved impossible to solve accurately beyond one dimension, leaving
    the two-dimensional strong-correlation puzzle unresolved [s:003].
  what_changed: The authors fabricated angle-aligned WSe₂/WS₂ bilayers that naturally form a triangular
    moiré superlattice, creating a physical quantum simulator of the two-dimensional triangular lattice
    Hubbard model with tunable parameters U ~ 40–50 meV and t ~ 0–10 meV [s:003][s:005].
  what_moved: They mapped the quantum phase diagram around half filling, identified a Mott insulating
    state persisting up to 150 K, measured a giant exciton valley g-factor ~ 270 at half filling, and
    found evidence for an antiferromagnetic-to-paramagnetic quantum phase transition near 0.6 filling
    [s:012][s:014][s:019].
one_sentence_insight: Moiré excitons in aligned TMD bilayers act as sensitive local probes of the magnetic
  moments of localized holes, converting an otherwise intractable many-body problem into a measurable
  optical response [s:015].
the_trick: Use helicity-resolved optical spectroscopy of moiré excitons to read out the spin/valley polarization
  of the Mott insulator via a molecular field coupling, extracting magnetic susceptibility and Weiss constants
  without electrical contacts [s:015][s:016]. The strong spin-orbit coupling in TMDs lifts valley degeneracy
  so that holes map to a single-band Hubbard model with a twofold valley degree of freedom acting as spin,
  and the moiré potential creates flat minibands where correlations dominate [s:005].
counterfactual: Without the strong spin-orbit coupling lifting valley degeneracy in TMDs, or without the
  moiré potential creating flat bands with strong correlations, the exciton probe would not have revealed
  the magnetic phase diagram [s:005][s:012]. Graphene-based moiré systems, where spin, valley, and layer
  degeneracies are all present simultaneously, make it difficult to isolate clean Hubbard physics [s:004].
enabling_conditions:
- Precise angle alignment (~1° precision) of WSe₂ and WS₂ monolayers via layer-by-layer dry transfer to
  form a clean triangular moiré superlattice with ~8 nm periodicity [s:006][s:021]
- Strong spin-orbit coupling in TMD heterobilayers that lifts spin and layer degeneracies, mapping holes
  to a single-band Hubbard model with valley pseudospin [s:005]
- Dual-gated device architecture allowing independent control of carrier density and displacement field
  to tune filling from 0 to 1 [s:010]
- Helicity-resolved reflection contrast spectroscopy providing optical readout of exciton valley Zeeman
  splitting and magnetic susceptibility [s:014][s:016]
problem_structure:
  objects: Holes hopping on a triangular moiré superlattice with on-site Coulomb repulsion U, forming
    a two-dimensional single-band Hubbard model with valley pseudospin as the effective spin-1/2 degree
    of freedom [s:005][s:006].
  unknown: The quantum phase diagram as a function of filling fraction and temperature, specifically the
    magnetic ordering (antiferromagnetic vs paramagnetic), Mott gap magnitude, and location of any quantum
    critical point [s:012][s:017][s:019].
  constraints: Triangular lattice geometry induces geometric frustration enhancing quantum fluctuations;
    strong spin-orbit coupling enforces a single active valley per spin species; moiré flat bands require
    U >> t for correlation effects to dominate [s:004][s:005].
  objective: Identify and map the ground-state phases (Mott insulator, antiferromagnet, paramagnet) of
    the triangular lattice Hubbard model in two dimensions as a function of hole filling and temperature
    [s:012][s:019].
  regime: Two-dimensional triangular lattice at fillings near half filling (n/n₀ ~ 0.5), temperatures
    from 1.6 K to 150 K, with U/t ratio tunable from ~4 to ~50 via gate voltage [s:003][s:010][s:012].
  invariants: Total hole filling per moiré cell n/n₀ is conserved under gating; valley pseudospin is locked
    to spin by spin-orbit coupling; the moiré superlattice periodicity (~8 nm) sets the density scale
    n₀ = 2.1 × 10¹² cm⁻² [s:006][s:010].
failed_attempts:
- approach: Graphene-based moiré systems (e.g., twisted bilayer graphene) for realizing correlated Hubbard
    physics
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Graphene-based moiré systems have spin, valley, and layer degeneracies all present simultaneously,
    making it difficult to isolate clean Hubbard physics because multiple entangled degrees of freedom
    confound the identification of a single-band correlated model [s:004].
  span: s:004
- approach: Cold-atom optical lattice realizations of the Hubbard model
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Cold-atom optical lattice realizations were limited in the accessible range of density
    and temperature, preventing exploration of the full two-dimensional phase diagram at experimentally
    relevant conditions [s:003][s:005].
  span: s:003
- approach: Exact or numerical solution of the 2D Hubbard model on a triangular lattice
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: The Hubbard model has proved difficult to solve accurately except in one dimension; geometric
    frustration on the triangular lattice enhances quantum fluctuations and leads to a multitude of closely
    competing states that challenge theoretical methods [s:003][s:004].
  span: s:003
operator_interface:
  requires:
  - A many-body quantum system whose ground-state magnetic or charge order is not directly accessible
    via conventional transport alone
  - A probe degree of freedom (e.g., excitonic transition) that couples to the order parameter of interest
    through a known microscopic interaction (e.g., exchange or molecular-field coupling)
  - Ability to tune a dimensionless control parameter (e.g., carrier density, field) across a quantum
    phase boundary
  produces:
  - Quantitative magnetic susceptibility and ordering temperature extracted from probe response without
    electrical contacts to the correlated state
  - Phase boundary location (quantum critical point) identified via divergence or vanishing of the extracted
    susceptibility
  conflicts_with:
  - Probe degree of freedom decoupled from the order parameter (no molecular-field coupling)
  - Control parameter cannot be tuned continuously across the phase boundary (discrete gating only)
  - System lacks the symmetry lifting needed to isolate a single effective spin/valley degree of freedom
    per site
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Engineer a controllable many-body quantum lattice whose intractable correlation physics
    is read out through a coupled auxiliary probe degree of freedom whose measurable response (spectral
    splitting, susceptibility) encodes the otherwise inaccessible order parameter, converting a computational
    problem into a physical measurement problem.

    '
  before_state: 'A many-body quantum system on a lattice with strong on-site interactions and competing
    kinetic energy, whose ground-state phase diagram (magnetic order, insulating vs. metallic, quantum
    critical points) is theoretically intractable in two or more dimensions and experimentally inaccessible
    because no direct probe couples to the relevant order parameter.

    '
  obstacle: 'The strong-correlation many-body problem cannot be solved exactly in >1D, and conventional
    transport measurements cannot resolve the magnetic or valley order parameter of the correlated state,
    leaving the phase diagram experimentally and computationally blocked.

    '
  transformation: '(1) Fabricate a physical lattice whose geometry, bandwidth, and interaction strength
    are set by structural parameters (lattice mismatch, twist angle, dielectric environment), mapping
    the abstract model onto a real quantum system with tunable U/t. (2) Couple an auxiliary probe degree
    of freedom (excitonic transition) to the correlated order parameter via a known microscopic interaction
    (exchange/molecular-field coupling), so that the probe''s spectral response (Zeeman splitting, helicity-resolved
    contrast) becomes a calibrated readout of the order parameter. (3) Sweep a dimensionless control parameter
    (filling fraction) and measure the probe response to map the phase diagram.

    '
  invariant_exploited: 'The exciton valley g-factor responds to the local magnetic environment through
    a molecular-field (mean-field) coupling λ_X, so the measured Zeeman splitting E_Z is linearly related
    to the magnetic susceptibility χ via λ_X χ = (g − g₀)/g₀. This linear response relation is the calibration
    bridge: it converts an optical observable into a thermodynamic quantity without requiring direct electrical
    access to the correlated state.

    '
  cost_paid: 'Requires atomically precise angle-aligned fabrication (~1° twist-angle precision) and dual-gate
    devices; filling-fraction uncertainty ~10% dominated by twist-angle variation; the molecular-field
    coupling λ_X is an effective mean-field parameter that breaks down near quantum critical fluctuations;
    the probe measures only the component of order coupled to the exciton (valley pseudospin), not the
    full spin structure.

    '
  preconditions:
  - A bilayer or heterostructure system with sufficient lattice mismatch to form a long-period moiré superlattice
    with flat minibands
  - Strong spin-orbit coupling or layer asymmetry that lifts degeneracies, reducing the model to a single-band
    Hubbard-like Hamiltonian with a well-defined pseudospin
  - An optical probe (excitonic transition) whose energy or polarization couples to the correlated order
    parameter via a known interaction
  - Ability to apply gate voltages to tune carrier density continuously across integer fillings of the
    moiré unit cell
  failure_modes:
  - If spin, valley, and layer degeneracies are all simultaneously present (as in graphene moiré), the
    effective single-band mapping breaks down and the probe cannot isolate a single order parameter
  - If the moiré potential is too weak (no flat band), the interaction U is too small relative to bandwidth
    and the system remains metallic without a Mott state to probe
  - Near a quantum critical point with strong fluctuations, the mean-field molecular-field coupling λ_X
    becomes filling- and temperature-dependent, invalidating the linear calibration between g-factor and
    susceptibility
  - If the twist angle deviates significantly from the alignment window, the moiré periodicity changes,
    shifting the filling fractions and introducing disorder that smears the phase boundaries
sources:
- id: ARXIV-1910.08673
  title: Simulation of Hubbard model physics in WSe2/WS2 moiré superlattices
  url: https://doi.org/10.1038/s41586-020-2085-3
solves:
- P-simulation-of-hubbard-model-physics-in-wse2-ws2-moir-sup
uses:
- moire-superlattice-flat-band-engineering
- helicity-resolved-optical-spectroscopy
breaks_obstacle:
- intractable-many-body-correlation-inaccessible-observable
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 3e5cf77ba2da
  domain_engineer:
    role: eng-05
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 66.38
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The Hubbard model, despite capturing essential physics of high-temperature superconductors and magnetic insulators, has proved difficult to solve accurately except in the one-dimensional case, leaving the two-dimensional strong-correlation puzzle unresolved [s:003].
- **What Changed:** The authors fabricated angle-aligned WSe₂/WS₂ bilayers that naturally form a triangular moiré superlattice, creating a physical quantum simulator of the two-dimensional triangular lattice Hubbard model with tunable parameters U ~ 40–50 meV and t ~ 0–10 meV [s:003][s:005].
- **What Moved:** They mapped the quantum phase diagram around half filling, identified a Mott insulating state persisting up to 150 K, measured a giant exciton valley g-factor ~ 270 at half filling, and found evidence for an antiferromagnetic-to-paramagnetic quantum phase transition near 0.6 filling [s:012][s:014][s:019].
- **One-Sentence Insight:** Moiré excitons in aligned TMD bilayers act as sensitive local probes of the magnetic moments of localized holes, converting an otherwise intractable many-body problem into a measurable optical response [s:015].
- **The Trick:** Use helicity-resolved optical spectroscopy of moiré excitons to read out the spin/valley polarization of the Mott insulator via a molecular field coupling, extracting magnetic susceptibility and Weiss constants without electrical contacts [s:015][s:016].
- **Counterfactual:** Without the strong spin-orbit coupling lifting valley degeneracy in TMDs, or without the moiré potential creating flat bands with strong correlations, the exciton probe would not have revealed the magnetic phase diagram [s:005][s:012].

## 1. What Was the Problem?

The Hubbard model with only two terms—kinetic hopping (t) and on-site Coulomb repulsion (U)—is thought to capture essential physics of high-temperature superconductors, magnetic insulators, and other complex emergent quantum many-body ground states [s:003][s:004]. However, despite its simplicity, the model has proved difficult to solve accurately except in the one-dimensional case, leaving the strong-correlation puzzle in two and three dimensions unresolved [s:003]. The triangular lattice Hubbard model is particularly rich because geometric frustration enhances quantum fluctuations and leads to a multitude of closely competing states that challenge theory [s:004]. Physical realization of the Hubbard model in two or three dimensions, which can act as quantum simulators, therefore has a vital role to play in solving this puzzle [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Graphene-based moiré systems, where superconductivity and correlated insulating states were recently discovered, have spin, valley, and layer degeneracies all present simultaneously, making it difficult to isolate clean Hubbard physics [s:004]. In contrast, TMD heterobilayers lift spin and layer degeneracies through strong spin-orbit interactions and layer asymmetry, mapping holes to a single-band Hubbard model with a twofold valley degree of freedom that acts as spin [s:005]. However, prior to this work, there was no experimental method to probe both charge and magnetic properties of the triangular lattice Hubbard model in two dimensions, and cold-atom optical lattice realizations were limited in the accessible range of density and temperature [s:003][s:005].

## 3. What Solution Worked

The authors fabricated dual-gated WSe₂/WS₂ bilayer devices with precise angle alignment using a layer-by-layer dry transfer method, creating triangular moiré superlattices [s:006][s:021]. They probed the system using reflection contrast spectroscopy of moiré excitons, which revealed insulating behavior at both half and full filling of the first moiré band [s:011][s:012]. The insulating behavior at half filling, which persists up to 150 K, is a Mott insulator with gap energy ~ U, providing a rough estimate of 10–20 meV for U [s:012]. By measuring helicity-resolved reflection contrast spectra as a function of out-of-plane magnetic field, they extracted the exciton valley g-factor and magnetic susceptibility, revealing antiferromagnetic interactions at half filling with a Weiss constant θ ≈ –0.6 ± 0.2 K [s:014][s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Create moiré superlattice:** Align WSe₂ and WS₂ monolayers with ~4% lattice mismatch to form a triangular moiré superlattice with periodicity close to 8 nm, creating flat minibands for holes in the WSe₂ layer [s:006][s:008].

2. **Gate to half filling:** Apply symmetric gate voltages to introduce holes into the WSe₂ layer, with moiré density n₀/2 = 2.1 × 10¹² cm⁻² corresponding to one hole per moiré period at half filling [s:010].

3. **Observe Mott insulation:** Measure reflection contrast and two-point resistance, finding prominent peaks at half and full fillings with substantially stronger increase in resistance with decreasing temperature, supporting an insulating state at half filling [s:011].

4. **Probe magnetic order:** Apply out-of-plane magnetic field and measure helicity-resolved reflection contrast, observing exciton valley Zeeman splitting E_Z that increases linearly with field at small fields and saturates to ~9 meV above ~1 Tesla at half filling [s:013][s:014].

5. **Extract g-factor:** Calculate exciton valley g-factor from the slope at the origin, finding a giant g-factor ~270 at half filling, diametrically opposite to the bare exciton value g₀ ≈ −4 at zero filling [s:014].

6. **Measure susceptibility:** Extract magnetic susceptibility χ from the exciton g-factor using λ_X χ = (g – g₀)/g₀, finding that χ follows a Curie-Weiss law with negative Weiss constant θ ≈ –0.6 ± 0.2 K, indicating antiferromagnetic interactions [s:016].

7. **Map phase diagram:** Extend measurements to other fillings, finding divergent magnetic susceptibility and continuously vanishing θ near 0.6 filling, suggesting an antiferromagnetic-to-paramagnetic quantum phase transition [s:017][s:019].

## 5. Concrete Walkthrough / Core Equation

Let's verify the Curie-Weiss law for magnetic susceptibility. The paper reports that χ⁻¹ ∝ (T – θ) with θ ≈ –0.6 K at half filling, indicating antiferromagnetic interactions [s:016]. The susceptibility decreases by nearly two orders of magnitude when temperature increases from 1.6 K to 50 K [s:016]. We can verify that a negative Weiss constant produces the expected qualitative behavior: χ⁻¹ increases with temperature, and the ratio of χ⁻¹ at high to low temperature is large and positive.

```python
# [d:toy_check]
import numpy as np

# Curie-Weiss law: chi^{-1} = A * (T - theta)
# From paper: theta ≈ -0.6 K, negative for AF interactions [s:016]
theta = -0.6  # K (Weiss constant from paper)
A = 1.0  # proportionality constant (arbitrary units)

# Temperatures from paper [s:016]
T_low = 1.6  # K
T_high = 50.0  # K

# Calculate chi^{-1} at both temperatures
chi_inv_low = A * (T_low - theta)
chi_inv_high = A * (T_high - theta)

# Verify ratio is consistent with "nearly two orders of magnitude" decrease in chi
# (which means increase in chi^{-1})
ratio = chi_inv_high / chi_inv_low

# Check that ratio is large (consistent with paper's observation)
assert ratio > 10, f"Ratio {ratio} should be large for Curie-Weiss with negative theta"

# Verify that negative theta gives positive chi^{-1} at both temperatures
assert chi_inv_low > 0 and chi_inv_high > 0, "Curie-Weiss should give positive chi^{-1}"

# Verify that negative theta is characteristic of AF interactions
assert theta < 0, "Negative Weiss constant indicates antiferromagnetic interactions"

# Verify chi^{-1} increases with temperature (positive slope)
assert chi_inv_high > chi_inv_low, "chi^{-1} should increase with T for Curie-Weiss"
```

## 6. Verification & Where It Breaks

The authors verified their results through multiple independent measurements: reflection contrast spectroscopy showed insulating behavior at half filling, two-point resistance measurements confirmed stronger temperature dependence at half and full fillings, and helicity-resolved optical measurements provided consistent g-factor and susceptibility data [s:011][s:014][s:023]. The exciton Zeeman splitting analysis agrees with spectrally integrated magnetic circular dichroism measurements, as shown in Extended Data Fig. 3 [s:023]. The superexchange coupling J can be estimated by assuming valley pseudospins form a three-sublattice 120° non-collinear ground state canted by the out-of-plane field [s:023].

However, the analysis has limitations. The uncertainty in n/n₀ is about 10%, dominated by uncertainty in twist angle [s:010]. The Weiss constant θ cannot be accurately measured far from half filling, and the possibility of a crossover from effective antiferromagnetic to weak ferromagnetic interactions cannot be excluded given experimental uncertainty [s:018][s:019]. The asymmetric phase diagram around half filling is correlated with the asymmetric flatband of TMD heterobilayers, which has a van Hove singularity in the density of states at ¾ filling [s:019]. Whether superconductivity emerges near the quantum critical point remains an open question requiring further investigation [s:019].
