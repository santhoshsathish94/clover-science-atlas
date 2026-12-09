---
schema_version: '2.1'
id: ARXIV-1903.06513
kind: solved_problem
title: Superconductors, orbital magnets and correlated states in magic-angle bilayer
  graphene
year: 2019
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: ecadbb504e8c4717fc66b2f6372a5dda245d2446b85940eaf71f5ceea18795ce
one_sentence_insight: Mechanical squeezing of tear-and-stack bilayer graphene devices
  removes blisters and strain, revealing correlated insulators at every integer moiré
  filling and four superconducting domes.
the_trick: After assembling hBN/tBLG/hBN stacks via PC/PDMS tear-and-stack, a mechanical
  squeezing step expels trapped blisters and releases local interfacial strain without
  any thermal annealing, preserving the twist angle near the magic value. This yields
  twist-angle homogeneity below 0.02° over ~10 µm, sharp enough that interaction-driven
  gaps at all integer fillings ν = 0, ±1, ±2, ±3, ±4 become resolvable in transport.
counterfactual: Without mechanical squeezing, twist-angle disorder broadens the correlated
  gaps at non-zero integer fillings and at charge neutrality, leaving only the previously
  known ν = ±2 features visible and obscuring the superconducting domes near ν = 0
  and ν = ±1. The full interaction-driven phase diagram would remain experimentally
  inaccessible.
enabling_conditions:
- hBN encapsulation to suppress charged impurities and achieve high carrier mobility
- PC/PDMS tear-and-stack assembly enabling precise twist-angle control
- Mechanical squeezing post-assembly to expel blisters and release strain without
  annealing
- Deliberate over-target twist angle (~1.2–1.3°) during assembly to compensate for
  residual relaxation
- Graphite gate stacks for stable, independent carrier-density tuning of the flat
  bands
problem_structure:
  objects: Moiré minibands of twisted bilayer graphene at magic angle θ ≈ 1.10°, characterized
    by flat-band bandwidth comparable to Coulomb interaction energy; integer band
    fillings ν = 0, ±1, ±2, ±3, ±4; spin/valley degeneracy of four; moiré superlattice
    unit cell area A_moiré set by twist angle.
  unknown: The full correlated-insulator and superconducting phase diagram as a function
    of carrier density and magnetic field, including gap magnitudes at each integer
    filling, superconducting dome locations and T_c values, and Chern numbers of symmetry-broken
    states.
  constraints: Flat-band bandwidth must remain smaller than the Coulomb interaction
    scale for correlations to dominate; twist-angle variation Δθ must stay below ~0.02°
    to avoid smearing interaction-driven gaps; carrier density must be tunable continuously
    via gate voltage; device must maintain macroscopic phase coherence without twist-angle-induced
    phase separation.
  objective: Resolve and identify all interaction-driven insulating and superconducting
    phases across the moiré band filling range, map their phase boundaries, and determine
    the Chern numbers and transition orders of symmetry-broken correlated states.
  regime: Two-dimensional moiré superlattice at twist angles near the magic angle
    (~1.05–1.2°), low temperatures (down to ~30 mK), moderate perpendicular magnetic
    fields (up to ~14 T), carrier densities within ±4n₀ of charge neutrality where
    n₀ is the full-band density.
  invariants: Moiré unit cell area (and hence full-band density 4n₀) is fixed by twist
    angle; total spin/valley degeneracy of four per moiré unit cell; charge neutrality
    point position; Chern number quantization for gapped states; BKT universality
    class for 2D superconducting transitions.
failed_attempts:
- approach: Standard tear-and-stack assembly without post-fabrication mechanical squeezing
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Trapped blisters and local strain at interfaces created spatial variation
    in the effective twist angle, broadening correlated insulating gaps and making
    features beyond ν = ±2 invisible in transport measurements.
  span: s:007
- approach: High-temperature annealing to improve interface quality and remove blisters
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Thermal annealing relaxed the twist angle away from the magic angle,
    destroying the flat-band condition entirely and eliminating the correlated physics
    the experiment aimed to observe.
  span: s:033
- approach: hBN-encapsulated MATBG devices relying solely on low impurity concentration
    for resolution
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Even with low impurity concentrations and relatively high mobilities,
    twist-angle inhomogeneity across the device remained the dominant source of disorder,
    smearing subtler correlated gaps and preventing observation of superconductivity
    near charge neutrality or ν = ±1.
  span: s:029
operator_interface:
  requires:
  - A bilayer heterostructure assembled by mechanical stacking (tear-and-stack) with
    controllable but imprecise interlayer twist angle
  - Access to multi-terminal or multi-contact-pair electrical geometry for spatially
    resolved conductance verification
  produces:
  - A laterally homogeneous moiré superlattice with twist-angle variation Δθ < 0.02°
    over ~10 µm, enabling resolution of correlated gaps at all integer fillings
  - Gate-tunable carrier density calibrated to moiré superlattice full-band density
    4n₀
  conflicts_with:
  - Any post-fabrication thermal annealing step that would relax the twist angle away
    from the target value
  - Substrates or encapsulation layers that reintroduce strain or blisters after squeezing
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: post-assembly-disorder-quenching
  abstract_form: 'Apply a non-thermal mechanical compression to a layered heterostructure
    to expel interfacial voids and release localized strain, thereby homogenizing
    a spatially varying structural parameter without shifting it away from its target
    value.

    '
  before_state: 'A layered heterostructure assembled by mechanical stacking, containing
    trapped blisters and local strain fields that cause spatial variation in a critical
    structural parameter (e.g., interlayer registry angle) across the device area.

    '
  obstacle: 'Spatial inhomogeneity in a structurally sensitive parameter smears out
    emergent spectral features whose energy scale is smaller than the disorder-induced
    broadening; conventional thermal annealing to heal defects simultaneously shifts
    the parameter away from its target, destroying the feature entirely.

    '
  transformation: 'Mechanical squeezing applied post-assembly expels trapped interfacial
    voids and redistributes residual strain, collapsing the spatial variance of the
    structural parameter toward zero without any thermal budget that would relax the
    parameter.

    '
  invariant_exploited: 'The target structural parameter (twist angle) is a geometric/topological
    property of the stacked lattice that is stable under purely mechanical compression
    at low temperature, unlike defect density or interfacial adhesion which are thermally
    labile.

    '
  cost_paid: 'Requires pre-targeting a slightly offset assembly angle to compensate
    for residual relaxation during squeezing; squeezing force must be carefully bounded
    to avoid fracture or delamination; residual inhomogeneity below the verification
    resolution remains uncorrected.

    '
  preconditions:
  - The heterostructure must be assembled by a method that permits post-assembly mechanical
    manipulation (e.g., polymer-assisted pick-and-place)
  - The critical structural parameter must be geometrically robust to cold compression
    (i.e., its equilibrium value is set by lattice registry, not by thermodynamic
    relaxation)
  - Multi-contact electrical access must exist to verify spatial homogeneity of the
    parameter post-processing
  failure_modes:
  - Excessive squeezing force causes interlayer delamination or flake fracture, destroying
    the device
  - If the critical parameter is thermally metastable rather than geometrically locked,
    even trace heating during squeezing shifts it off-target
  - Residual sub-resolution inhomogeneity still broadens spectral features whose intrinsic
    energy scale is below the remaining disorder width
sources:
- id: ARXIV-1903.06513
  title: Superconductors, orbital magnets and correlated states in magic-angle bilayer
    graphene
  url: https://doi.org/10.1038/s41586-019-1695-0
solves:
- P-superconductors-orbital-magnets-and-correlated-states-in
uses:
- mechanical-strain-relaxation-via-squeezing
- twist-angle-homogeneity-verification
- gate-defined-carrier-density-tuning
breaks_obstacle:
- twist-angle-inhomogeneity-smearing-correlated-gaps
- thermal-annealing-relaxes-target-parameter
depends_on: []
combines_with:
- ARXIV-1808.07865
- W2136334331
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 50.86
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-17
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** By fabricating bilayer graphene devices with unprecedented twist-angle homogeneity (Δθ < 0.02° over ~10 µm), the authors revealed correlated insulating states at *all* integer moiré band fillings (ν = 0, ±1, ±2, ±3, ±4) and four or more distinct superconducting domes, along with Chern insulating signatures at ν = ±1 [s:008][s:029].
- **The Trick:** A mechanical squeezing process applied after "tear and stack" assembly removes trapped blisters and releases local strain, achieving uniform twist-angle interfaces without high-temperature annealing that would relax the twist angle away from the target [s:007][s:033].
- **Counterfactual:** Without this fabrication improvement, twist-angle disorder would have smeared out the correlated gaps at non-zero integer fillings and the charge-neutrality gap, leaving only the previously known ν = ±2 features and obscuring the superconducting domes near ν = 0 and ν = ±1 [s:010][s:029].

## 1. What Was the Problem?

Magic-angle twisted bilayer graphene (MATBG) hosts ultra-flat moiré minibands where strong electron correlations produce insulating states, superconductivity, and magnetic phases [s:003]. However, prior to this work, only correlated insulating states near half-filling (ν = ±2) and their adjacent superconducting dome (~1.7 K) had been reliably observed [s:014][s:029]. The fundamental problem was that twist-angle disorder across the device — even in high-mobility hBN-encapsulated samples — was large enough to smear out subtler correlated features at other integer fillings, preventing a complete picture of the interaction-driven phase diagram [s:008][s:029]. The theoretical expectation was that interactions should lift the four-fold spin/valley degeneracy and open gaps at *all* integer fillings ν = 0, ±1, ±2, ±3, ±4, but experimental confirmation required samples with twist-angle variation below 0.02° [s:004][s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous hBN-encapsulated MATBG devices achieved low impurity concentrations and relatively high mobilities, yet twist-angle inhomogeneity across the device remained the dominant obstacle [s:029]. The "tear and stack" technique alone left trapped blisters and local strain at interfaces, creating spatial variation in the effective twist angle [s:007][s:033]. This disorder broadened the correlated insulating gaps, making them invisible at fillings beyond ν = ±2, and prevented clear observation of superconductivity near charge neutrality or ν = ±1 [s:010][s:029]. Additionally, attempts at high-temperature annealing to improve interface quality risked relaxing the twist angle away from the magic angle, destroying the flat bands entirely [s:033]. The result was that the rich predicted phase diagram — with gapped states at every integer filling and multiple superconducting domes — remained only partially visible in transport data [s:009][s:029].

## 3. What Solution Worked

The authors fabricated hBN/tBLG/hBN/graphite stacks using "tear and stack" assembly followed by a mechanical squeezing process that removes trapped blisters and releases local strain without thermal annealing [s:007][s:033]. They deliberately chose a slightly larger twist angle (~1.2–1.3°) during assembly to compensate for relaxation risk, achieving a final device with θ ~ 1.10° and twist-angle variation Δθ < 0.02° over ~10 µm [s:008][s:033][s:041]. This unprecedented homogeneity revealed: (1) activated insulating gaps at all integer fillings ν = 0, ±1, ±2, ±3, ±4; (2) four distinct superconducting domes with T_c up to >3 K near ν = −2, plus new domes near ν = 0, ±1, and between ν = 1 and 2 [s:014]; and (3) Chern insulating signatures at ν = ±1 with a field-driven first-order phase transition at ν = −1 [s:022][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Fabrication with mechanical squeezing:** Exfoliated hBN, graphene, and graphite flakes were assembled via PC/PDMS "tear and stack," then mechanically squeezed to expel blisters and release strain — no annealing, preserving the twist angle [s:033].
2. **Twist-angle homogeneity verified:** Two-terminal conductance measurements between different contact pairs showed full-band density 4n₀ consistent to within Δθ < 0.02° across ~10 µm, confirming uniform flat-band structure [s:008][s:041].
3. **Correlated gaps at all integer fillings emerge:** With disorder suppressed, resistance peaks appeared at ν = 0, ±1, ±2, ±3, ±4, with activated temperature dependence (gap ~0.86 meV at CNP) confirming interaction-driven gaps rather than single-particle band gaps [s:009][s:010].
4. **Superconducting domes appear adjacent to insulators:** Dome-shaped zero-resistance regions flank the resistive peaks, with T_c > 3 K near ν = −2, T_c ~ 650 mK between ν = 1 and 2, and T_c ~ 140–160 mK near ν = 0 and ν = ±1 [s:014].
5. **BKT transition confirms 2D superconductivity:** At optimal doping of the ν = 0 to ν = 1 dome, V ∝ I³ power-law behavior yields T_BKT ~ 110 mK, consistent with T_c ~ 160 mK, confirming a Berezinskii–Kosterlitz–Thouless transition [s:016].
6. **Chern insulating behavior at ν = ±1:** Resistance-peak positions shift with magnetic field at slopes consistent with Chern number C = 1 (at ν = −1) and C = 2 (at ν = +1), indicating spin/valley symmetry-breaking with non-zero Berry curvature [s:022].
7. **First-order phase transition at ν = −1:** Above B⊥ ~ 3.6 T, a sharp hysteretic resistance jump signals a field-driven transition between correlated states with zero and non-zero Chern number [s:025][s:026][s:027].

## 5. Concrete Walkthrough / Core Equation

The key quantitative relationship is the moiré superlattice full-band density: 4n₀, where n₀ is the carrier density per moiré unit cell for one spin/valley flavor. The paper reports 4n₀ ~ ±3×10¹² cm⁻² corresponding to θ ~ 1.10° [s:008]. For small twist angles, the moiré unit cell area scales as A_moiré ∝ 1/sin²(θ/2), and the single-flavor density is n₀ = 1/A_moiré, so the full-band density for four-fold spin/valley degeneracy is 4n₀ = 4/A_moiré [s:004]. We verify that the reported 4n₀ value is consistent with the reported twist angle using the standard small-angle moiré formula [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Graphene lattice constant (nm) — standard value
a = 0.246  # nm

# Moiré unit cell area for small twist angle (nm²)
# A_moire = sqrt(3) * a^2 / (8 * sin^2(theta/2))
theta_deg = 1.10
theta_rad = np.radians(theta_deg)
A_moire = np.sqrt(3) * a**2 / (8 * np.sin(theta_rad / 2)**2)

# Carrier density per moiré unit cell (one spin/valley flavor)
n0 = 1 / A_moire  # nm^-2

# Convert to cm^-2: 1 nm^-2 = 1e14 cm^-2
n0_cm2 = n0 * 1e14

# Full-band density for 4-fold spin/valley degeneracy
four_n0_cm2 = 4 * n0_cm2

print(f"A_moire = {A_moire:.3f} nm²")
print(f"n0 = {n0_cm2:.3e} cm⁻²")
print(f"4n0 = {four_n0_cm2:.3e} cm⁻²")

# Verify: paper reports 4n0 ~ ±3×10^12 cm^-2 at theta ~ 1.10° [s:008]
assert abs(four_n0_cm2 - 3e12) / 3e12 < 0.15, \
    f"4n0 = {four_n0_cm2:.3e} cm⁻², expected ~3×10¹² cm⁻²"
```

## 6. Verification & Where It Breaks

The primary evidence for twist-angle homogeneity comes from consistent 4n₀ values extracted across multiple contact pairs (Δθ < 0.02°) [s:008][s:041]. The absence of Fraunhofer interference patterns in the superconducting state — which would indicate phase separation from twist-angle disorder — further confirms macroscopic phase coherence [s:017]. However, the approach has limits: residual inhomogeneity still obscures potential superconducting domes between ν = ±3 and ±4 [s:014]. The charge-neutrality gap (0.86 meV) is less robust against twist-angle disorder than the ν = ±2 gap, suggesting it may vanish in slightly less homogeneous samples [s:010]. The Chern insulating signatures at ν = ±1 are suggestive but not definitive — the authors could not resolve quantized R_xy or achieve zero R_xx as expected for a true Chern insulator [s:022]. The pairing mechanism for superconductivity remains unresolved: the domes appear adjacent to both symmetry-broken and non-symmetry-broken insulators, ruling out a simple DOS-peak-driven mechanism [s:030].
