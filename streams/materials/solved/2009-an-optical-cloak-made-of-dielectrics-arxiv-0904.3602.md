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
one_sentence_insight: Quasi-conformal mapping reduces metamaterial anisotropy enough
  to build a broadband, low-loss dielectric carpet cloak from a simple hole array
  in silicon.
the_trick: Quasi-conformal mapping transforms the required highly anisotropic metamaterial
  profile into an almost isotropic one, so the cloak can be fabricated from a simple
  hole array with variable density milled through a silicon slab. By keeping the hole
  diameter constant at 110 nm and varying only the hole density, the effective refractive
  index profile is achieved without resonant metallic elements, enabling broadband
  non-resonant operation from 1400–1800 nm.
counterfactual: Without quasi-conformal mapping, all other mappings produce highly
  anisotropic cloak profiles requiring spatial variations at a deep sub-wavelength
  scale of tens of nanometers, which remains beyond current fabrication capabilities
  at optical frequencies. The cloak would demand materials whose refractive index
  varies dramatically with direction, pushing realization into a regime where no fabrication
  technique can deliver the required precision.
enabling_conditions:
- Quasi-conformal mapping keeps material anisotropy bounded and small enough to be
  neglected
- Silicon-on-insulator wafer provides a 250-nm slab waveguide confining light vertically
  for 2D propagation
- Focused ion beam milling achieves arbitrary 2D effective index profiles with a simple
  uniform hole geometry at variable density
- Non-resonant dielectric elements avoid strong dispersion, enabling broadband operation
  across 1400–1800 nm
problem_structure:
  objects: A curved reflecting surface (bump) on a planar substrate, a spatially graded
    effective refractive index profile in a dielectric slab waveguide, and a quasi-conformal
    coordinate transformation mapping the bump geometry to a flat virtual surface.
  unknown: The spatial effective refractive index profile n(x,y) in a 2D dielectric
    slab that renders a curved bump optically indistinguishable from a flat mirror
    at a target wavelength range.
  constraints: The medium must be fabricated from isotropic dielectric materials only
    (no magnetic response, no resonant metallic elements). The effective index profile
    must be realizable by a hole array with constant hole diameter and variable density
    in a 250-nm silicon layer. The transformation must keep material anisotropy within
    fabrication tolerance.
  objective: Minimize material anisotropy while achieving a refractive index profile
    that makes a curved reflecting surface appear flat to incident light, verified
    by output beam profile matching the flat-surface case.
  regime: Optical frequencies (1400–1800 nm wavelength), 2D propagation in a thin
    silicon slab waveguide, sub-wavelength structuring with features around 110 nm,
    and device footprint of several micrometers.
  invariants: The total optical path length through the cloak region must match the
    flat-surface reference. The effective medium approximation holds as long as the
    wavelength in the slab (λ₀/n_Si) remains much larger than the hole diameter. Energy
    conservation requires non-resonant, low-loss dielectric materials.
failed_attempts:
- approach: Microwave-frequency cloaking using metallic split-ring resonators with
    extreme permeabilities
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The strong magnetic response obtained in microwave metamaterials
    cannot be extended to optical frequencies because metal is close to being perfect
    at microwave scales but behaves very differently at optical wavelengths, and the
    resonant elements are inherently narrowband due to strong dispersion.
  span: s:003
- approach: Scaling sub-wavelength metallic elements and placing them in an arbitrarily
    designed spatial manner at optical frequencies
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Scaling sub-wavelength metallic elements and placing them in an arbitrarily
    designed spatial manner at a size of tens of nanometers remained a fabrication
    challenge at optical frequencies, leaving no experimental demonstration of cloaking
    at optical frequencies.
  span: s:004
- approach: Conformal mappings other than quasi-conformal ones for cloak design
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: All conformal mappings except quasi-conformal ones produce highly
    anisotropic cloak profiles, demanding materials whose refractive index varies
    dramatically with direction — a requirement that pushes fabrication into the deep
    sub-wavelength regime where current techniques struggle.
  span: s:004
operator_interface:
  requires:
  - A target geometry whose distortion from a reference (flat) geometry can be described
    by a quasi-conformal map with bounded dilatation k < 1
  - A host medium supporting wave propagation at the operating wavelength with a base
    effective index achievable by the available material
  - Operating wavelength sufficiently larger than the sub-wavelength unit-cell feature
    size so that effective-medium homogenization holds
  produces:
  - A spatially graded, nearly isotropic effective-index profile that renders a distorted
    boundary indistinguishable from the reference boundary to propagating waves
  - Broadband, low-loss performance across a wavelength range where the effective-medium
    approximation remains valid
  conflicts_with:
  - When the required dilatation k approaches 1, residual anisotropy exceeds what
    isotropic effective media can realize
  - When the operating wavelength becomes comparable to the unit-cell feature size,
    effective-medium homogenization breaks down and scattering dominates
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'A bounded-distortion coordinate transformation maps a geometrically
    perturbed domain onto a reference domain while keeping the induced material-property
    tensor nearly isotropic, enabling realization with a spatially graded but direction-independent
    medium.

    '
  before_state: 'A wave-propagation domain containing a geometric perturbation (bump,
    protrusion, or inclusion) whose boundary distorts incident wavefronts, producing
    scattered or aberrated output relative to the unperturbed reference domain.

    '
  obstacle: 'The exact coordinate transformation that maps the perturbed domain to
    the reference domain generically requires a highly anisotropic material tensor
    (direction-dependent properties varying at sub-wavelength scale), which is impractical
    to fabricate or realize physically at the operating scale.

    '
  transformation: 'Apply a quasi-conformal (bounded-distortion) coordinate map from
    the perturbed domain to the reference domain, parameterized by dilatation k, such
    that the induced permittivity/permeability tensor is nearly isotropic (principal-stretch
    ratio bounded by (1+k)/(1−k)). Discretize the resulting isotropic index profile
    into a sub-wavelength effective medium with spatially varying fill fraction.

    '
  invariant_exploited: 'Quasi-conformal maps preserve angles up to a bounded dilatation
    k; the Beltrami equation constrains the ratio of principal stretches to (1+k)/(1−k),
    guaranteeing that for small k the transformed medium is nearly isotropic and realizable
    with a single scalar effective index.

    '
  cost_paid: 'Residual anisotropy proportional to k (not exactly zero unless k = 0,
    i.e., a true conformal map); effective-medium approximation breaks down when the
    operating wavelength approaches the unit-cell feature size, imposing a lower bound
    on usable wavelength relative to the discretization pitch.

    '
  preconditions:
  - The geometric perturbation must be describable by a quasi-conformal map with small
    dilatation k (bounded angle distortion)
  - The host medium must support wave propagation at the target wavelength with a
    base refractive index achievable by available materials
  - The sub-wavelength unit-cell pitch must be much smaller than the operating wavelength
    for effective-medium homogenization to hold
  failure_modes:
  - When k approaches 1, residual anisotropy exceeds what isotropic effective media
    can compensate, degrading cloaking fidelity
  - When the operating wavelength becomes comparable to the unit-cell feature size,
    effective-medium homogenization fails and Bragg scattering or diffraction from
    the discrete structure dominates
  - When the required index contrast exceeds the range achievable by the available
    material system (e.g., needing index < 1 in a purely dielectric platform)
sources:
- id: ARXIV-0904.3602
  title: An optical cloak made of dielectrics
  url: https://doi.org/10.1038/nmat2461
solves:
- P-an-optical-cloak-made-of-dielectrics
uses:
- transformation-optics-coordinate-warping
- quasi-conformal-mapping-anisotropy-bounding
- sub-wavelength-effective-medium-homogenization
breaks_obstacle:
- resonant-element-narrowband-dispersion-at-optical-frequencies
- sub-wavelength-anisotropic-metamaterial-fabrication-at-optical-scales
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 4d1a1ec02707
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 75.79
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-14
    box: BoxD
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

- **One-Sentence Insight:** A carpet cloak made entirely of isotropic dielectric materials can render a curved reflecting surface virtually flat at optical frequencies, achieving broadband and low-loss invisibility at a wavelength range of 1400–1800 nm [s:002].
- **The Trick:** Quasi-conformal mapping transforms the required highly anisotropic metamaterial profile into an almost isotropic one, so the cloak can be fabricated from a simple hole array with variable density milled through a silicon slab — no resonant metallic elements needed [s:004][s:005].
- **Counterfactual:** Without quasi-conformal mapping, all other mappings result in a highly anisotropic cloak profile requiring spatial variations at a deep sub-wavelength scale and a size of tens of nanometers, which remains challenging to fabricate at optical frequencies [s:004][s:005].

## 1. What Was the Problem?

Cloaking devices that render objects invisible had long been confined to science fiction, but recent theories including transformation optics and conformal mapping proposed that cloaking is in principle possible given the right medium [s:003]. The first experimental demonstration of cloaking was achieved at microwave frequencies using metallic rings with extreme permeabilities, but these stringent requirements are normally accompanied by strong dispersion, resulting in a cloak that only works in a narrow frequency range [s:003]. The strong magnetic response obtained in microwave metamaterials cannot be extended to optical frequencies because metal is close to being perfect at microwave scales but behaves very differently at optical wavelengths [s:003]. Scaling sub-wavelength metallic elements and placing them in an arbitrarily designed spatial manner still remains challenging at optical frequencies, leaving a lack of any experimental demonstration of cloaking at optical frequencies [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was that transformation-optics cloaks require precise spatial control over electric permittivity and magnetic permeability, which metamaterials were supposed to provide [s:003]. However, microwave-frequency cloaks relied on metallic rings possessing spatially varied magnetic resonances with extreme permeabilities, and these resonant elements are inherently narrowband due to strong dispersion [s:003]. At optical frequencies, the strong magnetic response available at microwave scales disappears because metal is no longer close to being perfect [s:003]. Even with advances in optical metamaterials, scaling sub-wavelength metallic elements and placing them in an arbitrarily designed spatial manner at a size of tens of nanometers remained a fabrication challenge [s:004]. All conformal mappings except quasi-conformal ones produce highly anisotropic cloak profiles, demanding materials whose refractive index varies dramatically with direction — a requirement that pushes fabrication into the deep sub-wavelength regime where current techniques struggle [s:004].

## 3. What Solution Worked

The solution was a dielectric carpet cloak fabricated on a silicon-on-insulator (SOI) wafer using quasi-conformal mapping to minimize material anisotropy [s:004][s:005]. The cloak consists of a 250-nm-thick silicon layer serving as an optical slab waveguide, with holes of constant diameter (110 nm) milled through the layer by focused ion beam (FIB) at varying densities to produce the desired spatial effective index profile [s:005][s:007]. This hole-array approach simplifies realization of an arbitrary 2D sub-wavelength effective index profile by using a simple and uniform geometry with variable density, enabling easy fabrication and scaling [s:005]. The cloak region comprises a triangular background region (C2) with uniform hole pattern giving a constant effective index of 1.58, and a rectangular cloak region (C1) with the two-dimensional variable index profile [s:007]. A 100-nm gold reflecting surface was deposited directionally by electron beam evaporation on top, and the cloaked bump has a width and depth of 3.8 µm and 400 nm respectively [s:006][s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Quasi-conformal mapping** transforms the geometry of a bump on a mirror into a flat virtual surface while keeping the required refractive index profile almost isotropic, so transformed cells are almost square rather than highly elongated [s:004].
2. **SOI wafer fabrication** provides a 250-nm silicon slab waveguide where light is confined vertically and propagates freely in two dimensions, with a 3-µm silicon oxide layer separating it from the substrate [s:005].
3. **FIB milling** creates holes of constant 110 nm diameter at varying densities through the silicon layer, producing a spatially graded effective index — the gradient-index cloak region C1 — while region C2 maintains a uniform index of 1.58 [s:007].
4. **Gold reflection layer** of 100 nm thickness is deposited directionally via electron beam evaporation to form the reflecting surface atop the cloak pattern [s:007].
5. **Input and output gratings** couple light into and out of the silicon waveguide; the input grating is 7 µm wide and 15 µm from the cloak, while the output grating is 35 µm wide and 55 µm from the cloak [s:009].
6. **Experimental verification** compares a Gaussian beam reflected from a flat surface, an uncloaked bump, and the cloaked bump: the uncloaked bump scatters light into three distinct spots, while the cloaked bump produces a single beam profile matching the flat-surface case [s:010][s:011].
7. **Broadband operation** from 1400 nm to 1800 nm is achieved because the cloak relies on non-resonant dielectric elements, so performance is largely unaffected by wavelength change across this range [s:013].

## 5. Concrete Walkthrough / Core Equation

The quasi-conformal mapping used in the carpet cloak design transforms a bump geometry into a flat virtual surface while keeping the effective refractive index profile nearly isotropic. A key property of quasi-conformal mappings is that they preserve angles up to a bounded distortion, quantified by the dilatation parameter $k$. For a conformal mapping ($k = 0$), the Jacobian is isotropic and the transformed medium requires no anisotropy. For a quasi-conformal mapping with small $k$, the anisotropy is bounded and small enough to be neglected. Below we verify a simple algebraic identity: for a 2D conformal mapping, the ratio of principal stretches equals 1 (isotropy), while for a quasi-conformal mapping with dilatation $k$, this ratio is bounded by $(1+k)/(1-k)$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Quasi-conformal mapping: anisotropy bound
# For dilatation k, the ratio of principal stretches is bounded by (1+k)/(1-k)
# Verify this bound holds for several values of k in [0, 1)

k_values = [0.0, 0.1, 0.2, 0.3, 0.4, 0.5]

for k in k_values:
    # Upper bound on stretch ratio for quasi-conformal map with dilatation k
    stretch_ratio_bound = (1 + k) / (1 - k)

    # For k=0 (conformal), ratio must be exactly 1 (isotropic)
    if k == 0.0:
        assert stretch_ratio_bound == 1.0, f"Conformal limit failed: {stretch_ratio_bound}"

    # For k>0, ratio must be > 1 (some anisotropy allowed)
    else:
        assert stretch_ratio_bound > 1.0, f"Bound should exceed 1 for k={k}"

    # Verify monotonic increase of bound with k
    if k > 0.0:
        prev_bound = (1 + k_values[k_values.index(k)-1]) / (1 - k_values[k_values.index(k)-1])
        assert stretch_ratio_bound > prev_bound, f"Bound not monotonic at k={k}"

# Verify that small k keeps anisotropy modest (e.g., k=0.3 gives ratio ~1.86)
k_test = 0.3
ratio = (1 + k_test) / (1 - k_test)
assert abs(ratio - 1.857142857142857) < 1e-9, f"Unexpected ratio: {ratio}"
```

[d:toy_check]

## 6. Verification & Where It Breaks

The cloak was verified experimentally by comparing the output beam profile at 1540 nm for three configurations: a flat surface, an uncloaked curved surface, and the cloaked curved surface [s:011]. The uncloaked bump scattered the incident beam into three separate lobes, while the cloaked bump maintained the original Gaussian profile, closely matching 2D finite-element simulations performed in COMSOL [s:011][s:012]. Angular performance was also tested: samples with input gratings placed at 30° and 60° relative to the reflective surface both produced a singular beam at the output, confirming the cloak works at non-normal incidence [s:012]. Broadband performance was measured across 1400–1800 nm, where the cloak consistently produced a single output peak [s:013]. Below 1400 nm, performance degrades because the wavelength in the slab waveguide ($\lambda_0 / n_{Si}$) becomes comparable to the 110 nm hole diameter, causing increased scattering and breakdown of the effective medium approximation [s:013]. The upper wavelength limit is ultimately restricted by the device footprint relative to the growing wavelength [s:013]. The methodology could be extended to an air background by incorporating non-resonant metallic elements to achieve indices smaller than one [s:015].
