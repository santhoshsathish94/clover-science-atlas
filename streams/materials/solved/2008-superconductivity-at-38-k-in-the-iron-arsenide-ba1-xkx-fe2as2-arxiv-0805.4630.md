---
schema_version: '2.1'
id: ARXIV-0805.4630
kind: solved_problem
title: Superconductivity at 38 K in the Iron Arsenide (Ba1−xKx)Fe2As2
year: 2008
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ff61fd8b1d7d4c6bef954e350f737d8f860a288051dd176de78f8121683e2f39
one_sentence_insight: Replacing Ba²⁺ with K⁺ in BaFe₂As₂ injects holes into the (FeAs)⁻ layers, suppressing
  the spin density wave and inducing bulk superconductivity at 38 K.
the_trick: The essential ingredient for superconductivity is the charged (FeAs)⁻ layer itself, not the
  specific ZrCuSiAs-type layered oxide architecture of LaFeAsO. By substituting monovalent K⁺ for divalent
  Ba²⁺ in the ThCr₂Si₂-type structure of BaFe₂As₂, holes are injected into the iron arsenide layers, which
  suppresses the spin density wave anomaly and its accompanying structural transition, allowing superconductivity
  to emerge at 38 K.
counterfactual: Without hole doping, BaFe₂As₂ remains a poor metal with a spin density wave anomaly at
  140 K and no superconductivity. Electron doping via lanthanum substitution was also attempted but failed
  because the required doping level could not be achieved in the ThCr₂Si₂-type structure.
enabling_conditions:
- Presence of identical charged (FeAs)⁻ layers in both ThCr₂Si₂-type and ZrCuSiAs-type structures
- Availability of a monovalent cation (K⁺) with similar ionic radius to Ba²⁺ for hole doping
- Sufficient doping level (x ≈ 0.4) to fully suppress the spin density wave and orthorhombic structural
  transition
- Phase-pure sample synthesis with controlled annealing to achieve homogeneous potassium substitution
problem_structure:
  objects: Layered iron arsenide crystal structures (ThCr₂Si₂-type BaFe₂As₂ and ZrCuSiAs-type LaFeAsO),
    each containing charged (FeAs)⁻ conducting layers separated by cation spacer layers, with tunable
    charge carrier concentration via aliovalent substitution.
  unknown: Whether superconductivity can be induced in iron arsenide compounds beyond the ZrCuSiAs-type
    oxide structure, and at what critical temperature and doping level it emerges.
  constraints: The (FeAs)⁻ layer must carry the same charge as in LaFeAsO; the spin density wave anomaly
    must be suppressed by sufficient carrier doping; the parent compound must be a Pauli-paramagnetic
    poor metal with a tetragonal-to-orthorhombic structural transition; doping must be achievable without
    phase separation.
  objective: Identify a crystal structure hosting the (FeAs)⁻ layer that, under appropriate hole doping,
    exhibits bulk superconductivity with a transition temperature competitive with or exceeding existing
    iron-based superconductors.
  regime: Solid-state condensed matter physics at ambient pressure, low temperatures (below 140 K), in
    polycrystalline iron arsenide samples with controlled aliovalent substitution at 0–40% doping levels.
  invariants: The (FeAs)⁻ layer charge and topology are conserved across structure types; the tetragonal
    I4/mmm space group is restored upon sufficient hole doping; the total cation charge per formula unit
    scales linearly as (2 − x) with substitution fraction x.
failed_attempts:
- approach: Assumption that only the ZrCuSiAs-type layered oxide architecture of LaFeAsO, with its charged
    (LaO)⁺ spacer layers, could host iron-arsenide superconductivity.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The prevailing belief that the specific layered oxide structure was indispensable for
    high-T_c iron-arsenide superconductivity prevented researchers from exploring other structure types,
    such as ThCr₂Si₂-type compounds, that host the same essential (FeAs)⁻ layer.
  span: s:003
- approach: Superconductivity searches within the ThCr₂Si₂-type compound family, which had only yielded
    T_c values below 5 K (except rare-earth borocarbides at 26 K).
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Within the enormous family of ThCr₂Si₂-type compounds, superconductivity had only ever
    been observed at temperatures below 5 K, suggesting the structure type was fundamentally unsuitable
    for high-T_c iron-arsenide superconductivity, though this was an incorrect generalization.
  span: s:007
- approach: Electron doping of BaFe₂As₂ via lanthanum substitution on the barium site.
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Electron doping via lanthanum substitution was attempted but failed because the required
    doping level could not be achieved, making it impossible to suppress the spin density wave and induce
    superconductivity through this route.
  span: s:008
operator_interface:
  requires:
  - A layered or quasi-layered host structure containing a charged active sub-layer whose electronic properties
    govern the target emergent phase
  - A competing long-range ordered phase (magnetic, structural, or charge) that suppresses the target
    phase and must be driven to zero
  - A dopant species with compatible ionic radius and known isostructural end-member to enable controlled
    substitution at sufficient concentration
  produces:
  - A doped compound in which the competing ordered phase is fully suppressed and the target emergent
    phase appears at a well-defined critical parameter value
  - Confirmation that the active sub-layer—not the surrounding spacer architecture—is the necessary and
    sufficient structural unit for the target phase
  conflicts_with:
  - Dopant species for which the required charge-transfer concentration cannot be experimentally achieved
    (e.g., ionic radius mismatch or thermodynamic instability at high substitution levels)
  - Systems where the competing order is robust against carrier doping up to the structural decomposition
    limit
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'Identify a shared functional sub-unit common to two structurally distinct host architectures,
    then demonstrate that doping this sub-unit in either host reproduces the same emergent phase, thereby
    reducing the problem from "which architecture is necessary?" to "which sub-unit carries the mechanism?"

    '
  before_state: 'Two structurally distinct host lattices are known to contain an identical charged active
    sub-layer. One host already exhibits the target emergent phase under doping; the other host does not,
    and the prevailing assumption is that the first host''s full architecture (not merely the shared sub-layer)
    is indispensable.

    '
  obstacle: 'A competing long-range ordered phase (spin density wave coupled to a structural distortion)
    blocks the target emergent phase in the undoped second host, and the community''s structural-exclusivity
    assumption prevents testing whether the shared sub-layer alone suffices.

    '
  transformation: 'Substitute ions of lower valence and similar ionic radius into the spacer cation sites
    of the second host, injecting charge carriers into the shared active sub-layer at concentrations sufficient
    to fully suppress the competing ordered phase and stabilize the target emergent phase.

    '
  invariant_exploited: 'The charge state and electronic structure of the active sub-layer are invariant
    across the two host architectures; the emergent phase depends on the sub-layer''s carrier count, not
    on the spacer chemistry or global space-group symmetry.

    '
  cost_paid: 'Lattice disorder introduced by aliovalent substitution (finite impurity scattering), limited
    achievable doping range set by ionic-radius mismatch and thermodynamic solubility limits, and residual
    secondary-phase impurities (~6% in the demonstrated case).

    '
  preconditions:
  - A shared charged active sub-layer must be identifiable across at least two distinct host structure
    types
  - A suitable dopant must exist with compatible ionic radius and a known isostructural end-member compound
  - The competing ordered phase must be suppressible by carrier doping before the host lattice decomposes
  - The undoped host must be a metal or semi-metal (not an insulator) so that carriers can be injected
    into the active sub-layer
  failure_modes:
  - Dopant species cannot achieve sufficient charge-transfer concentration due to ionic-radius mismatch
    or thermodynamic instability, leaving the competing order intact
  - The active sub-layer's electronic properties are in fact modulated by the spacer architecture (e.g.,
    through charge transfer, strain, or orbital hybridization), so the reduction to a single sub-layer
    is invalid
  - The competing ordered phase persists or a new competing phase emerges at all achievable doping levels,
    preventing the target phase from appearing
sources:
- id: ARXIV-0805.4630
  title: Superconductivity at 38 K in the Iron Arsenide (Ba1−xKx)Fe2As2
  url: https://doi.org/10.1103/physrevlett.101.107006
solves:
- P-superconductivity-at-38-k-in-the-iron-arsenide-ba1-xkx-f
uses:
- charge-compensated-alioval-substitution
- competing-order-suppression-by-carrier-doping
- active-layer-identification-across-structure-types
breaks_obstacle:
- structural-architecture-exclusivity-assumption
- competing-magnetic-order-blocking-emergent-phase
depends_on: []
combines_with:
- ARXIV-2204.09811
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-19
    box: BoxE
    port: '19019'
    tok_s: 67.43
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-10
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Replacing Ba²⁺ with K⁺ in BaFe₂As₂ injects holes into the (FeAs)⁻ layers, suppressing the spin density wave anomaly and inducing bulk superconductivity at T_c = 38 K in (Ba₀.₆K₀.₄)Fe₂As₂, the highest T_c in hole-doped iron arsenides at the time [s:002].
- **The Trick:** The essential ingredient for superconductivity is the (FeAs)⁻ layer itself, not the specific ZrCuSiAs-type structure of LaFeAsO; any structure hosting the same charged iron arsenide layer—such as the ThCr₂Si₂-type structure of BaFe₂As₂—can become superconducting under appropriate hole doping [s:005].
- **Counterfactual:** Without hole doping, BaFe₂As₂ remains a poor metal with a spin density wave anomaly at 140 K and no superconductivity; electron doping via lanthanum substitution was also tried but failed because the required doping level could not be achieved [s:008].

## 1. What Was the Problem?
After the discovery of superconductivity in the pnictide-oxide LaFeAs(O₁₋ₓFₓ) with T_c = 26 K (rising to 43 K under pressure and up to 55 K with rare-earth substitution), a critical question emerged: was the quasi-two-dimensional ZrCuSiAs-type structure—with its alternating (LaO)⁺ and (FeAs)⁻ layers—absolutely necessary for high-T_c superconductivity in iron-based materials? [s:003] [s:004] The parent compound LaFeAsO is a poor metal exhibiting Pauli-paramagnetism and a spin density wave anomaly at 135–140 K, accompanied by a structural phase transition from tetragonal to orthorhombic symmetry. [s:004] Superconductivity emerges only when the SDW anomaly is suppressed by changing the electron count within the (FeAs)⁻ layers through doping. [s:004] The pairing mechanism itself was in dispute, with evidence suggesting unconventional, non-BCS-like behavior, but the structural and electronic conditions within the iron arsenide layer were identified as the key driver. [s:005] The central problem was therefore whether other structure types hosting the same (FeAs)⁻ layer could also support superconductivity under suitable doping. [s:005]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Within the enormous family of ThCr₂Si₂-type compounds, superconductivity had only ever been observed at temperatures below 5 K, as in LaIr₂Ge₂, LaRu₂P₂, YIr₂₋ₓSi₂₊ₓ, and BaNi₂P₂, with the notable exception of rare-earth borocarbides reaching up to 26 K in YPd₂B₂C. [s:007] The prevailing assumption was that the specific layered oxide architecture of LaFeAsO—with its charged (LaO)⁺ spacer layers—was indispensable for high-T_c iron-arsenide superconductivity. [s:003] [s:004] BaFe₂As₂, which shares the identical (FeAs)⁻ layer and carries the same charge, had been recognized as a poor Pauli-paramagnetic metal undergoing a structural and magnetic phase transition at 140 K, with space group symmetry changing from tetragonal (I4/mmm) to orthorhombic (Fmmm). [s:007] However, no one had successfully induced superconductivity in this ThCr₂Si₂-type iron arsenide. [s:005] The bottleneck was twofold: first, the belief that only oxide-based structures could host iron-arsenide superconductivity, and second, the practical challenge of achieving sufficient doping levels in BaFe₂As₂—electron doping via lanthanum substitution was attempted but failed because the required doping level could not be reached. [s:008]

## 3. What Solution Worked
The breakthrough came from recognizing that the (FeAs)⁻ layer is the essential structural and electronic unit for superconductivity, and that hole doping of BaFe₂As₂—regardless of its different ThCr₂Si₂-type crystal structure—could induce superconductivity. [s:005] The team substituted Ba²⁺ cations with K⁺ ions of similar ionic radius, introducing holes into the (FeAs)⁻ layers at concentrations of 0.15–0.2 electrons per formula unit, achieved by replacing 30–40% of barium with potassium. [s:008] Samples of (Ba₁₋ₓKₓ)Fe₂As₂ (x = 0.3 and 0.4) were prepared by heating stoichiometric elemental mixtures (purities > 99.9%) in alumina crucibles welded in silica tubes under purified argon, ramped slowly at 50 K/h to 873 K, held for 15 h, furnace-cooled, homogenized, annealed at 925 K for 15 h, cold-pressed into pellets, and sintered. [s:008] Rietveld refinement confirmed phase purity with only ~6 ± 1% FeAs (Westerveldite) impurity and verified the 40% potassium substitution through site occupation parameters. [s:009] The resulting compound (Ba₀.₆K₀.₄)Fe₂As₂ exhibited bulk superconductivity with T_c = 38 K, confirmed by both a sharp resistive drop to zero and diamagnetic shielding/Meissner signals in SQUID magnetometry. [s:012] [s:014]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Identify the active layer:** BaFe₂As₂ contains (FeAs)⁻ layers identical to those in LaFeAsO, with the same charge, and exhibits a spin density wave anomaly at 140 K with a tetragonal-to-orthorhombic structural transition. [s:007] This established that the iron arsenide layer—not the surrounding spacer—is the key to superconductivity. [s:005]
2. **Choose hole doping over electron doping:** Electron doping via La substitution failed because sufficient doping levels could not be achieved; hole doping via K⁺ for Ba²⁺ was chosen because KFe₂As₂ was already known to be isostructural, making partial substitution feasible. [s:008]
3. **Achieve optimal doping:** Substituting 40% of Ba for K introduced 0.15–0.2 holes per (FeAs) unit, which suppressed the structural transition entirely—confirmed by X-ray powder patterns at 20 K showing no peak splitting or broadening, refinable with the undistorted tetragonal I4/mmm space group. [s:010]
4. **Confirm superconductivity by resistivity:** Four-probe resistance measurements showed Ba₀.₆K₀.₄Fe₂As₂ dropping abruptly to zero resistance at ≈ 38 K, with a midpoint at 38.1 K, transition width of 1.5 K, onset at ≈ 39 K, and zero resistance at 37.2 K. [s:012]
5. **Confirm bulk superconductivity by magnetization:** SQUID measurements on ground powder showed diamagnetic onset at 38.3 K, with zero-field-cooled susceptibility reaching −0.94 at 1.8 K (close to ideal diamagnetism, 4πχ = −1), and field-cooled Meissner fractions of −0.64 at 0.5 mT and −0.3 at 1 mT, unambiguously proving bulk superconductivity. [s:014]

## 5. Concrete Walkthrough / Core Equation
The key quantitative relationship in this paper is the hole-doping level: substituting x fraction of Ba²⁺ with K⁺ introduces x holes per formula unit into the (FeAs)⁻ layers, because each K⁺ carries one less positive charge than Ba²⁺. [s:008] For x = 0.4, the nominal hole concentration is 0.4 holes per formula unit, which the authors state corresponds to 0.15–0.2 electrons per (FeAs) unit (since each formula unit contains one (FeAs) layer). [s:008] We can verify the charge balance algebraically: in Ba₁₋ₓKₓFe₂As₂, the total cation charge is (1−x)·(+2) + x·(+1) = 2 − x, while the anionic (Fe₂As₂)⁻ charge is −(2 − x) to maintain neutrality. For x = 0.4, the cation charge is 1.6 and the hole count relative to the undoped BaFe₂As₂ (cation charge = 2) is 0.4. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Charge balance verification for Ba_{1-x}K_xFe2As2
# Ba contributes +2, K contributes +1, (Fe2As2) layer charge adjusts accordingly
x = 0.4  # potassium substitution fraction

# Cation charge per formula unit
cation_charge = (1 - x) * 2 + x * 1  # = 2 - x
assert np.isclose(cation_charge, 1.6), f"Expected 1.6, got {cation_charge}"

# Holes introduced relative to undoped BaFe2As2 (cation charge = 2)
holes = 2 - cation_charge
assert np.isclose(holes, 0.4), f"Expected 0.4 holes, got {holes}"

# Verify the stoichiometry matches Ba0.6K0.4Fe2As2
ba_frac, k_frac = 1 - x, x
assert np.isclose(ba_frac, 0.6) and np.isclose(k_frac, 0.4)

# Resistive transition midpoint check from paper: 38.1 K
Tc_midpoint = 38.1
T_onset = 39.0
T_zero = 37.2
transition_width = T_onset - T_zero
assert np.isclose(transition_width, 1.8), f"Transition width {transition_width} K"
# Paper states 1.5 K width (90/10 criterion), onset ~39, zero at 37.2
# The 90/10 width is measured differently from full onset-to-zero
assert T_zero < Tc_midpoint < T_onset, "Tc midpoint must lie between zero and onset"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The superconductivity of (Ba₀.₆K₀.₄)Fe₂As₂ was verified through two independent, complementary measurements. Four-probe resistivity showed an abrupt drop to zero at ≈ 38 K with a 1.5 K transition width (90/10 criterion), midpoint at 38.1 K, onset at ≈ 39 K, and zero resistance at 37.2 K—consistent with bulk superconductivity rather than filamentary paths. [s:012] SQUID magnetometry on finely ground powder confirmed diamagnetic onset at 38.3 K, with zero-field-cooled shielding reaching −0.94 at 1.8 K (close to ideal 4πχ = −1) and field-cooled Meissner fractions of −0.64 at 0.5 mT and −0.3 at 1 mT. [s:014] The authors note these shielding and Meissner fractions are estimates due to uncertainties in powder density and demagnetization effects, but the data unambiguously prove bulk superconductivity. [s:014] The structural suppression of the SDW/orthorhombic transition by K-doping was independently confirmed by X-ray diffraction at 20 K showing no peak splitting, refinable with the undistorted tetragonal I4/mmm group. [s:010] Where this approach breaks down: electron doping via La substitution was already shown to fail because sufficient doping levels could not be achieved [s:008], and the pairing mechanism remains in dispute—the paper itself acknowledges that superconductivity in iron arsenides may be unconventional and non-BCS-like, but this issue was not resolved. [s:004] [s:005]
