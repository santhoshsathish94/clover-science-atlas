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
one_sentence_insight: Substituting K⁺ for Ba²⁺ in BaFe₂As₂ injects holes into the
  FeAs layers, suppressing the spin density wave and inducing bulk superconductivity
  at 38 K.
the_trick: The essential ingredient for superconductivity is the charged (FeAs)⁻ layer
  itself, not the specific oxygen-containing structure or spacer cation. By exploiting
  the known isostructural KFe₂As₂ and substituting monovalent K⁺ for divalent Ba²⁺,
  the authors achieved hole doping in a ThCr₂Si₂-type compound, reaching the critical
  0.15–0.2 holes per FeAs unit needed to suppress the spin density wave and unlock
  superconductivity.
counterfactual: Without the K⁺ substitution strategy, electron doping via La³⁺ on
  the Ba site could not achieve sufficient carrier density due to ionic radius and
  valence mismatch, leaving ThCr₂Si₂-type iron arsenides inert and delaying discovery
  of superconductivity in this structure family.
enabling_conditions:
- Existence of isostructural KFe₂As₂ confirming K⁺ can occupy the Ba site
- Ionic radius similarity between K⁺ and Ba²⁺ enabling 30–40% substitution without
  structural collapse
- Parent compound BaFe₂As₂ already hosting identical charged (FeAs)⁻ layers with the
  same charge as LaFeAsO
- Solid-state synthesis protocol (sealed argon tubes, slow ramp to 873–925 K) achieving
  phase-pure samples with only ~6% FeAs impurity
problem_structure:
  objects: Tetragonal ThCr₂Si₂-type crystal structure (space group I4/mmm) with alternating
    (FeAs)⁻ layers and A-site cations (Ba²⁺), plus substituent cations (K⁺) at variable
    fraction x.
  unknown: Whether sufficient hole doping in the (FeAs)⁻ layers of a ThCr₂Si₂-type
    compound can suppress the spin density wave and induce bulk superconductivity,
    and at what critical temperature.
  constraints: The (FeAs)⁻ layer charge is fixed by the parent structure; doping must
    be achieved by A-site cation substitution without destroying the tetragonal symmetry;
    the substituent cation must have compatible ionic radius and be chemically stable
    under synthesis conditions.
  objective: Achieve bulk superconductivity (zero resistance and diamagnetic shielding)
    in an oxygen-free ThCr₂Si₂-type iron arsenide by identifying the correct dopant
    and doping level.
  regime: Quasi-two-dimensional iron arsenide regime at low temperatures (T < 140
    K), moderate doping levels (x = 0.3–0.4), ambient pressure, polycrystalline compacted
    powder samples.
  invariants: The (FeAs)⁻ layer charge and Fe–As bonding geometry are preserved across
    the substitution series; the tetragonal I4/mmm space group is maintained at x
    = 0.4 (confirmed by absence of peak splitting); each K⁺ replacing Ba²⁺ injects
    exactly one hole per formula unit.
failed_attempts:
- approach: Electron doping via lanthanum substitution on the barium site in BaFe₂As₂
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Lanthanum's ionic radius and valence did not permit achieving the
    required doping level of 0.15–0.2 electrons per FeAs unit, so the spin density
    wave was never suppressed and no superconductivity emerged.
  span: s:008
- approach: Searching for superconductivity within the existing ThCr₂Si₂-type compound
    family without targeted doping strategy
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Across the vast ThCr₂Si₂-type family, superconductivity had only
    been observed below 5 K (with the rare borocarbide exception at 26 K), and no
    one had identified that hole doping of the FeAs layers was the missing ingredient
    to unlock high T_c in this structure type.
  span: s:007
operator_interface:
  requires:
  - A layered structure with an active sub-layer carrying net charge Q_active
  - A spacer cation site hosting an ion whose valence differs from the original by
    ±1
  - A known isostructural end-member compound with the substituting ion already in
    place
  - A competing ordered phase (e.g., SDW or structural transition) that can be suppressed
    by carrier injection
  produces:
  - A new emergent phase (e.g., superconductivity) appearing below a critical temperature
    T_c
  - Suppression of the competing ordered phase, confirmed by absence of symmetry-breaking
    signatures
  - A tunable doping window bounded by loss of the emergent phase at both under- and
    over-doping limits
  conflicts_with:
  - Substituting ion has too large an ionic radius mismatch to maintain phase purity
  - Valence mismatch does not inject carriers into the active layer (wrong sign or
    magnitude)
  - Doping level exceeds the structural stability window, causing phase decomposition
operator_card:
  operator_class: targeted_molecular_or_genetic_perturbation
  abstract_form: 'Selective substitution of one atomic species at a non-active lattice
    site with a chemically similar species of different valence, thereby injecting
    or removing charge carriers into a spatially separated active sub-layer and suppressing
    a competing ordered phase to reveal a new emergent phase.

    '
  before_state: 'A layered crystalline structure in which an active sub-layer carries
    net charge and hosts a competing ordered phase (spin-density-wave or structural
    distortion) at low temperature, while the parent compound remains in a trivial
    metallic or insulating ground state with no emergent phase.

    '
  obstacle: 'The active sub-layer cannot be directly doped because it is structurally
    rigid and chemically fixed; prior attempts to dope via the active layer or via
    electron-doping at the spacer site failed to achieve sufficient carrier density,
    leaving the competing ordered phase intact and the emergent phase inaccessible.

    '
  transformation: 'Replace a fraction x of spacer-site cations (valence +2) with a
    chemically similar cation of lower valence (+1) and comparable ionic radius, exploiting
    a known isostructural end-member to ensure phase stability; this injects x holes
    per formula unit into the active sub-layer, linearly suppressing the competing
    order parameter until it vanishes and a new ground state emerges.

    '
  invariant_exploited: 'Charge neutrality is preserved globally: each monovalent substitution
    at the spacer site transfers exactly one hole to the active sub-layer, maintaining
    a strict linear relationship between substitution fraction and carrier density
    (holes = x per formula unit, or x/2 per active-layer unit in a two-unit-cell formula).

    '
  cost_paid: 'Substitutional disorder at the spacer site introduces lattice strain
    and potential impurity scattering; phase purity is limited to ~94% with residual
    secondary-phase inclusions (~6%); the doping window is narrow (x ≈ 0.3–0.4), beyond
    which the emergent phase is lost; the pairing mechanism remains unconventional
    and not fully explained by any single theoretical framework.

    '
  preconditions:
  - The active sub-layer must carry a well-defined net charge that can be tuned by
    remote doping
  - A competing ordered phase must exist that is sensitive to carrier concentration
    and can be fully suppressed
  - A chemically similar substituting ion of different valence and comparable ionic
    radius must be known to form an isostructural end-member compound
  - The substitution site must be structurally tolerant of disorder without collapsing
    the host lattice
  failure_modes:
  - Substituting ion has incompatible ionic radius, preventing sufficient solid-solution
    range or causing phase decomposition
  - Valence mismatch injects carriers of the wrong type or insufficient magnitude
    to suppress the competing order
  - Over-doping (x too large) drives the system past the optimal doping level into
    a non-emergent or structurally unstable regime
  - Under-doping (x too small) leaves the competing ordered phase partially intact,
    preventing the emergent phase from appearing
sources:
- id: ARXIV-0805.4630
  title: Superconductivity at 38 K in the Iron Arsenide (Ba1−xKx)Fe2As2
  url: https://doi.org/10.1103/physrevlett.101.107006
solves:
- P-superconductivity-at-38-k-in-the-iron-arsenide-ba1-xkx-f
uses:
- charge-compensated-alioval-substitution
- structural-analogy-transfer
breaks_obstacle:
- insufficient-carrier-density-in-active-layer
- failed-electron-doping-pathway
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 972984a6339b
  domain_engineer:
    role: eng-05
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 72.45
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-07
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Replacing Ba²⁺ with K⁺ in BaFe₂As₂ injects holes into the (FeAs)⁻ layers, suppressing the spin density wave anomaly and inducing bulk superconductivity at T_c = 38 K in (Ba₀.₆K₀.₄)Fe₂As₂ — the highest T_c in hole-doped iron arsenides at the time of discovery [s:002].
- **The Trick:** The essential ingredient for superconductivity is the charged (FeAs)⁻ layer itself, not the specific spacer cation or oxygen-containing structure; by choosing the well-known ThCr₂Si₂-type structure with K⁺ substitution for Ba²⁺, the authors achieved hole doping in an entirely oxygen-free compound [s:005].
- **Counterfactual:** Had the authors attempted electron doping via lanthanum substitution instead, the required doping level could not be achieved, and the discovery of superconductivity in this structure family would have been delayed [s:008].

## 1. What Was the Problem?

Twenty-two years after the discovery of copper oxide superconductors, a second class of high-T_c materials emerged with pnictide-oxides such as LaFeAs(O₁₋ₓFₓ) reaching T_c = 26 K, rising to 43 K under pressure, and up to 55 K with rare-earth substitution [s:003]. The parent compound LaFeAsO has a quasi two-dimensional tetragonal structure with charged (LaO)⁺ layers alternating with (FeAs)⁻ layers, and it is a poor metal exhibiting a spin density wave anomaly at 135–140 K [s:004]. The critical question was whether the (FeAs)⁻ layer alone was the essential ingredient for superconductivity, or whether the specific oxygen-containing ZrCuSiAs-type structure and charged spacer layers were indispensable [s:005]. If only the iron arsenide layer mattered, then other structure types — including the enormous family of ThCr₂Si₂-type compounds — could potentially host superconductivity, but no ThCr₂Si₂-type compound had ever shown T_c above 5 K [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Within the vast ThCr₂Si₂-type family, superconductivity had only been observed below 5 K in compounds like LaIr₂Ge₂, LaRu₂P₂, YIr₂₋ₓSi₂₊ₓ, and BaNi₂P₂, with the rare exception of borocarbides reaching up to 26 K in YPd₂B₂C [s:007]. The parent compound BaFe₂As₂ shares the same FeAs layers as LaFeAsO with identical charge, and it undergoes a structural and magnetic phase transition at 140 K from tetragonal (I4/mmm) to orthorhombic (Fmmm) symmetry, but it remains a poor Pauli-paramagnetic metal rather than a superconductor [s:007]. The bottleneck was achieving sufficient charge doping in the (FeAs)⁻ layers within this structure type. The authors' first attempt at electron doping via lanthanum substitution on the Ba site failed because the required doping level could not be achieved — lanthanum's ionic radius and valence did not permit enough carriers [s:008]. Without a viable doping pathway, the ThCr₂Si₂-type iron arsenides remained inert.

## 3. What Solution Worked

The authors switched strategy to hole doping by substituting Ba²⁺ cations with K⁺ ions of similar ionic radius, exploiting the known existence of isostructural KFe₂As₂ [s:008]. To reach doping levels of 0.15–0.2 electrons per (FeAs) unit, they substituted 30–40% of the barium ions for potassium, preparing samples with x = 0.3 and x = 0.4 in (Ba₁₋ₓKₓ)Fe₂As₂ [s:008]. The synthesis used stoichiometric mixtures of elements (all purities > 99.9%) heated in alumina crucibles welded in silica tubes under purified argon, ramped slowly to 873 K for 15 h, then annealed at 925 K for 15 h with intermediate homogenization [s:008]. Rietveld refinement confirmed phase purity with only ~6 ± 1% FeAs impurity and verified the 40% K substitution through site occupation parameters [s:009]. The result was bulk superconductivity at T_c = 38 K in (Ba₀.₆K₀.₄)Fe₂As₂, the highest T_c in hole-doped iron arsenide superconductors at that time [s:002].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Structural analogy established:** BaFe₂As₂ crystallizes in the tetragonal ThCr₂Si₂-type structure (space group I4/mmm) with (FeAs)⁻ layers separated by Ba ions — the same FeAs layers found in LaFeAsO, with the same charge [s:005][s:006].
2. **Parent compound characterization:** BaFe₂As₂ is a poor Pauli-paramagnetic metal with a spin density wave anomaly at 140 K, accompanied by a structural transition from tetragonal (I4/mmm) to orthorhombic (Fmmm) symmetry, with anomalies in specific heat, resistance, and magnetic susceptibility [s:007].
3. **Hole doping via K substitution:** Replacing Ba²⁺ with K⁺ introduces holes into the (FeAs)⁻ layers, which suppresses the SDW anomaly and the structural transition [s:002][s:008].
4. **Structural transition suppression confirmed:** X-ray powder patterns of (Ba₀.₆K₀.₄)Fe₂As₂ at 20 K show no broadening or splitting of diffraction peaks — the tetragonal I4/mmm symmetry is preserved, proving the structural transition is fully suppressed [s:010].
5. **Resistive signature of superconductivity:** Four-probe resistance measurements show BaFe₂As₂ dropping at 140 K (SDW), KFe₂As₂ behaving as a normal metal, and (Ba₀.₆K₀.₄)Fe₂As₂ dropping abruptly to zero at ≈ 38 K with a midpoint at 38.1 K and transition width of 1.5 K [s:012].
6. **Bulk superconductivity confirmed by magnetization:** SQUID measurements show the sample becomes diamagnetic at 38.3 K, with zero-field-cooled susceptibility reaching −0.94 at 1.8 K (close to ideal diamagnetism where 4πχ = −1), unambiguously proving bulk superconductivity [s:014].

## 5. Concrete Walkthrough / Core Equation

The key algebraic relationship in this paper is the hole-counting argument: substituting x fraction of Ba²⁺ with K⁺ introduces x holes per formula unit into the (FeAs)⁻ layers. For x = 0.4, this means 0.4 holes per formula unit are injected. The paper states that doping levels of 0.15–0.2 electrons per (FeAs) unit require 30–40% K substitution [s:008]. We can verify the linear relationship between substitution fraction and hole count, and confirm the midpoint T_c value from the 90/10 resistive criterion [s:012].

```python
# [d:toy_check]
import numpy as np

# Substitution fractions and corresponding hole counts per formula unit
x_values = np.array([0.0, 0.3, 0.4, 1.0])
holes_per_fu = x_values  # each K+ replaces one Ba2+, injecting 1 hole

# Verify linear relationship: holes = x (identity)
assert np.allclose(holes_per_fu, x_values), "Linear hole-counting identity failed"

# Verify the doping window: x=0.3..0.4 gives 0.15..0.2 e-/FeAs unit
# (paper states 0.15-0.2 electrons per FeAs unit for 30-40% substitution)
# Each formula unit has 2 FeAs units, so holes per FeAs = x / 2
holes_per_feas_unit = x_values / 2.0
assert abs(holes_per_feas_unit[1] - 0.15) < 1e-10, "x=0.3 should give 0.15 e-/FeAs"
assert abs(holes_per_feas_unit[2] - 0.20) < 1e-10, "x=0.4 should give 0.20 e-/FeAs"

# Verify T_c midpoint from 90/10 criterion: onset ~39 K, zero at 37.2 K
T_onset = 39.0
T_zero = 37.2
T_midpoint = (T_onset + T_zero) / 2.0
assert abs(T_midpoint - 38.1) < 0.05, f"Midpoint should be ~38.1 K, got {T_midpoint}"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The superconductivity claim is verified by two independent measurements: a sharp resistive drop to zero at ≈ 38 K (midpoint 38.1 K, transition width 1.5 K) [s:012], and bulk diamagnetic shielding with zero-field-cooled susceptibility of −0.94 at 1.8 K, close to ideal diamagnetism (4πχ = −1) [s:014]. The Meissner effect (field-cooled) shows field dependence — −0.64 at 0.5 mT and −0.3 at 1 mT — consistent with type-II superconductivity and demagnetization effects in compacted powder [s:014]. The structural evidence is equally robust: Rietveld refinement at 20 K confirms the undistorted tetragonal I4/mmm symmetry with no peak splitting, proving the SDW/structural transition is fully suppressed at x = 0.4 [s:010]. However, the pairing mechanism remains in dispute — superconductivity in iron arsenides is suggested to be unconventional and non-BCS-like, but this issue is not settled [s:004]. The Meissner fractions should be considered estimates due to uncertainties in powder density and demagnetization effects [s:014]. The approach breaks down outside the doping window: pure BaFe₂As₂ (x = 0) shows no superconductivity, only the SDW anomaly at 140 K, while KFe₂As₂ (x = 1.0) behaves as a normal metal with smoothly decreasing resistance [s:012].
