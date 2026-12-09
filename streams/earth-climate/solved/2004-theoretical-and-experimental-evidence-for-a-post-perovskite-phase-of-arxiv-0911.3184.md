---
schema_version: '2.1'
id: ARXIV-0911.3184
kind: solved_problem
title: Theoretical and experimental evidence for a post-perovskite phase of MgSiO3 in Earth's D″ layer
year: 2004
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 280a250b20173f5a5c112b7bf0847dab379959d0de16f4ff05d8f9e553113d07
one_sentence_insight: MgSiO₃ perovskite transforms into a layered post-perovskite structure at D″ pressures,
  explaining seismic anisotropy and velocity jumps at Earth's core–mantle boundary.
the_trick: Ab initio enthalpy comparisons between perovskite and a known CaIrO₃-type layered structure
  predicted the transition pressure and Clapeyron slope, giving experimentalists a precise pressure–temperature
  target. Guided by these predictions, laser-heated diamond-anvil experiments at ~118 GPa produced the
  post-perovskite phase whose diffraction pattern matched the computed Cmcm lattice, closing the theory–experiment
  loop before anyone had observed the phase.
counterfactual: Without the predicted Clapeyron slope of ~9.5–9.9 MPa/K and transition pressure, experimentalists
  would have had no specific P–T window to aim their diamond-anvil cells at, making blind searches impractical.
  The seismological evidence for a discontinuity at D″ would have remained unexplained by any known mineral
  phase.
enabling_conditions:
- A candidate crystal structure (CaIrO₃-type, space group Cmcm) already known from other compounds but
  never considered for MgSiO₃ in the lower mantle
- Ab initio total-energy codes (LDA and GGA) capable of computing enthalpy differences between two competing
  structures at extreme pressures
- Density-functional perturbation theory to compute phonon-driven entropy differences and hence the Clapeyron
  slope
- High-pressure laser-heating diamond-anvil cell technology combined with synchrotron angle-dispersive
  X-ray diffraction (SPring-8 BL10XU)
- Elastic constants computable from stress–strain relations at 120 GPa to predict seismic wave velocities
  for both phases
problem_structure:
  objects: Two crystalline phases of MgSiO₃ — orthorhombic perovskite (Pnma) and layered CaIrO₃-type post-perovskite
    (Cmcm) — characterized by enthalpy, elastic constants, acoustic velocities, and unit-cell geometry
    at lower-mantle pressures (80–130 GPa) and temperatures (2000–4000 K).
  unknown: Whether a thermodynamically stable phase transition exists within the D″ layer, its transition
    pressure, its Clapeyron slope (dP/dT), and the resulting seismic velocity discontinuities and anisotropy
    it would produce.
  constraints: The transition must be consistent with seismologically observed shear-wave discontinuity
    (~1% jump), Clapeyron slope (6–10 MPa/K), strong v_SH > v_SV anisotropy (~1%), and anticorrelation
    between v_S and v_φ anomalies. The candidate structure must be a known polymorph type, not an entirely
    new structure class.
  objective: Identify a phase transition at D″ conditions that simultaneously explains all observed seismic
    signatures — shear-wave discontinuity, anisotropy, and velocity anticorrelation — and confirm it experimentally.
  regime: Earth's lowermost mantle (D″ layer, 2740–2890 km depth), corresponding to pressures of ~80–130
    GPa and temperatures of ~2000–4000 K, a regime inaccessible to conventional laboratory experiments
    before diamond-anvil cell and synchrotron techniques matured.
  invariants: MgSiO₃ stoichiometry (5 atoms per formula unit) is conserved across the transition; the
    transition involves no change in coordination number of the cation, only a rearrangement from corner-sharing
    to edge-sharing SiO₆ octahedra into layered sheets parallel to (010).
failed_attempts:
- approach: Assume MgSiO₃ perovskite remains stable throughout the entire lower mantle with no phase transition
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The dominant assumption that perovskite is stable all the way to the core–mantle boundary
    could not account for the observed shear-wave discontinuity, strong seismic anisotropy (v_SH > v_SV
    by ~1%), or the anticorrelation between v_S and v_φ anomalies at D″ depths [s:003][s:004][s:006].
  span: s:003
- approach: Propose decomposition of MgSiO₃ perovskite into simple oxides (MgO + SiO₂) at D″ conditions
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Most researchers found that perovskite was thermodynamically more stable than the oxide
    assemblage, so decomposition could not explain the seismic observations and was ruled out [s:003].
  span: s:003
- approach: Attempt blind high-pressure experimental searches for new phases without theoretical guidance
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Without a predicted transition pressure and Clapeyron slope, experimentalists had no
    specific pressure–temperature target for their diamond-anvil cells and laser-heating setups, making
    blind searches across the relevant P–T space impractical [s:005].
  span: s:005
operator_interface:
  requires:
  - A known or hypothesized candidate crystal structure (or structural archetype) for the high-pressure
    phase, even if never previously considered for the target composition
  - A first-principles total-energy method (LDA or GGA) capable of computing enthalpy differences between
    two candidate phases at arbitrary pressure
  - Seismological or observational evidence of a discontinuity or anomaly that demands explanation but
    lacks a known mechanism
  - Access to a high-pressure synthesis and diffraction apparatus (e.g., diamond-anvil cell + laser heating
    + synchrotron XRD) for targeted verification
  produces:
  - A predicted transition pressure and Clapeyron slope (dP/dT) defining a specific P–T target window
    for experimental synthesis
  - Predicted elastic constants and acoustic velocities for both phases, enabling direct comparison with
    observed seismic velocity contrasts and anisotropy
  - A confirmed or refuted identification of a new stable phase at extreme conditions, closing the theory–experiment
    loop
  conflicts_with:
  - When impurity or multi-component effects (e.g., Fe, Al substitution) significantly shift phase boundaries
    beyond the accuracy of the chosen exchange-correlation functional, the predicted P–T window may be
    unreliable
  - When the candidate structural archetype has no known analogue in any compound, the enthalpy comparison
    may be too uncertain to yield a meaningful transition pressure
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A candidate structural archetype from a distant domain is imported as the postulated
    ground state for a target system at extreme conditions; first-principles enthalpy comparison and perturbation-theory
    Clapeyron slope computation reduce an open-ended observational anomaly to a specific, testable P–T
    target window, which is then confirmed by a targeted experiment.

    '
  before_state: 'A system (e.g., a mineral assemblage) is assumed stable in a single known phase across
    a wide parameter range, yet observational data (seismic velocities, discontinuities, anisotropy) exhibit
    anomalies that no known phase transition can explain. No candidate alternative phase has been considered,
    so experimental searches lack a target pressure–temperature window.

    '
  obstacle: 'The hypothesis space of possible high-pressure phases is effectively unbounded, and blind
    experimental searches are infeasible without a predicted transition pressure and thermodynamic slope.
    The absence of any known phase transition at the relevant conditions stalls both theoretical and experimental
    progress simultaneously.

    '
  transformation: '(1) Import a structural archetype known in a chemically distant but isostructural family
    as the candidate for the target composition. (2) Compute the enthalpy difference between the known
    phase and the candidate using first-principles total-energy methods at a grid of pressures, identifying
    the crossing pressure. (3) Compute the Clapeyron slope via density-functional perturbation theory
    (or a thermodynamic approximation) to map the phase boundary in P–T space. (4) Compute elastic constants
    of both phases to predict observable contrasts. (5) Use the predicted P–T window and lattice parameters
    to design a targeted high-pressure experiment whose diffraction pattern can confirm or refute the
    prediction.

    '
  invariant_exploited: 'Thermodynamic stability ordering by enthalpy at fixed pressure: the phase with
    lower enthalpy is the stable phase. The Clapeyron relation dP/dT = ΔV/ΔS links volume change and entropy
    change, allowing the phase boundary slope to be computed from first principles without empirical calibration.
    The structural archetype transfer exploits the fact that crystal-structure topology can be composition-independent
    across a family of compounds.

    '
  cost_paid: 'Exchange-correlation functional dependence: LDA and GGA predict transition pressures differing
    by ~15 GPa (83.7 vs 98.7 GPa), introducing systematic uncertainty. The simple Clapeyron formula (yielding
    ~8 MPa/K) differs from the full perturbation-theory result (~9.6–9.9 MPa/K), requiring cross-validation.
    Impurity effects (Fe, Al) are not captured in the pure-endmember calculation, so quantitative predictions
    for realistic compositions carry additional unquantified error.

    '
  preconditions:
  - A structural archetype must exist in at least one other compound family (even if chemically distant)
    to serve as the candidate structure
  - First-principles total-energy methods must converge reliably for both candidate phases at the relevant
    pressure range
  - Observational data must exhibit a localized anomaly (discontinuity, anisotropy, velocity contrast)
    that demands a phase-transition explanation rather than a compositional or thermal-gradient explanation
  - A high-pressure experimental apparatus capable of reaching the predicted P–T conditions and probing
    the resulting phase by diffraction must be available
  failure_modes:
  - If no structural archetype exists or the imported archetype is energetically disfavored at all pressures,
    the enthalpy comparison yields no crossing and the method produces no target window
  - If the transition involves significant changes in coordination number or spin state not captured by
    the chosen functional, the predicted Clapeyron slope and transition pressure can be qualitatively
    wrong
  - If kinetic barriers (slow transformation kinetics) prevent the predicted equilibrium phase from forming
    within experimental timescales, the targeted experiment fails to observe the transition despite thermodynamic
    stability
  - If multiple competing candidate structures exist, the method must be applied to each, and the lowest-enthalpy
    candidate may still be metastable relative to decomposition products not considered
sources:
- id: ARXIV-0911.3184
  title: Theoretical and experimental evidence for a post-perovskite phase of MgSiO3 in Earth's D″ layer
  url: https://doi.org/10.1038/nature02701
solves:
- P-theoretical-and-experimental-evidence-for-a-post-perovsk
uses:
- ab-initio-enthalpy-comparison
- density-functional-perturbation-theory
- stress-strain-elastic-tensor
- targeted-high-pressure-experiment
breaks_obstacle:
- no-candidate-phase-at-extreme-conditions
- seismic-anisotropy-unexplained-by-known-phases
- blind-experiment-no-target-pwindow
depends_on: []
combines_with:
- W2193503481
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 65.92
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** MgSiO₃ perovskite — the most abundant mineral in Earth — undergoes a structural phase transition to a layered CaIrO₃-type post-perovskite (space group Cmcm) at D″ layer pressures and temperatures, resolving long-standing puzzles about seismic anisotropy, shear-wave discontinuity, and velocity anticorrelation at the base of the mantle [s:002].
- **The Trick:** Combine *ab initio* enthalpy comparisons (LDA and GGA) to predict the transition pressure and Clapeyron slope, then use those predictions to guide a targeted high-pressure laser-heating experiment, closing the theory–experiment loop before anyone had observed the phase [s:005].
- **Counterfactual:** Without the predicted Clapeyron slope of ~9.85 MPa/K (LDA) / ~9.56 MPa/K (GGA), experimentalists would have had no target pressure–temperature window, and the phase transition would have remained invisible despite seismological evidence for a discontinuity [s:004][s:005].

## 1. What Was the Problem?
Earth's lower mantle (670–2890 km depth) is believed to contain ~75 vol.% (Mg,Fe)SiO₃ perovskite, ~20% (Mg,Fe)O, and ~5% CaSiO₃ [s:002]. This mineralogy could not explain several unusual properties of the D″ layer — the lowermost ~150 km of the mantle [s:002]. Seismologists had identified a shear-wave discontinuity at the top of D″ with strong topography, showing ~1% shear-wave velocity jumps located ~150 km above the core–mantle boundary (depth 2740 km), with a Clapeyron slope of 6 MPa/K (up to 10 MPa/K also acceptable) [s:004]. Dynamical and seismic modelling by Sidorin et al. showed that a phase transition was the most consistent explanation, but no known phase transition existed at those conditions [s:004]. Additionally, seismic anisotropy (horizontally polarized shear waves faster than vertically polarized ones by ~1% on average) could not be explained qualitatively by any known mantle mineral [s:006]. Finally, anticorrelation between shear-wave velocity (v_S) and bulk-sound velocity (v_φ) anomalies at a given depth remained puzzling [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The dominant assumption was that MgSiO₃ perovskite remains stable throughout the entire lower mantle [s:003]. Some researchers had suggested decomposition into oxides, but most found perovskite more stable than the oxides [s:003]. The possibility that MgSiO₃ could be stable in a completely new crystal structure within the lower mantle had never been considered [s:004]. Seismological models pointing to a phase transition at D″ conditions were appealing but stalled because no candidate phase transition was known at those pressures and temperatures [s:004]. Without a predicted transition pressure and Clapeyron slope, experimentalists had no specific P–T target to aim their diamond-anvil cells and laser-heating setups at, making blind searches impractical [s:005].

## 3. What Solution Worked
The authors used *ab initio* simulations (both LDA and GGA) to compute the enthalpy difference between MgSiO₃ perovskite and a CaIrO₃-type layered structure (space group Cmcm), finding the post-perovskite phase becomes thermodynamically more stable at 83.7 GPa (LDA) or 98.7 GPa (GGA) [s:005]. The Clapeyron slope was calculated via density-functional perturbation theory to be 9.85 MPa/K (LDA) and 9.56 MPa/K (GGA), consistent with a simple thermodynamic formula yielding ~8 MPa/K [s:005]. Guided by these predictions, they performed high-pressure experiments: pure MgSiO₃ was laser-heated at ~118 GPa and 300 K, and the resulting powder X-ray diffraction pattern matched the predicted Cmcm post-perovskite lattice parameters [s:014]. The elastic constants computed at 120 GPa explained the seismic anisotropy (v_SH > v_SV), the ~1.9% shear-wave discontinuity (1.4% for mantle composition), the very small compressional-wave discontinuity (0.3%), and the anticorrelation between v_S and v_φ anomalies [s:006][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the candidate structure.** The CaIrO₃-type layered structure (space group Cmcm) was known from other compounds (Fe₂O₃, CaIrO₃, FeUS₃, PbTlI₃, etc.) but had never been considered for MgSiO₃ in the lower mantle [s:004][s:011].
2. **Compute enthalpy difference.** Using LDA (ABINIT code) and GGA (VASP/PAW) total-energy calculations, the enthalpy difference showed the post-perovskite phase becomes more stable than perovskite at 83.7 GPa (LDA) or 98.7 GPa (GGA) [s:005][s:012].
3. **Calculate the Clapeyron slope.** Density-functional perturbation theory gave 9.85 MPa/K (LDA) and 9.56 MPa/K (GGA), cross-checked by a simple entropy formula yielding ~8 MPa/K [s:005].
4. **Predict elastic properties.** Elastic constants at 120 GPa were computed from stress–strain relations, yielding acoustic velocities: post-perovskite v_p = 14158 m/s, v_S = 7783 m/s, v_φ = 10940 m/s versus perovskite v_p = 14118 m/s, v_S = 7636 m/s, v_φ = 11026 m/s [s:016].
5. **Run targeted experiment.** Pure MgSiO₃ was compressed to ~118 GPa and laser-heated, then probed by angle-dispersive X-ray diffraction at SPring-8 beamline BL10XU; the diffraction pattern matched the predicted Cmcm post-perovskite with observed unit cell a = 2.471(4) Å, b = 8.091(12) Å, c = 6.110(11) Å [s:014].
6. **Explain seismic observations.** The layered structure with silicate layers parallel to (010) naturally produces v_SH > v_SV anisotropy; the positive v_S jump and negative v_φ jump at the transition explain the anticorrelation without needing Al/Fe impurity effects [s:006][s:007].

## 5. Concrete Walkthrough / Core Equation
The paper provides a simple formula for the Clapeyron slope of a phase transition without coordination-number change: ΔS = ΔV · V · n_k · B / Δγ, where ΔV is the volume change, V is volume, n_k is the number of atoms, B is the bulk modulus, and γ is the Grüneisen parameter [s:005]. We verify the key elastic velocity contrast numerically using the GGA acoustic velocities from Table 3 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Acoustic velocities from Table 3 (GGA results) [s:016]
# Perovskite at 120 GPa
vS_pv, vphi_pv = 7636, 11026   # m/s
# Post-perovskite at 120 GPa
vS_pp, vphi_pp = 7783, 10940   # m/s

# Shear wave jump (positive) and bulk-sound jump (negative)
dvs = vS_pp - vS_pv       # +147 m/s (positive jump)
dvphi = vphi_pp - vphi_pv  # -86 m/s (negative jump)

# This confirms anticorrelation: vS increases, vphi decreases at transition
assert dvs > 0, "vS should jump positively at transition"
assert dvphi < 0, "vphi should jump negatively at transition"

# Shear-wave velocity discontinuity percentage
# Paper states: "predicted shear wave discontinuity in MgSiO3 is 1.9%" [s:006]
pct_vs = 100 * dvs / vS_pv
assert abs(pct_vs - 1.9) < 0.1, f"vS jump ~1.9%, got {pct_vs:.2f}%"
print(f"vS jump: {pct_vs:.2f}%, vphi jump: {100*dvphi/vphi_pv:.2f}%")
```

The key identity verified is that the post-perovskite transition produces a **positive** shear-wave velocity jump (~1.9%) and a **negative** bulk-sound velocity jump, which is the anticorrelation observed seismologically [s:007][s:016].

## 6. Verification & Where It Breaks
The experimental powder diffraction pattern at 118 GPa and 300 K matched the predicted Cmcm post-perovskite lattice parameters, with observed unit cell dimensions a = 2.471(4) Å, b = 8.091(12) Å, c = 6.110(11) Å, and an observed volume change of 0.9% from perovskite to post-perovskite [s:014]. An independent experimental study published during the refereeing process confirmed the theoretical and experimental findings [s:010]. The predicted density discontinuity is 1.4% (1.1% for mantle composition), and the shear-wave discontinuity is 1.9% (1.4% for mantle), consistent with the ~1% suggested by Sidorin et al. [s:006]. However, several aspects remain uncertain: the effects of Fe²⁺, Fe³⁺, and Al³⁺ impurities on stability and properties are poorly known [s:008]. The authors expect Fe³⁺ should stabilize post-perovskite since Fe₂O₃ already has the CaIrO₃ structure, but quantitative effects are unquantified [s:008]. Rheological properties, electrical conductivity, radiative conductivity, and element partitioning between post-perovskite, perovskite, and molten iron remain open questions [s:009]. The transition pressure has error bars of a few GPa between LDA and GGA, though neither theoretical nor experimental error bars would change the prediction that post-perovskite is stable in D″ [s:008].
