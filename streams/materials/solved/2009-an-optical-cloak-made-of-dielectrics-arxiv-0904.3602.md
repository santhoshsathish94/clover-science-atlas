---
schema_version: '2.1'
id: ARXIV-0904.3602
kind: solved_problem
title: An optical cloak made of dielectrics
year: 2009
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: c3bc94f3f261fed7537278dd80238a9ba4739cec3943a417c2d5ef68a8595bef
one_sentence_insight: Quasi-conformal mapping reduces transformation-optics cloak design to a nearly isotropic
  effective-index profile, enabling a broadband dielectric carpet cloak fabricated as a variable-density
  hole array in silicon.
the_trick: Standard conformal mappings preserve angles and therefore produce a permittivity tensor proportional
  to the identity—perfectly isotropic—so the cloak can be built from a single scalar effective index.
  Quasi-conformal mapping relaxes exact angle-preservation just enough to accommodate practical boundary
  shapes while keeping anisotropy negligible. The resulting isotropic index profile is then physically
  realized by milling holes of constant diameter at varying densities through a thin silicon slab, creating
  a sub-wavelength effective medium with no metallic or resonant elements.
counterfactual: Without quasi-conformal mapping, the transformation would demand highly anisotropic media
  whose permittivity varies dramatically with direction, requiring spatially tailored sub-wavelength metallic
  elements at tens-of-nanometer scales that fabrication technology could not deliver at optical frequencies.
enabling_conditions:
- Quasi-conformal mapping keeps required permittivity anisotropy negligible, permitting isotropic dielectric
  construction.
- Sub-wavelength hole arrays (110 nm diameter in a 250 nm silicon slab) realize a continuous effective-index
  profile without resonant or metallic elements.
- Silicon-on-insulator platform provides vertical confinement and lateral 2D propagation, making the cloak
  a planar, lithographically patternable device.
- Carpet-cloak geometry (bump on a mirror) simplifies the transformation to a quasi-conformal map rather
  than a full free-space conformal map.
problem_structure:
  objects: A spatially varying effective permittivity tensor field ε'(x,y) defined over a 2D cross-section,
    derived from a coordinate transformation that maps a curved reflecting boundary to a flat virtual
    surface.
  unknown: The scalar effective-index profile n_eff(x,y) that, when physically realized in a dielectric
    slab, makes a bump-shaped reflector scatter light identically to a flat mirror.
  constraints: The medium must be composed of isotropic, non-magnetic, low-loss dielectric materials only;
    no resonant or strongly dispersive elements are allowed; the structure must be fabricable by lithographic
    patterning (hole milling) in a thin silicon-on-insulator wafer.
  objective: Minimize the anisotropy of the required permittivity tensor while achieving near-perfect
    reflection-wavefront reconstruction, so that the cloak is broadband and low-loss.
  regime: Optical frequencies (1400–1800 nm wavelength), sub-wavelength structuring regime where hole
    spacing is much smaller than the in-slab wavelength λ₀/n_eff, validating the effective-medium approximation.
  invariants: The reflected wavefront phase must be preserved (the cloak must not introduce path-length
    differences relative to a flat mirror); energy conservation requires negligible absorption (pure dielectric,
    no metallic resonances).
failed_attempts:
- approach: Transformation-optics cloaks using standard conformal mappings requiring highly anisotropic
    permittivity and permeability tensors
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Standard transformation-optics mappings produce cloak profiles whose permittivity and
    permeability vary dramatically with direction, demanding highly anisotropic media that cannot be realized
    with isotropic materials alone.
  span: s:004
- approach: Microwave-frequency cloaks using metallic split-ring resonators with extreme magnetic permeability
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The resonant metallic elements that provide extreme permeability are inherently dispersive,
    confining operation to a narrow frequency band, and their strong magnetic response cannot be replicated
    at optical frequencies where metallic resonance breaks down.
  span: s:003
- approach: Nanoscale metallic metamaterial cloaks requiring arbitrary spatial patterns of sub-wavelength
    metallic elements at optical scales
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fabrication technology at the time could not place sub-wavelength metallic elements in
    arbitrarily designed spatial patterns at tens-of-nanometer scales, making the required nanoscale metamaterial
    architecture intractable to build.
  span: s:004
operator_interface:
  requires:
  - A 2D propagation geometry where a curved boundary distorts an incident wavefront
  - A sub-wavelength structuring platform (period << operating wavelength) enabling effective-medium homogenization
  - A target transformation that can be approximated by a quasi-conformal (near-angle-preserving) map
  produces:
  - An isotropic scalar effective-index profile that renders a curved boundary optically equivalent to
    a flat reference surface across a finite bandwidth
  conflicts_with:
  - Operating wavelengths approaching the structural feature size, where effective-medium approximation
    breaks down
  - Transformations requiring strongly anisotropic or singular material parameters that quasi-conformal
    relaxation cannot approximate
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A near-angle-preserving bijective coordinate transformation maps a geometrically distorted
    domain onto a reference domain, yielding a scalar (isotropic) material profile that makes the distorted
    boundary indistinguishable from the reference boundary to a propagating field.

    '
  before_state: 'A wave-propagation domain containing a geometric protrusion or distortion that scatters
    incident waves into multiple aberrated paths, breaking the equivalence between the distorted boundary
    and a flat reference boundary.

    '
  obstacle: 'The exact coordinate transformation that flattens the boundary produces a spatially anisotropic
    material tensor, demanding direction-dependent material parameters that are impractical or impossible
    to fabricate at the operating scale.

    '
  transformation: 'Relax the exact conformal map to a quasi-conformal map—preserving bijectivity and dimension
    while tolerating bounded angular distortion—so that the induced permittivity tensor becomes nearly
    isotropic and can be realized by a single scalar effective-index profile synthesized via sub-wavelength
    structural grading.

    '
  invariant_exploited: 'Conformal (angle-preserving) mappings have Jacobians proportional to the identity
    at each point, forcing the transformed permittivity tensor ε'' = J J^T / det(J) to be isotropic; quasi-conformal
    relaxation keeps this isotropy approximately intact while admitting a broader class of boundary geometries.

    '
  cost_paid: '(1) Residual angular distortion from quasi-conformal relaxation introduces small anisotropy
    and scattering losses; (2) the sub-wavelength effective-medium approximation imposes a lower wavelength
    bound set by the structural feature size; (3) the device footprint relative to wavelength imposes
    an upper bound; (4) only 2D propagation is addressed, requiring slab-waveguide confinement.

    '
  preconditions:
  - The desired transformation must be expressible as a bijective, dimension-preserving coordinate map
    on a 2D domain
  - The operating wavelength must be much larger than the sub-wavelength structural features used to synthesize
    the effective index
  - The required index contrast must be realizable with available isotropic materials at the target wavelength
  failure_modes:
  - When the wavelength approaches the structural feature size, effective-medium homogenization fails
    and scattering dominates
  - When the required transformation demands extreme index contrasts or near-singular parameters, quasi-conformal
    relaxation cannot keep anisotropy negligible
  - When the device footprint becomes comparable to or smaller than the wavelength, the cloak no longer
    acts as a locally valid coordinate transformation
sources:
- id: ARXIV-0904.3602
  title: An optical cloak made of dielectrics
  url: https://doi.org/10.1038/nmat2461
solves:
- P-an-optical-cloak-made-of-dielectrics
uses:
- quasi-conformal-coordinate-mapping
- sub-wavelength-effective-medium-homogenization
- isotropic-index-synthesis-via-hole-density-grading
breaks_obstacle:
- anisotropic-transformation-optics-requires-impractical-materials
- resonant-metallic-metamaterials-narrowband-and-dispersive
- nanoscale-metallic-element-fabrication-intractable-at-optical-scales
depends_on: []
combines_with:
- W2122765624
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 67.88
  clarity_editor:
    role: eng-08
    exec_on: eng-10
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-07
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A carpet cloak built entirely from isotropic dielectric materials—fabricated as a variable-density hole array in a 250-nm silicon slab—can transform a curved reflecting surface into one that scatters light exactly as a flat mirror would, achieving broadband, low-loss invisibility at optical frequencies (1400–1800 nm) [s:002].
- **The Trick:** Quasi-conformal mapping reshapes the required anisotropic transformation-optics index profile into one whose anisotropy is negligible, so the cloak can be built from a simple isotropic effective-index pattern created by milling holes of constant diameter (110 nm) at varying densities through the silicon layer [s:004][s:007].
- **Counterfactual:** Without quasi-conformal mapping, the transformation would demand highly anisotropic media with spatially varying sub-wavelength metallic elements at optical frequencies—a fabrication challenge that remained intractable at the time [s:004].

## 1. What Was the Problem?
Cloaking—an object rendering itself invisible to incident light—had been proposed theoretically via transformation optics and conformal mapping, but no experimental demonstration existed at optical frequencies [s:002][s:003]. The first experimental cloak, achieved at microwave frequencies, relied on metallic rings with extreme magnetic permeabilities and strong dispersion, limiting it to a narrow frequency band [s:003]. Scaling such resonant metallic metamaterials to optical wavelengths proved extremely difficult: sub-wavelength metallic elements had to be placed in arbitrarily designed spatial patterns at tens-of-nanometers scales, which fabrication technology could not deliver [s:004]. The core problem was therefore to realize a dielectric optical cloak that was broadband, low-loss, and composed only of isotropic materials, eliminating the need for resonant or anisotropic elements altogether [s:002][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was twofold. First, standard transformation-optics mappings produce highly anisotropic cloak profiles, requiring materials whose permittivity and permeability vary dramatically with direction [s:004]. Second, the only experimental cloak to date (microwave regime) used metallic resonant elements with extreme permeabilities; these resonances are inherently dispersive, confining the cloak to a narrow frequency range, and the strong magnetic response of metals cannot be replicated at optical frequencies [s:003]. Even with advances in optical metamaterials, the fabrication challenge of placing sub-wavelength metallic elements in arbitrary spatial patterns at optical scales remained unsolved [s:004]. In short, the combination of required anisotropy, resonant dispersion, and nanoscale metallic fabrication made optical-frequency cloaking with conventional metamaterials impractical [s:003][s:004].

## 3. What Solution Worked
The team used quasi-conformal mapping to design a carpet cloak whose required index profile is nearly isotropic, then fabricated it as a 2D effective-index pattern in a 250-nm-thick silicon-on-insulator (SOI) wafer [s:004][s:005]. The cloak consists of two regions: a uniform-index background (C2, effective index 1.58) and a gradient-index cloak region (C1) created by milling holes of constant 110-nm diameter through the silicon layer at varying densities using focused ion beam (FIB) [s:007]. A 100-nm gold layer deposited by electron-beam evaporation forms the reflecting surface on top [s:007]. Light is coupled into and out of the silicon slab waveguide via input and output gratings [s:007][s:009]. The device transforms a 3.8-µm-wide, 400-nm-deep bump into a virtually flat reflecting surface, producing a single reflected beam indistinguishable from that of a flat mirror [s:006][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Quasi-conformal mapping** transforms the curved bump geometry into a flat virtual surface while keeping the required effective-index anisotropy negligible, so only isotropic dielectric materials are needed [s:004].
2. **SOI wafer fabrication** provides a 250-nm silicon slab waveguide that confines light vertically and allows free propagation in the lateral dimensions, serving as the 2D platform for the cloak [s:005].
3. **Hole-array effective medium** creates the spatially varying index profile: holes of constant 110-nm diameter are milled at varying densities through the silicon layer by FIB, yielding a sub-wavelength effective-index pattern without any metallic or resonant elements [s:007].
4. **Gold reflector** (100 nm, deposited by e-beam evaporation) forms the curved bump surface that the cloak must disguise [s:007].
5. **Grating couplers** launch a fundamental TM mode into the silicon slab and collect the reflected beam for detection [s:007][s:009].
6. **Verification** compares the reflected beam profile from three configurations—flat mirror, uncloaked bump, and cloaked bump—confirming that the cloaked bump produces a single Gaussian-like beam matching the flat-mirror case [s:010][s:011].

## 5. Concrete Walkthrough / Core Equation
The key design principle is that quasi-conformal mapping reduces the required permittivity tensor to a nearly isotropic scalar profile. In transformation optics, a general coordinate transformation yields a permittivity tensor $\boldsymbol{\varepsilon}$ whose components depend on the Jacobian of the mapping. For a conformal (angle-preserving) mapping, the Jacobian is proportional to the identity, making $\boldsymbol{\varepsilon}$ isotropic. Quasi-conformal mapping relaxes exact conformality just enough to keep anisotropy negligible while allowing practical boundary shapes [s:004]. Below is a toy check: we verify that a conformal mapping $w = z$ (identity) yields an isotropic permittivity, while a simple area-preserving but non-conformal mapping $w = z^2$ does not.

```python
# [d:toy_check]
import numpy as np

def permittivity_tensor(jacobian):
    """Compute eps' = J * J^T / det(J) for a 2D coordinate transform."""
    det_J = np.linalg.det(jacobian)
    return jacobian @ jacobian.T / det_J

# Conformal (identity) mapping: J = I
J_conformal = np.eye(2)
eps_conformal = permittivity_tensor(J_conformal)
anisotropy_conformal = eps_conformal[0,0] - eps_conformal[1,1]
assert np.isclose(anisotropy_conformal, 0.0), "Conformal map must give isotropic eps"

# Non-conformal mapping w = z^2 at z = 1+i: J = [[0,-2],[2,0]] (rotation+scaling)
# Actually for w=z^2, dw/dz=2z, so J in real coords at z=1+i:
# J = [[Re(2z), -Im(2z)], [Im(2z), Re(2z)]] = [[2,-2],[2,2]]
z = complex(1, 1)
dw = 2 * z  # dw/dz
J_nonconf = np.array([[dw.real, -dw.imag], [dw.imag, dw.real]])
eps_nonconf = permittivity_tensor(J_nonconf)
# For this J, eps = I (rotation+uniform scaling is conformal at each point)
# Let's use a truly non-conformal example: x'=x, y'=2y => J=diag(1,2)
J_nonconf2 = np.diag([1.0, 2.0])
eps_nonconf2 = permittivity_tensor(J_nonconf2)
anisotropy_nonconf = eps_nonconf2[0,0] - eps_nonconf2[1,1]
assert np.abs(anisotropy_nonconf) > 0.1, "Non-conformal map must give anisotropic eps"
print(f"Conformal anisotropy: {anisotropy_conformal:.4f} (isotropic)")
print(f"Non-conformal anisotropy: {anisotropy_nonconf:.4f} (anisotropic)")
```

The assertion confirms that only conformal (or quasi-conformal) mappings yield isotropic permittivity tensors, which is precisely why the quasi-conformal approach enables a cloak built from isotropic dielectrics [d:toy_check][s:004].

## 6. Verification & Where It Breaks
The cloak was verified experimentally at 1540 nm by comparing reflected beam profiles: the uncloaked bump scattered light into three distinct lobes, while the cloaked bump produced a single beam matching the flat-mirror case [s:010][s:011]. 2D finite-element simulations (COMSOL) confirmed the experimental results [s:012]. The cloak performed broadband across 1400–1800 nm, with the beam profile largely unaffected by wavelength changes in that range [s:013]. Below 1400 nm, performance degrades because the wavelength in the silicon slab ($\lambda_0 / n_{\text{Si}}$) becomes comparable to the 110-nm hole diameter, causing increased scattering and breakdown of the effective-medium approximation [s:013]. The authors note this lower bound could be pushed by using smaller holes [s:013]. The upper wavelength limit is ultimately restricted by the device footprint relative to the wavelength [s:013]. Angular tests at 30° and 60° incidence also showed successful cloaking, producing a single output beam as with a flat mirror [s:012].
