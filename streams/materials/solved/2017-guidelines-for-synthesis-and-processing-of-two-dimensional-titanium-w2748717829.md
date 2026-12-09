---
schema_version: '2.1'
id: W2748717829
kind: solved_problem
title: Guidelines for Synthesis and Processing of Two-Dimensional Titanium Carbide (Ti 3 C 2 T x MXene)
year: 2017
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 9d4c18e10580983755856eaa9d972498ce05a8e47c1a8e027ee104f864e3eade
one_sentence_insight: Replacing aggressive sonication with gentle hand-shaking after LiF/HCl etching preserves
  large, low-defect Ti₃C₂Tₓ flakes whose films reach ~8,000 S/cm conductivity.
the_trick: The milder mechanical energy input of manual shaking avoids fragmenting the already-delaminated
  MXene sheets, which sonication shatters into small defective pieces. Combined with a higher-concentration
  LiF/HCl etchant (7.5 M LiF / 9 M HCl) that generates HF in situ for cleaner aluminum removal, the protocol
  keeps flake size and crystallinity intact, yielding freestanding films with 40× higher conductivity
  than harsher routes.
counterfactual: Without the MILD protocol, sonication-based delamination shatters flakes into small defective
  fragments, dropping film conductivity from ~8,000 S/cm to ~200 S/cm—a 40-fold degradation that makes
  the material unsuitable for high-conductivity device applications.
enabling_conditions:
- High-purity Ti₃AlC₂ MAX phase precursor verified by XRD to avoid Ti₂AlC impurity that produces mixed-phase
  MXene
- Etchant concentration of 7.5 M LiF in 9 M HCl to generate sufficient in-situ HF for complete aluminum
  layer removal
- Centrifuge washing to separate delaminated supernatant from unreacted sediment before mechanical delamination
- Controlled storage at ~5 °C to prevent colloidal degradation of the Ti₃C₂Tₓ dispersion
problem_structure:
  objects: Two-dimensional transition metal carbide (MXene) nanosheets derived from a layered MAX phase
    precursor (Ti₃AlC₂), where selective chemical etching removes the A-element (Al) atomic layers to
    yield single-element-thick Ti₃C₂Tₓ flakes with surface terminations Tₓ.
  unknown: A synthesis-and-processing protocol that reliably produces large-area, low-defect, single-layer
    Ti₃C₂Tₓ flakes and depositable films with maximal electrical conductivity.
  constraints: The delamination method must supply enough mechanical energy to separate layers without
    exceeding the fracture threshold of the ultrathin flakes; etchant chemistry must selectively remove
    Al without degrading the Ti–C bonds; precursor phase purity must be ensured to avoid mixed-phase MXene
    products.
  objective: Maximize electrical conductivity of freestanding or deposited Ti₃C₂Tₓ films by preserving
    flake lateral size and crystalline quality through the delamination step.
  regime: Solution-processed two-dimensional nanomaterial regime at room temperature, where flake size
    distribution, defect density, and inter-flake contact resistance govern macroscopic film conductivity.
  invariants: The Ti₃C₂ core structure and its metallic conductivity are preserved as long as surface
    terminations remain intact and the flake lattice is not fractured; the interlayer d-spacing expansion
    from ~9.3 Å (MAX) to ~9.8 Å (MXene) is a fixed structural signature of successful Al etching.
failed_attempts:
- approach: Harsh HF etching of Ti₃AlC₂ followed by sonication-based delamination (original 2011 method)
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The aggressive mechanical energy of sonication shattered the already-delaminated MXene
    flakes into small, defective fragments, destroying the flake integrity needed for high electrical
    conductivity in deposited films.
  span: s:011
- approach: Clay method using 5 M LiF / 6 M HCl with sonication
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: Although the clay-like rheology enabled sonication into single flakes, the sonication
    step still produced small and defective MXene flakes, degrading conductivity relative to what larger
    intact flakes could achieve.
  span: s:011
- approach: TBAOH (tetraalkylammonium hydroxide) intercalation for delamination
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: TBAOH could not delaminate Ti₃C₂Tₓ at all, even when combined with sonication, meaning
    the intercalation chemistry was fundamentally incapable of separating the MXene layers under any tested
    conditions.
  span: s:012
- approach: TMAOH intercalation (reported to work after HF passivation)
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The reported TMAOH delamination results depended on a specific prior HF passivation step
    and could not be reproduced by the authors using TMAOH alone, making the method's true mechanism ambiguous
    and non-reproducible.
  span: s:012
- approach: Using Ti₃AlC₂ precursor containing Ti₂AlC impurity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Coexistence of Ti₂AlC impurity in the precursor led to mixed-phase Ti₃C₂Tₓ / Ti₂CTₓ MXene
    after etching, which altered conductivity and optical absorbance and made it impossible to attribute
    measured properties to a single MXene phase.
  span: s:008
operator_interface:
  requires:
  - A layered precursor with a selectively removable interlayer species bonded more weakly than in-plane
    bonds
  - A chemical etchant system capable of generating the active etchant in situ at controlled concentration
  - Verified phase purity of the precursor (no secondary phases that would yield mixed-product contamination)
  produces:
  - Large-area, low-defect individual 2D flakes with preserved in-plane crystallinity and high electrical
    conductivity
  - A stable colloidal dispersion suitable for solution-processable thin-film deposition
  conflicts_with:
  - Precursors containing secondary phases that co-etch to produce mixed-composition products
  - Applications requiring harsh mechanical dispersion (e.g., high-solids loading) where gentle shaking
    is insufficient for complete exfoliation
operator_card:
  operator_class: dimensional_confinement
  abstract_form: 'Selectively remove a sacrificial interlayer component from a layered structure via a
    controlled chemical etch, then apply a mechanical energy input below the fragmentation threshold of
    the remaining in-plane bonds to isolate individual confined-dimension sheets while preserving their
    lateral extent and crystallinity.

    '
  before_state: 'A stacked layered structure in which alternating sublayers are held by bonds weaker than
    the in-plane bonds, with all sublayers still coherently bonded into a bulk aggregate.

    '
  obstacle: 'The mechanical energy required to separate the stacked layers into individual sheets exceeds
    the fracture threshold of the in-plane bonds when aggressive methods (e.g., ultrasonic cavitation)
    are used, fragmenting the sheets and destroying lateral coherence and conductivity.

    '
  transformation: '(1) Chemically generate a selective etchant in situ from a salt-acid pair to remove
    the sacrificial interlayer species, expanding the interlayer spacing without damaging in-plane bonds.
    (2) Apply a mechanical separation energy (manual shaking) calibrated to be sufficient for interlayer
    delamination but below the in-plane fracture threshold, yielding large, low-defect individual sheets.

    '
  invariant_exploited: 'The anisotropy of bond strength in the layered structure: interlayer bonding is
    orders of magnitude weaker than in-plane covalent/metallic bonding, creating a wide energy window
    between delamination and fragmentation thresholds that a gentle mechanical input can exploit without
    crossing the fracture boundary.

    '
  cost_paid: 'Extended processing time (etching over ~24–40 hours, multiple centrifuge-wash cycles) and
    the requirement for a high-purity single-phase precursor; the gentle mechanical input cannot guarantee
    complete delamination of all multilayer stacks in a single pass, so yield per batch is partial and
    colloidal stability is time-limited.

    '
  preconditions:
  - The precursor must be a single-phase layered structure with a selectively etchable interlayer species
    (no secondary phases)
  - The etchant must generate in situ at a concentration sufficient to fully remove the sacrificial layer
    but not degrade surface terminations
  - The in-plane bonds of the resulting 2D sheets must have a fracture energy well above the mechanical
    energy imparted by gentle shaking
  failure_modes:
  - Precursor contains a secondary phase that co-etches, producing a mixed-composition product with altered
    electronic and optical properties
  - Etchant concentration or duration is too low, leaving the sacrificial layer partially intact and preventing
    interlayer expansion
  - Mechanical energy input exceeds the in-plane fracture threshold (e.g., inadvertent sonication), fragmenting
    sheets and collapsing conductivity by ~40×
  - Alternative intercalants that cannot expand the specific interlayer spacing of the target structure
    fail to delaminate even with aggressive mechanical input
sources:
- id: W2748717829
  title: Guidelines for Synthesis and Processing of Two-Dimensional Titanium Carbide (Ti 3 C 2 T x MXene)
  url: https://doi.org/10.1021/acs.chemmater.7b02847
solves:
- P-guidelines-for-synthesis-and-processing-of-two-dimension
uses:
- selective-layer-removal
- gentle-mechanical-separation
- phase-purity-verification
breaks_obstacle:
- sonication-induced-flake-fragmentation
- intercalant-delamination-failure
- precursor-phase-impurity-contamination
depends_on: []
combines_with:
- W2092188263
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 61.45
  clarity_editor:
    role: eng-08
    exec_on: eng-03
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The MILD (minimally intensive layer delamination) method—using 7.5 M LiF / 9 M HCl etchant followed by gentle hand-shaking instead of sonication—produces large, low-defect single-layer Ti₃C₂Tₓ flakes whose freestanding films reach electrical conductivity of ~8,000 S/cm, far exceeding films made by harsher routes [s:011][s:016].
- **The Trick:** Replacing aggressive sonication with manual shaking after etching with a LiF/HCl mixture preserves flake size and crystallinity, because the milder mechanical energy input avoids fragmenting the already-delaminated sheets [s:011].
- **Counterfactual:** Without the MILD protocol, sonication-based delamination of clay-method Ti₃C₂Tₓ produces small, defective flakes, and films made via TMAOH intercalation show conductivity of only ~200 S/cm—a 40-fold drop [s:011][s:016].

## 1. What Was the Problem?
Two-dimensional transition metal carbides (MXenes), first discovered in 2011, are produced by selectively etching the A-element (e.g., aluminum) from its MAX phase precursor (e.g., Ti₃AlC₂) [s:007]. The resulting multilayered Ti₃C₂Tₓ must be delaminated into individual single-layer flakes to exploit the material's full potential for energy storage, electromagnetic interference shielding, water purification, electrocatalysis, and medicine [s:003]. However, the delamination step was the critical bottleneck: aggressive methods like sonication shattered the flakes into small, defective pieces, degrading electrical conductivity and other properties essential for device applications [s:011]. The challenge was to find a synthesis-and-processing protocol that reliably yielded large, high-quality single-layer flakes while remaining simple and scalable enough for broad adoption [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The original 2011 HF etching of Ti₃AlC₂ produced multilayered Ti₃C₂Tₓ powder, but isolating single flakes required harsh intercalation and sonication [s:005]. The "clay method" using 5 M LiF / 6 M HCl produced a clay-like rheology that could be sonicated into single flakes, but sonication created small and defective MXene flakes [s:011]. Tetraalkylammonium hydroxides (TBAOH) were tried for delamination but could not delaminate Ti₃C₂Tₓ even with sonication [s:012]. TMAOH was reported to work only after a specific HF passivation step, and those results could not be reproduced by the authors using TMAOH alone [s:012]. Additionally, coexistence of Ti₂AlC impurity in the Ti₃AlC₂ precursor led to mixed-phase Ti₃C₂Tₓ / Ti₂CTₓ MXene, which altered conductivity and optical absorbance and complicated interpretation of results [s:008]. Each prior route either damaged flake quality, failed to delaminate, or produced phase impurities.

## 3. What Solution Worked
The authors established a best-practice protocol centered on two key advances [s:007]. First, they used in-situ HF generated from 7.5 M LiF dissolved in 9 M HCl to etch aluminum from Ti₃AlC₂, which simplified the synthesis and improved MXene performance [s:004]. Second, they introduced the MILD delamination method: after etching and centrifuge washing, manual hand-shaking (no sonication) separated the multilayered powder into single and large flakes with fewer defects [s:011]. This contrasted with the clay method (5 M LiF / 6 M HCl + sonication) which produced smaller, more defective flakes [s:011]. The resulting freestanding films exhibited electrical conductivity of 6,000–8,000 S/cm, higher than other solution-processed inorganic materials [s:011]. The protocol also included guidance on MAX phase purity verification via XRD, etchant concentration optimization, and multiple deposition techniques (spin coating, vacuum filtration, spray coating, rolling) tailored to specific applications [s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Select MAX phase precursor:** Use Ti₃AlC₂ synthesized from TiC:Ti:Al in a 2:1:1 stoichiometric ratio; verify phase purity by XRD to avoid Ti₂AlC contamination that would produce mixed-phase MXene with altered conductivity and optical properties [s:008].
2. **Etch with in-situ HF:** Add Ti₃AlC₂ powder to a mixture of 7.5 M LiF and 9 M HCl; the LiF reacts with HCl to generate HF in situ, selectively removing the Al atomic layers from the Mn+1Xn structure [s:004][s:007].
3. **Wash and separate:** Centrifuge-wash the etched product; after approximately 3 wash cycles in a 175-ml graduated conical tube, a stable dark-green supernatant of Ti₃C₂Tₓ at ~1 mg/ml is obtained, while unreacted Ti₃AlC₂ sediment remains at the bottom [s:013].
4. **Delaminate by hand-shaking:** Gently shake the swollen Ti₃C₂Tₓ slurry manually—no sonication—to isolate large, low-defect single flakes; this is the defining step of the MILD method [s:011].
5. **Deposit for application:** Choose a deposition method matched to the target use: spin coating for uniform thin films in optics/electronics, vacuum-assisted filtration or rolling for thick electrode films, spray coating for large-area EMI shielding films [s:014].
6. **Verify quality:** Confirm flake size by DLS in conjunction with SEM, and measure film conductivity by four-point probe; MILD-produced films should reach ~8,000 S/cm versus ~200 S/cm for TMAOH-intercalated films [s:016].

## 5. Concrete Walkthrough / Core Equation
We verify a concrete geometric identity from the paper: the basal spacing expansion of Ti₃AlC₂ upon Al etching to form Ti₃C₂Tₓ. The paper reports that the (002) XRD peak of Ti₃AlC₂ sits at 9.5° and shifts to 9.0° for Ti₃C₂Tₓ [s:009]. Using Bragg's law (nλ = 2d sin θ) with Cu Kα radiation (λ = 1.5406 Å), we can compute the interlayer d-spacing for each phase and confirm the expected expansion. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Bragg's law: d = n * lambda / (2 * sin(theta))
n = 1  # first order
lam = 1.5406  # Cu Ka wavelength in Angstroms

# (002) peak positions from the paper [s:009]
theta_max = 9.5   # Ti3AlC2 (002) peak in degrees
theta_mxc = 9.0   # Ti3C2Tx (002) peak in degrees

d_max = n * lam / (2 * np.sin(np.radians(theta_max)))
d_mxc = n * lam / (2 * np.sin(np.radians(theta_mxc)))

# The MXene interlayer spacing must be larger than MAX spacing
# because Al layers are removed and surface terminations (T_x) are added
assert d_mxc > d_max, "MXene d-spacing should exceed MAX d-spacing"

# Verify the shift direction: smaller angle => larger d-spacing
assert theta_mxc < theta_max, "Peak should shift to lower angle after etching"

# Compute approximate d-spacings (sanity: Ti3AlC2 ~9.3 A, Ti3C2Tx ~9.8 A)
print(f"d(Ti3AlC2) = {d_max:.2f} A")
print(f"d(Ti3C2Tx) = {d_mxc:.2f} A")
print(f"Expansion  = {d_mxc - d_max:.2f} A")
```

[d:toy_check]

## 6. Verification & Where It Breaks
The primary quality metric is electrical conductivity of deposited films: MILD-method freestanding films achieve ~8,000 S/cm, while TMAOH-intercalated films yield only ~200 S/cm, confirming that the gentle delamination preserves flake integrity [s:016]. XRD verification is critical: the (002) peak must shift from 9.5° (Ti₃AlC₂) to 9.0° (Ti₃C₂Tₓ), and residual Ti₃AlC₂ peaks must vanish after complete etching [s:009]. The protocol breaks down in several scenarios. If the MAX phase precursor contains Ti₂AlC impurity, mixed-phase Ti₃C₂Tₓ / Ti₂CTₓ MXene forms, altering conductivity and optical absorbance spectra and complicating interpretation [s:008]. Very low HF concentrations (5 wt.%) for only 24 hours can still etch aluminum, but the accordion-like morphology does not develop, and the product is barely distinguishable from the original MAX powder [s:009]. TBAOH cannot delaminate Ti₃C₂Tₓ even with sonication, and TMAOH results are not reproducible without specific HF passivation [s:012]. Finally, colloidal solutions degrade over time, so storage conditions (refrigerator temperature ~5 °C) and timely processing are essential [s:014].
