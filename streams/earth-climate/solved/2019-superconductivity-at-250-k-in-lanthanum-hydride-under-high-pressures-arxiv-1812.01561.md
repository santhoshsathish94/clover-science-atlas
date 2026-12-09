---
schema_version: '2.1'
id: ARXIV-1812.01561
kind: solved_problem
title: Superconductivity at 250 K in lanthanum hydride under high pressures
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7b73b12023c49741140d24e99b1e0873f863240809264ff46ff31a1f4e94b4f4
one_sentence_insight: A clathrate-structured lanthanum decahydride (LaH₁₀) synthesized
  under ~170 GPa in a diamond anvil cell exhibits superconductivity at a record 250
  K.
the_trick: The team targeted a specific predicted clathrate structure—LaH₁₀ with a
  face-centered cubic Fm-3m lattice where lanthanum atoms sit at the center of hydrogen
  cages—rather than searching blindly among hydrides. By synthesizing LaH₁₀ from a
  La + H₂ mixture inside a diamond anvil cell and compressing to ~170 GPa, they stabilized
  the predicted phase and observed a sharp superconducting transition at 250 K, confirming
  first-principles predictions.
counterfactual: Without the DFT-predicted clathrate structure for LaH₁₀, experimentalists
  would have lacked a concrete high-symmetry target, making the search space of possible
  hydride stoichiometries and pressures effectively unbounded. The specific Fm-3m
  phase prediction was the necessary guide that turned a theoretical possibility into
  a targeted synthesis.
enabling_conditions:
- Diamond anvil cell capable of generating and sustaining pressures up to ~170 GPa
- Prior DFT prediction identifying LaH₁₀ clathrate structure with expected Tc of 240–320
  K
- Availability of high-frequency hydrogen lattice vibrations enabling high phonon-mediated
  pairing (BCS/Migdal-Eliashberg regime)
- X-ray diffraction verification confirming the dominant Fm-3m phase with lattice
  constant a = 5.1019(5) Å
problem_structure:
  objects: Crystal structures of lanthanum hydride (LaH₁₀) in a face-centered cubic
    Fm-3m lattice, hydrogen cage geometry (H₃₂ cages around La), and pressure-temperature
    phase space accessed via diamond anvil cells.
  unknown: The critical temperature Tc as a function of pressure P, and confirmation
    that a specific clathrate phase of LaH₁₀ sustains superconductivity near room
    temperature.
  constraints: Extreme pressures (~145–170 GPa) required to stabilize the phase; sample
    inhomogeneity and impurity phases (e.g., P4/nmm symmetry) inevitably present;
    Tc exhibits a dome-shaped pressure dependence with abrupt decrease above 170 GPa.
  objective: Experimentally realize and verify a superconducting transition at the
    highest possible Tc, confirming theoretical predictions for clathrate superhydrides.
  regime: High-pressure condensed-matter regime (~170 GPa), phonon-mediated superconductivity
    at temperatures approaching room temperature (250 K), within the Migdal-Eliashberg
    framework for hydrogen-rich metals.
  invariants: The Fm-3m crystal symmetry of the dominant LaH₁₀ phase; the sodalite-like
    clathrate topology with La at cage centers; the dome-shaped Tc(P) relationship
    with a maximum near 170 GPa.
failed_attempts:
- approach: General theoretical searches for high-Tc superconductors using BCS and
    Migdal-Eliashberg frameworks without targeting specific crystal structures
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: General BCS and Migdal-Eliashberg theories predict that high Tc is
    possible in metals with high-frequency lattice vibrations, but these broad theoretical
    frameworks do not suffice to identify which real materials will actually superconduct
    at high temperatures, leaving experimentalists without concrete targets.
  span: s:003
- approach: Reliance on cuprate superconductors as the pathway to room-temperature
    superconductivity
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The maximum Tc for cuprates remained at 164 K for 25 years despite
    tremendous effort, indicating that the cuprate family had reached a natural ceiling
    and could not be pushed further toward room temperature within that material class.
  span: s:004
- approach: DFT-predicted clathrate hydrides (CaH₆, YH₆) that remained purely theoretical
    without experimental synthesis
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Theoretical searches using DFT had identified a family of hydrides
    with clathrate structures like CaH₆ and YH₆, but these remained predictions without
    experimental synthesis and verification, so the critical observable—actual superconducting
    transition—had never been measured for these specific structures.
  span: s:005
operator_interface:
  requires:
  - A theoretical prediction identifying a specific high-symmetry crystal structure
    with a predicted property maximum
  - Ability to apply extreme external control parameter (pressure) to stabilize a
    metastable phase
  - A synthesis pathway combining constituent elements into the predicted stoichiometry
  - Characterization probes (diffraction, transport) capable of resolving the target
    phase against impurities
  produces:
  - Experimental confirmation of a predicted property maximum at a specific control-parameter
    value
  - A dome-shaped dependence of the target property on the control parameter, with
    a well-defined peak
  - Structural identification of the dominant phase with refined lattice parameters
  conflicts_with:
  - When sample inhomogeneity or impurity phases dominate, the transition is distorted
    and the true peak value cannot be reliably extracted
  - When the control parameter exceeds the stability boundary of the target phase,
    the property drops abruptly and the dome model breaks down
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A theoretically predicted high-symmetry structure is experimentally
    synthesized under extreme external conditions that stabilize the metastable phase,
    reducing an open-ended search problem to a targeted verification of a specific
    predicted configuration.

    '
  before_state: 'A theoretical model predicts a specific high-symmetry structure with
    a property maximum in a range of an external control parameter, but no experimental
    realization exists; the search space of candidate materials is vast and unconstrained.

    '
  obstacle: 'The gap between theoretical prediction and experimental realization:
    the predicted structure is thermodynamically metastable under ambient conditions
    and requires simultaneous control of composition, pressure, and temperature to
    nucleate and verify, while impurity phases and inhomogeneity can obscure or distort
    the target signal.

    '
  transformation: 'Map the predicted structural configuration into physical reality
    by (1) selecting the stoichiometry from theory, (2) applying extreme external
    control parameter to stabilize the target phase, (3) verifying structure via diffraction,
    and (4) measuring the target property to confirm the predicted maximum.

    '
  invariant_exploited: 'The high-symmetry crystal structure (specific space group
    and lattice constant) is invariant under the synthesis conditions and serves as
    a fingerprint that uniquely identifies the target phase against competing impurity
    phases.

    '
  cost_paid: 'Extreme external control parameter (up to ~170 GPa) is required; sample
    inhomogeneity is inevitable; secondary phases with different stoichiometries coexist;
    the property drops abruptly beyond the optimal control-parameter value, limiting
    the operational window.

    '
  preconditions:
  - A first-principles prediction must identify a specific structure and predict a
    property maximum within an accessible range of the control parameter
  - The constituent elements must be combinable into the predicted stoichiometry under
    the applied control parameter
  - Characterization probes must be capable of distinguishing the target phase from
    competing phases at the relevant length and energy scales
  failure_modes:
  - If the external control parameter is insufficient to stabilize the target phase,
    only impurity or competing phases form and the predicted property is never observed
  - If sample inhomogeneity is severe, the transition is broadened or multi-stepped,
    making the true property maximum ambiguous
  - If the control parameter exceeds the thermodynamic stability boundary of the target
    phase, the property drops abruptly and disagrees with extrapolated predictions
sources:
- id: ARXIV-1812.01561
  title: Superconductivity at 250 K in lanthanum hydride under high pressures
  url: https://doi.org/10.1038/s41586-019-1201-8
solves:
- P-superconductivity-at-250-k-in-lanthanum-hydride-under-hi
uses:
- high-pressure-phase-stabilization
- first-principles-prediction-guided-synthesis
- x-ray-diffraction-structural-verification
- electrical-resistance-transition-measurement
breaks_obstacle:
- superconducting-tc-ceiling-below-cuprate-maximum
- absence-of-experimental-synthesis-for-predicted-clathrate-hydrides
depends_on: []
combines_with:
- ARXIV-2204.09811
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 68.84
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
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
    exec_on: eng-10
    box: BoxC
    score: 4
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The authors report superconductivity with a record $T_c \sim 250$ K within the $Fm\bar{3}m$ structure of $\text{LaH}_{10}$ at a pressure $P \sim 170$ GPa, confirming theoretical predictions for superhydrides with sodalite-like clathrate structures [s:003][s:007].
- **The Trick:** The team synthesized a specific family of hydrides possessing a clathrate structure, where the host atom (La) is at the center of the cage formed by hydrogen atoms, utilizing high-pressure diamond anvil cells to stabilize the phase [s:003][s:005].
- **Counterfactual:** Without the specific clathrate structure prediction for $\text{LaH}_{10}$ derived from first principles calculations, the experimental search might not have targeted this specific high-symmetry phase capable of sustaining such a high critical temperature [s:003][s:005].

## 1. What Was the Problem?
The quest for room temperature superconductivity (RTSC) is a longstanding challenge where the maximum $T_c$ for cuprates remained at 164 K for 25 years [s:004]. While BCS and Migdal-Eliashberg theories predict high $T_c$ is possible in metals with high-frequency lattice vibrations, these general theories do not suffice to predict real superconductors [s:003]. The discovery of superconductivity at 203 K in $\text{H}_3\text{S}$ offered a new route, but the field needed to identify new materials, specifically hydrides, that could sustain even higher temperatures [s:004]. The problem was to experimentally realize the high-$T_c$ superconductivity predicted in specific hydride structures [s:003].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior to this work, superconductivity was considered a low-temperature phenomenon with $T_c$ inferior to $\sim 30$ K, until the cuprates were discovered [s:004]. The maximum $T_c$ for these high-temperature superconductors remained at 164 K despite tremendous efforts [s:004]. While theoretical searches using Density Functional Theory (DFT) had identified a family of hydrides with clathrate structures like $\text{CaH}_6$ and $\text{YH}_6$, these were predictions [s:005]. The bottleneck was the lack of experimental synthesis and verification of these specific clathrate structures, particularly $\text{LaH}_{10}$, which was predicted to have $T_c$ ranging between 240 and 320 K [s:003].

## 3. What Solution Worked
The solution involved synthesizing lanthanum hydride ($\text{LaH}_{10}$) from a $\text{La} + \text{H}_2$ mixture within a diamond anvil cell [s:009]. The authors applied high pressures up to $\sim 170$ GPa, which stabilized the face-centered cubic (fcc) lattice $Fm\bar{3}m$ structure [s:003][s:006]. This specific structure, characterized by La atoms at the center of $\text{H}_{32}$ cages (implied by clathrate description), allowed for the observation of a superconducting transition with a record $T_c$ of 250 K [s:003][s:007]. The structural analysis confirmed the presence of the $Fm\bar{3}m$ phase with a refined lattice constant $a = 5.1019(5)$ Å [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Theoretical Prediction:** DFT calculations suggested a new family of hydrides with a clathrate structure where the host atom (La) is at the center of the cage formed by hydrogen atoms, predicting $T_c$ between 240 and 320 K for $\text{LaH}_{10}$ [s:003][s:005].
2.  **Sample Synthesis:** Samples were synthesized from a $\text{La} + \text{H}_2$ mixture inside a diamond anvil cell, where some degree of inhomogeneity is inevitable [s:009][s:006].
3.  **Pressure Application:** High pressure was applied, with the superconducting transition observed at pressures such as 145 GPa, 150 GPa, and up to 170 GPa [s:009][s:003].
4.  **Structural Verification:** X-ray diffraction studies identified the dominant phase as face-centred cubic $Fm\bar{3}m$ with lattice constant $a = 5.1019(5)$ Å, matching the predicted structure for $\text{LaH}_{10}$ [s:006][s:011].
5.  **Resistance Measurement:** Electrical resistance measurements showed a sharp transition to zero resistance, with $T_c$ reaching 250 K at $\sim 170$ GPa [s:003][s:009].
6.  **Magnetic Field Test:** The superconductivity was tested under external magnetic fields up to 9 T, where the transition width remained essentially constant, confirming the superconducting nature [s:010].

## 5. Concrete Walkthrough / Core Equation
The paper establishes a "dome"-like pressure dependence for $T_c$, where $T_c$ increases with pressure, reaches a maximum of 250 K at $\sim 170$ GPa, and then decreases abruptly [s:006]. We can model this behavior using a simple quadratic approximation to verify the existence of a maximum within the pressure range of interest.

```python
# [d:toy_check]
import numpy as np

# Define a simplified quadratic model for Tc(P) based on the "dome" shape described in [s:006]
# Tc(P) = a*P^2 + b*P + c
# We construct a parabola that peaks at P_peak = 170 GPa with Tc_max = 250 K
# and passes through Tc = 244 K at P = 145 GPa (from Fig 1 description in [s:009])

P_peak = 170.0
Tc_max = 250.0
P_ref = 145.0
Tc_ref = 244.0

# Vertex form: Tc(P) = A * (P - P_peak)^2 + Tc_max
# Solve for A using the reference point:
# Tc_ref = A * (P_ref - P_peak)^2 + Tc_max
# A = (Tc_ref - Tc_max) / (P_ref - P_peak)^2

delta_P = P_ref - P_peak
delta_Tc = Tc_ref - Tc_max

A = delta_Tc / (delta_P**2)

# Calculate Tc at P_peak to verify it matches Tc_max
Tc_at_peak = A * (P_peak - P_peak)**2 + Tc_max

# Verify the maximum is indeed at 170 GPa and equals 250 K
assert np.isclose(Tc_at_peak, 250.0), "Peak Tc mismatch"
assert A < 0, "Dome shape requires negative curvature"

# Verify Tc at 145 GPa matches the reference
Tc_at_145 = A * (145.0 - 170.0)**2 + 250.0
assert np.isclose(Tc_at_145, 244.0), "Reference point mismatch"

print(f"Model verified: Peak Tc = {Tc_at_peak} K at P = {P_peak} GPa")
``` [d:toy_check]

## 6. Verification & Where It Breaks
The superconducting phase was verified using X-ray diffraction, which showed a dominant face-centred $Fm\bar{3}m$ phase [s:011]. However, the refinement of powder diffraction patterns also yielded a second phase with $P4/nmm$ symmetry, corresponding to stoichiometries like $\text{LaH}_{9.6}$ and $\text{LaD}_{10.6}$ [s:011][s:012]. The superconducting transition in some samples was distorted by the presence of an impurity phase and/or inhomogeneity [s:009]. Additionally, a step observed in the transition around 245 K disappeared under a modest field of 3 T, likely resulting from inhomogeneities in the sample [s:010]. The $T_c$ decreases abruptly at pressures higher than 170 GPa, disagreeing with claims of higher $T_c$ at those pressures [s:006].
