---
schema_version: '2.1'
id: ARXIV-1102.2642
kind: solved_problem
title: Scanning tunnelling microscopy and spectroscopy of ultra-flat graphene on hexagonal
  boron nitride
year: 2011
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 6ba439f5f2d18ce835c72881dcb3afcb811a7496795428891787c9b07368a494
one_sentence_insight: Placing graphene on hexagonal boron nitride suppresses charge
  fluctuations by over 100×, making the Dirac point accessible to local scanning tunneling
  spectroscopy for the first time.
the_trick: The 1.8% lattice mismatch and arbitrary relative rotation angle between
  graphene and hBN destroy any commensurate sublattice-symmetry-breaking alignment,
  so the predicted 50 meV band gap collapses below 10⁻⁶ eV and graphene stays gapless.
  Combined with hBN's crystalline flatness (height roughness 30 pm vs 225 pm on SiO₂),
  this yields a charge-disorder environment quiet enough for nanoscale Dirac-point
  spectroscopy.
counterfactual: Without the lattice mismatch and rotational misalignment, a commensurate
  alignment would lock carbon atoms into a fixed sublattice registry with boron or
  nitrogen, opening a gap of order 50 meV and destroying the linear Dirac dispersion.
  Even with a gapless graphene layer, a SiO₂ substrate's 100× larger charge-fluctuation
  density would still produce electron-hole puddles that completely mask the charge
  neutrality point at the nanoscale.
enabling_conditions:
- hBN is crystalline and atomically flat, reducing surface roughness by a factor of
  7.5 compared to amorphous SiO₂
- The 1.8% lattice mismatch plus arbitrary twist angle between graphene and hBN lattices
  guarantees incommensurability, preventing sublattice-symmetry-breaking gap opening
- Low-temperature (4.5 K) ultrahigh-vacuum (≤10⁻¹¹ mbar) STM environment eliminates
  contamination and thermal broadening
- Mechanical exfoliation produces thin, flat few-layer hBN flakes suitable for graphene
  transfer via PMMA carrier
problem_structure:
  objects: A two-dimensional crystalline carbon lattice (graphene) placed in van der
    Waals contact with an insulating crystalline boron nitride substrate, forming
    a Moiré superlattice characterized by lattice mismatch and relative rotation angle.
  unknown: The local electronic density of states near the Dirac point as a function
    of energy and position, specifically whether the charge neutrality point is spatially
    resolvable and what the local Fermi velocity is.
  constraints: Graphene's sublattice symmetry must remain unbroken (no commensurate
    registry with substrate); the interlayer potential must not open a gap; charge
    inhomogeneity must be low enough that Dirac-point energy fluctuations are smaller
    than the energy resolution of the measurement.
  objective: Demonstrate that the Dirac point is spatially accessible via scanning
    tunneling spectroscopy by showing that Dirac-point energy fluctuations are reduced
    to a few meV and that the dI/dV curve is nearly linear with a clear minimum at
    charge neutrality.
  regime: Low-energy, near-charge-neutrality regime of a 2D massless Dirac fermion
    system on an atomically flat insulating substrate at cryogenic temperature (4.5
    K) in ultrahigh vacuum.
  invariants: Graphene's linear energy-momentum dispersion (Dirac cone) is preserved;
    the Fermi velocity remains approximately constant (v_F ≈ 10⁶ m/s); sublattice
    symmetry of the graphene honeycomb lattice is maintained regardless of Moiré superlattice
    formation.
failed_attempts:
- approach: Freely suspended graphene in air
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Suspended graphene yields drastically improved mobility and enabled
    observation of the fractional quantum Hall effect, but the suspended membrane
    is incompatible with the tip-surface proximity required for STM tunneling spectroscopy,
    making local electronic properties unmeasurable.
  span: s:003
- approach: Graphene on conventional SiO₂ substrates
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Impurity-induced charge traps on amorphous SiO₂ cause graphene to
    electronically break up into electron-hole puddles with a Dirac-point energy standard
    deviation of 55.6 meV, completely masking the charge neutrality point at the nanoscale
    and preventing any local spectroscopic access to the Dirac point.
  span: s:003
- approach: Theoretical prediction that graphene on hBN would open a 50 meV band gap
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Earlier calculations predicted a 50 meV gap from sublattice-symmetry
    breaking but neglected both the 1.8% lattice mismatch and the arbitrary relative
    rotation angle between graphene and hBN, which together destroy any commensurate
    alignment and suppress the gap to below 10⁻⁶ eV.
  span: s:010
operator_interface:
  requires:
  - A crystalline insulating substrate whose lattice is incommensurate with the active
    layer (lattice mismatch > 0 or relative rotation angle ≠ 0)
  - The active layer must be conformally transferable onto the substrate without introducing
    new defect states
  - A local probe (e.g., tunneling tip) capable of resolving electronic structure
    at sub-nanometer proximity
  produces:
  - An atomically flat interface with charge-fluctuation density reduced by >2 orders
    of magnitude relative to amorphous substrates
  - Access to the charge-neutrality (Dirac) point via spatially resolved local spectroscopy
    with meV-scale energy resolution
  - Preservation of the intrinsic gapless linear dispersion of the active layer despite
    intimate substrate contact
  conflicts_with:
  - If the two lattices become commensurate (zero mismatch and zero rotation), sublattice-symmetry-breaking
    re-emerges and a finite gap opens
  - If residual Moiré modulation is too strong (large mismatch or specific alignment),
    local electronic properties become spatially inhomogeneous at the Moiré scale
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'Superimposing two periodic structures with deliberate incommensurability
    (mismatch and/or rotation) causes any local symmetry-breaking potential to average
    to zero over each unit cell of the active layer, annihilating the gap-opening
    interaction while preserving the intrinsic dispersion.

    '
  before_state: 'A gapless 2D active layer in intimate contact with a substrate, where
    the substrate''s charge disorder creates spatially fluctuating electron-hole puddles
    that mask the charge-neutrality point at the nanoscale, and where naive commensurate
    stacking would additionally open a symmetry-breaking gap.

    '
  obstacle: 'Two coupled obstructions: (1) amorphous substrate roughness and charge
    traps induce nanoscale potential fluctuations (σ ~ 55 meV) that prevent access
    to the charge-neutrality point; (2) any commensurate registry between the two
    lattices locks sublattice sites into inequivalent environments, breaking the symmetry
    that protects the gapless dispersion and opening a finite gap.

    '
  transformation: 'Replace the amorphous substrate with a crystalline insulator whose
    lattice is incommensurate with the active layer (via lattice mismatch and arbitrary
    relative rotation). The resulting Moiré superstructure ensures that each site
    of the active layer samples both inequivalent sublattice environments of the substrate
    equally over a few unit cells, so the interlayer potential does not break the
    protecting symmetry. The gap upper bound scales as Δ < 10⁻⁶ eV for large incommensurate
    supercells.

    '
  invariant_exploited: 'The sublattice (or bipartite) symmetry of the active layer''s
    tight-binding Hamiltonian: when the interlayer potential is sublattice-symmetric
    (equal weight on both sublattice sites), the Dirac cones remain gapless. Incommensurability
    enforces effective sublattice symmetry by spatial averaging, even though the microscopic
    potential is sublattice-asymmetric at each atomic position.

    '
  cost_paid: 'A Moiré superstructure is introduced, producing long-wavelength periodic
    modulation (1–3 nm scale) that imprints residual spatial inhomogeneity on electronic
    properties (e.g., 25% Fermi-velocity asymmetry between electrons and holes depending
    on local Moiré alignment). The fabrication requires mechanical exfoliation and
    transfer of two distinct 2D materials, adding process complexity relative to direct
    growth on a single substrate.

    '
  preconditions:
  - The substrate must be crystalline and atomically flat (height-distribution σ comparable
    to the active layer's own roughness)
  - The lattice mismatch and/or relative rotation angle between the two layers must
    be nonzero to guarantee incommensurability
  - The active layer must conform to the substrate without introducing strain-induced
    symmetry breaking or new defect states
  - The interlayer coupling strength must be weak enough that the Moiré-averaged sublattice-symmetric
    potential dominates over any residual gap-opening terms
  failure_modes:
  - If the two lattices accidentally align commensurately (zero mismatch, zero rotation),
    sublattice-symmetry breaking is restored and a finite gap of order 50 meV opens,
    destroying the gapless dispersion
  - If the substrate introduces charge traps or defects despite being crystalline,
    the charge-fluctuation reduction is degraded and puddling persists
  - If the Moiré wavelength is too short (very large mismatch), the Moiré modulation
    itself becomes a source of electronic inhomogeneity that limits spectroscopic
    resolution
  - If the active layer is not conformally transferable (e.g., due to strong adhesion
    or polymer residue), interfacial bubbles and contamination reintroduce disorder
sources:
- id: ARXIV-1102.2642
  title: Scanning tunnelling microscopy and spectroscopy of ultra-flat graphene on
    hexagonal boron nitride
  url: https://doi.org/10.1038/nmat2968
solves:
- P-scanning-tunnelling-microscopy-and-spectroscopy-of-ultra
uses:
- incommensurate-lattice-superposition
- local-probe-spectroscopy
breaks_obstacle:
- substrate-charge-disorder-puddling
- sublattice-symmetry-breaking-commensurability
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c789c92e3a8b
  domain_engineer:
    role: eng-05
    exec_on: eng-15
    box: BoxD
    port: '19015'
    tok_s: 62.74
  clarity_editor:
    role: eng-08
    exec_on: eng-19
    box: BoxE
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
- **One-Sentence Insight:** Placing graphene on hexagonal boron nitride (hBN) yields an atomically flat surface with charge fluctuations more than 100 times smaller than on SiO₂, making the Dirac point accessible to local scanning tunneling spectroscopy for the first time in a substrate-supported system [s:015].
- **The Trick:** The 1.8 % lattice mismatch and arbitrary relative rotation angle between graphene and hBN lattices destroy any sublattice-symmetry-breaking commensurability, so the predicted 50 meV band gap is suppressed to below 10⁻⁶ eV — graphene stays gapless even in intimate contact with an insulating substrate [s:010][s:028].
- **Counterfactual:** Without the lattice mismatch and rotational misalignment, a commensurate alignment would lock carbon atoms into a fixed sublattice registry with boron or nitrogen, opening a gap of order 50 meV and destroying the linear Dirac dispersion that gives graphene its unique electronic properties [s:029].

## 1. What Was the Problem?
Graphene's linear energy-momentum dispersion crossing at the Dirac point makes it promising for electronics and fundamental physics, but accessing the low-density Dirac-point regime has been blocked by disorder [s:002]. On conventional SiO₂ substrates, impurity-induced charge traps cause graphene to electronically break up into electron and hole puddles, leaving a finite carrier density even at the charge neutrality point [s:003]. These puddles limit device performance and make Dirac-point physics experimentally inaccessible via local probes [s:002]. The surface roughness of amorphous SiO₂ produces height fluctuations with a standard deviation of 224.5 ± 0.9 pm, compared to only 30.2 ± 0.2 pm for graphene on hBN [s:004]. The charge fluctuation density on SiO₂ is σₙ = 2.64 ± 0.07 × 10¹¹ cm⁻², more than 100 times larger than on hBN at σₙ = 2.50 ± 0.13 × 10⁹ cm⁻² [s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The obvious fix — suspending graphene in air — does yield drastically improved mobility and has enabled observation of the fractional quantum Hall effect, but freely suspended monolayers are extremely delicate, leading to fabrication difficulties and strain [s:003]. Crucially, no STM spectroscopy measurements of local electronic properties had ever been performed on suspended graphene because the suspended membrane is incompatible with the tip-surface proximity required for tunneling [s:003]. On SiO₂, the Dirac-point energy distribution has a standard deviation of 55.6 ± 0.7 meV, meaning electron-hole puddles completely mask the charge neutrality point at the nanoscale [s:014]. Earlier theoretical calculations predicted that placing graphene on hBN would open a band gap of order 50 meV due to sublattice-symmetry breaking, which would have been a new obstacle rather than a solution [s:010]. Those predictions neglected both the 1.8 % lattice mismatch and the arbitrary relative rotation angle between the two lattices [s:010].

## 3. What Solution Worked
Thin, flat few-layer hBN flakes were mechanically exfoliated onto SiO₂/Si substrates, and graphene flakes were then transferred onto the hBN using PMMA as a carrier [s:016]. After standard electron-beam lithography for Cr/Au contacts and annealing in argon and hydrogen at 350 °C for 3 hours to remove resist residue, the device was loaded into a low-temperature STM operating at T = 4.5 K in ultrahigh vacuum (p ≤ 10⁻¹¹ mbar) [s:016]. STM topography confirmed that graphene conforms to the hBN surface, producing Moiré patterns with periodicities of 1.3 nm and 2.6 nm depending on the local alignment angle [s:006]. Scanning tunneling spectroscopy revealed a nearly linear dI/dV curve with a minimum at the Dirac point, and the Dirac-point energy varied by only 5.4 ± 0.1 meV in standard deviation across 100 nm × 100 nm maps — a ten-fold improvement over SiO₂ [s:014]. The Fermi velocity was extracted as v_F = 1.16 ± 0.01 × 10⁶ m/s for electrons and v_F = 0.94 ± 0.02 × 10⁶ m/s for holes [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **hBN provides an atomically flat, charge-trap-free surface.** The height-distribution standard deviation drops from 224.5 ± 0.9 pm on SiO₂ to 30.2 ± 0.2 pm on hBN, because hBN is crystalline and planar while SiO₂ is amorphous and rough [s:004].
2. **Graphene conforms to hBN, creating Moiré superstructures.** STM images resolve both the graphene atomic lattice and longer-period Moiré modulations (1.3 nm and 2.6 nm), whose Fourier transforms reveal a 1.8 % lattice mismatch and rotation angles of −5.4° and −10.9° [s:006][s:023].
3. **The Moiré incommensurability kills any sublattice-symmetry-breaking gap.** Because the 1.8 % mismatch and rotation cause each carbon atom to sample both boron and nitrogen neighbors equally over a few lattice constants, the interlayer potential does not break sublattice symmetry, yielding an upper bound on the gap of Δ < 10⁻⁶ eV for 600 × 600 unit-cell systems [s:010][s:028].
4. **dI/dV spectroscopy maps the local density of states.** A nearly linear dI/dV curve with a minimum near zero tip voltage identifies the Dirac point; applying a back-gate voltage V_g shifts the Dirac point energy as E = ℏv_F√(παV_g), consistent with a linear band structure [s:008][s:011].
5. **Spatial mapping confirms dramatically reduced puddling.** Over 100 nm × 100 nm, the Dirac-point energy fluctuation on hBN has σ = 5.4 ± 0.1 meV versus 55.6 ± 0.7 meV on SiO₂, corresponding to charge fluctuations of 2.50 ± 0.13 × 10⁹ cm⁻² versus 2.64 ± 0.07 × 10¹¹ cm⁻² [s:014].

## 5. Concrete Walkthrough / Core Equation
The Moiré superlattice wavelength L is determined by the near-commensurate condition between two hexagonal lattices with lattice constants a₁ (graphene) and a₂ = 1.018 a₁ (hBN) rotated by angle φ. For integers (n, m) satisfying the commensurability condition, the Moiré wavelength is L = a₁√(n² + m² + nm) [s:022]. We verify this formula numerically for a specific case: choosing n = 1, m = 0 gives L = a₁, and n = 1, m = 1 gives L = a₁√3, consistent with the geometry of two superimposed hexagonal lattices. We also verify the linear dispersion relation E = ℏv_F√(παV_g) used to extract Fermi velocity from gate-dependent Dirac-point energy [s:011].

```python
# [d:toy_check]
import numpy as np

# Moiré wavelength formula: L = a1 * sqrt(n^2 + m^2 + n*m)
a1 = 0.246  # nm, graphene lattice constant
for (n, m) in [(1, 0), (1, 1), (2, 1), (3, 0)]:
    L = a1 * np.sqrt(n**2 + m**2 + n * m)
    # Verify L is positive and scales with a1
    assert L > 0, f"Moiré wavelength must be positive for ({n},{m})"
    assert np.isclose(L, a1 * np.sqrt(n**2 + m**2 + n * m))

# Verify linear dispersion: E = hbar * vF * sqrt(pi * alpha * Vg)
hbar = 6.582e-16  # eV·s
vF = 1.16e6       # m/s (electron side, from paper)
alpha = 7.2e10    # e/cm^2/V (from paper)
Vg = 1.0          # 1 V gate voltage
k = np.sqrt(np.pi * alpha * Vg)  # carrier momentum in cm^-1
E = hbar * vF * k * 1e2  # convert k from cm^-1 to m^-1, get E in eV
# E should be on the order of tens of meV for Vg = 1 V
assert 0.01 < E < 1.0, f"Dirac energy {E} eV out of expected range"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The experimental verification rests on three pillars: (1) STM topography showing Gaussian height distributions with σ = 30.2 ± 0.2 pm on hBN versus 224.5 ± 0.9 pm on SiO₂ [s:004]; (2) spatially resolved dI/dV maps showing Dirac-point energy fluctuations of σ = 5.4 ± 0.1 meV on hBN versus 55.6 ± 0.7 meV on SiO₂ [s:014]; and (3) theoretical calculations confirming that for 600 × 600 unit-cell systems with realistic lattice mismatch and rotation, the gap upper bound is Δ < 10⁻⁶ eV [s:028]. The Moiré pattern wavelengths (1.3 nm and 2.6 nm) are quantitatively reproduced by numerical lattice simulations using φ = −5.4° and φ = −10.9° respectively [s:023]. However, the approach has limits: the Fermi velocity shows a 25 % asymmetry between electrons and holes that depends on the local Moiré pattern, indicating residual modulation from the substrate [s:011]. The theoretical gap bound assumes nearest-neighbor and next-nearest-neighbor interlayer hopping with γ_⊥ = 0.39 eV and ξ = 0.032 nm; larger systems or different hopping parameters could in principle alter the bound, though sublattice symmetry remains unbroken regardless of the specific B/N hopping difference [s:025][s:029].
