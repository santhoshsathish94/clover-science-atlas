---
schema_version: '2.1'
id: ARXIV-1105.3136
kind: solved_problem
title: Magnetic imaging of shipwrecks
year: 2011
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: af142ae264480f5d24cca3b6b600c4d78de320b66ef34b49813ab03724d6fa2c
one_sentence_insight: Flat steel plates force induced magnetic dipoles tangential to their surface, so
  the shape and orientation of a shipwreck are encoded in the surface magnetic anomaly pattern.
the_trick: Boundary conditions at the steel-water interface redirect induced dipoles to lie tangentially
  to flat plate surfaces rather than along the Earth's field direction. This means the surface anomaly
  pattern depends on the plate's orientation and geometry, not just its location, allowing shape inference
  from magnetometer data alone.
counterfactual: If all ferromagnetic material were spherically symmetric, every induced dipole would align
  with the Earth's field and the surface anomaly would reduce to a single point-source dipole carrying
  no shape or orientation information.
enabling_conditions:
- Wreck consists of flat steel plates rather than spherically symmetric ferromagnetic bodies
- Boundary conditions at the steel-water interface are well-defined and enforce tangential dipole alignment
- Proton magnetometer surveys provide sufficient spatial resolution of surface anomaly data
- Induced magnetisation dominates over semi-permanent magnetisation in the regime of interest
problem_structure:
  objects: Ferromagnetic steel plates (rectangular, flat), induced magnetic dipole distributions on plate
    surfaces, Earth's magnetic field vector (magnitude and dip angle), surface magnetometer measurements
    on a 2D grid.
  unknown: Shape, orientation, depth, and material distribution (plate dimensions, effective thickness-permeability
    product t(μ_r − 1)) of the submerged wreck.
  constraints: Induced dipoles must lie tangentially to plate surfaces due to boundary conditions; anomaly
    decays as inverse cube of distance; semi-permanent magnetisation adds an unknown offset; Earth's field
    direction has shifted since construction.
  objective: Minimise χ² between observed surface magnetic anomaly data and the forward model prediction
    from a parameterised plate-geometry dipole distribution.
  regime: A scalar magnetic field measured at discrete surface points, produced by an unknown distributed
    ferromagnetic source at depth, with a known ambient background field direction; the source geometry,
    orientation, and material distribution are unknown.
  invariants: Total magnetic flux conservation; dipole field falls off as 1/r³; anomaly pattern is deterministic
    given plate geometry, orientation, depth, and magnetisation parameters.
failed_attempts:
- approach: Assume induced magnetisation aligns with the Earth's field direction (spherical-body assumption)
    and model the wreck as a single point dipole.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Under the spherical assumption every induced dipole points along the Earth's field, so
    the surface anomaly is fully determined by a single dipole at the wreck's location, yielding only
    total strength and field-aligned orientation — all information about shape and material layout is
    lost.
  span: s:024
- approach: Ignore plate boundary conditions and treat all ferromagnetic material as having dipoles parallel
    to the Earth's field regardless of geometry.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: In reality ship hulls consist of flat steel plates, and boundary conditions at the plate-water
    interface force induced dipoles to lie primarily tangential to the plate surface, making the dipole
    direction depend on the plate's unknown orientation a priori.
  span: s:020
- approach: Model semi-permanent magnetisation as negligible or as a known constant added to the induced
    component.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Semi-permanent magnetisation acquired during the ship's lifetime from vibration, wave
    motion, and construction stresses adds an unpredictable dipole component on top of the induced one,
    and for old wrecks the Earth's field direction has shifted significantly since construction, compounding
    uncertainty.
  span: s:028
operator_interface:
  requires:
  - A distributed source whose geometry is well-approximated by flat-plate or thin-shell sub-elements
  - Surface-level scalar field measurements sampled densely enough to resolve the anomaly gradient
  - Known or estimable ambient background field direction and magnitude
  - Source depth within range where anomaly signal exceeds noise floor (inverse-cube decay)
  produces:
  - A parametric geometric model (shape, orientation, depth, effective susceptibility) of the buried source
  - An orientation-invariant energy-distribution map highlighting material layout independent of dipole
    direction
  conflicts_with:
  - Source geometry is compact and near-spherical (dipole decomposition degenerates to single-point fit)
  - Unmodeled permanent magnetisation dominates over induced magnetisation
  - Source is fragmented or partially removed so no coherent geometric model exists
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'A distributed collection of boundary-condition-constrained dipoles on thin-shell sub-elements
    is fitted to observed surface field data by minimizing a chi-squared objective over geometric and
    material parameters, recovering source shape and orientation from the anisotropic anomaly pattern.

    '
  before_state: 'A scalar magnetic field measured at discrete surface points, produced by an unknown distributed
    ferromagnetic source at depth, with a known ambient background field direction; the source geometry,
    orientation, and material distribution are unknown.

    '
  obstacle: 'Under the naive isotropic-dipole assumption every induced dipole aligns with the ambient
    field, collapsing all shape information into a single point-source parameter; the true boundary conditions
    at a thin-shell interface force dipoles tangential to the surface, making dipole direction a function
    of unknown plate orientation, which renders the inverse problem underdetermined without a geometric
    parameterization.

    '
  transformation: 'Decompose the source into flat-plate sub-elements; impose boundary-condition-driven
    tangential dipole orientation on each sub-element; compute the predicted surface anomaly by superposition
    of dipole fields; minimize chi-squared between predicted and observed anomaly over plate geometry,
    orientation, depth, and effective susceptibility-thickness product; optionally compute the squared-anomaly
    energy map as an orientation-insensitive complementary image.

    '
  invariant_exploited: 'Boundary conditions at a high-permeability thin-shell interface force the induced
    magnetisation to lie tangentially to the surface rather than along the ambient field, so the anomaly
    pattern encodes the plate''s orientation — a symmetry-breaking constraint absent for isotropic bodies.

    '
  cost_paid: 'Requires a parametric geometric model of the source (plate decomposition), which is only
    valid for flat-plate or thin-shell geometries; chi-squared fitting over multiple geometric parameters
    is computationally non-trivial; semi-permanent magnetisation and temporal drift of the ambient field
    direction introduce unmodeled bias that cannot be removed by the fitting procedure alone.

    '
  preconditions:
  - Source is composed of flat or thin-shell ferromagnetic elements (not compact isotropic bodies)
  - Induced magnetisation dominates over permanent magnetisation
  - Ambient field direction and magnitude are known or estimable at measurement time
  - Source depth is shallow enough that the inverse-cube-decayed anomaly exceeds the noise floor
  failure_modes:
  - Unmodeled semi-permanent magnetisation adds an unknown dipole component that biases the fitted geometry
  - Temporal drift of the ambient field direction since the source was magnetised compounds orientation
    uncertainty
  - Fragmented or partially removed source has no coherent geometric model, making the fit underdetermined
  - Uniform-depth and uniform-magnetisation assumptions in direct inversion produce negative material
    regions, signalling model invalidity
  - High-coercivity materials retain permanent magnetisation with no reliable quantitative constitutive
    data, breaking the induced-only assumption
sources:
- id: ARXIV-1105.3136
  title: Magnetic imaging of shipwrecks
  url: https://arxiv.org/abs/1105.3136
solves:
- P-magnetic-imaging-of-shipwrecks
uses:
- boundary_condition_driven_dipole_decomposition
- chi_squared_parametric_model_fitting
- quadratic_energy_map_for_orientation_invariant_imaging
breaks_obstacle:
- isotropic_dipole_assumption_destroys_shape_information
- unknown_source_orientation_ill_posed_inverse
depends_on: []
combines_with:
- ARXIV-1611.09949
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 58.93
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-16
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A shipwreck's ferromagnetic steel distorts the Earth's magnetic field, and by modelling that distortion as a distribution of induced magnetic dipoles one can infer the wreck's shape, orientation, and material layout from surface magnetometer readings alone [s:002][s:015].
- **The Trick:** For flat steel plates the induced dipoles align tangentially to the plate surface rather than along the Earth's field, so the surface anomaly pattern encodes the plate's orientation — not just its location [s:020][s:022].
- **Counterfactual:** If all ferromagnetic material were spherically symmetric, every induced dipole would point along the Earth's field and the surface anomaly would carry no shape or orientation information beyond a single point-source dipole [s:016][s:024].

## 1. What Was the Problem?
Ferromagnetic shipwrecks on the seabed modify the Earth's magnetic field, and proton magnetometers towed behind a survey vessel can detect this anomaly at the surface [s:002][s:011]. Detection of a wreck's presence is therefore straightforward — a large ship can produce a signal of several thousand nT over a significant area [s:013]. The harder problem is interpretation: given a map of surface magnetic anomaly values, can one deduce the shape, orientation, and material distribution of the wreck below? [s:006]. This matters especially for wrecks that are mostly buried below the seabed or have collapsed, turned over, or been partially demolished [s:025]. The anomaly decreases as the inverse cube of distance, so fine detail is lost at range, and at large distances only a single net dipole remains [s:005][s:024].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The naive assumption is that induced magnetism in any ferromagnetic object aligns with the Earth's field direction, as it does for a spherically symmetric body [s:016]. Under that assumption the surface anomaly is fully determined by a single dipole at the wreck's location, yielding only total strength and orientation along the Earth's field — information about shape is lost [s:024]. In reality, ship hulls consist of flat steel plates, not spheres, and boundary conditions at the plate-water interface force induced dipoles to lie primarily tangential to the plate surface [s:020]. This means the dipole direction depends on the plate's orientation, which is unknown a priori [s:022]. A further complication is semi-permanent magnetisation acquired during the ship's lifetime from vibration, wave motion, and construction stresses, which adds an unpredictable dipole component on top of the induced one [s:028][s:031]. Without a model that accounts for plate geometry and boundary-condition-driven dipole orientation, fitting surface data to infer wreck shape is underdetermined.

## 3. What Solution Worked
The solution is to model the wreck as a collection of flat rectangular steel plates, compute the induced dipole distribution on each plate using the boundary conditions at the plate-water interface (dipoles tangential to the surface), and then evaluate the surface magnetic anomaly by summing contributions from all dipoles [s:020][s:015]. One then fits the model parameters — plate dimensions, orientation, depth, and effective thickness-permeability product $t(\mu_r - 1)$ — to the observed surface data by minimising $\chi^2$ [s:037]. A complementary analysis uses the surface anomalous magnetic energy distribution (the squared anomaly), which is less sensitive to dipole orientation and therefore tracks the underlying material distribution more closely [s:035]. For the wreck of the *Ystroom*, a model of an open-ended rectangular-cross-section tube (8 m wide, 3 m vertical, 40 m long, with $t(\mu_r - 1) = 10$ m) at 26 m depth successfully reproduced the observed surface anomaly pattern [s:040][s:041].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. The Earth's magnetic field (≈ 49 000 nT, dip angle ≈ 67° in Britain) induces magnetisation in the ferromagnetic steel of the wreck [s:010][s:009].
2. For a flat plate, boundary conditions at the steel-water interface require induced dipoles to lie tangentially to the plate, not along the Earth's field — a horizontal plate, for instance, has dipoles with no vertical component [s:020][s:021].
3. Each dipole's contribution to the surface anomaly is computed from the dipole field formula (Appendix A), and contributions from all dipoles are summed to produce a predicted anomaly map [s:015][s:008].
4. Model parameters (plate geometry, orientation, depth, $t(\mu_r - 1)$) are adjusted to minimise $\chi^2 = \sum (\text{data} - \text{model})^2 / \text{error}^2$ against the proton-magnetometer survey data [s:037].
5. The surface magnetic energy distribution (anomaly squared) is also computed; it is less orientation-sensitive and provides a clearer image of the material layout on the seabed [s:035][s:040].
6. The fitted model is validated by comparison with diver observations of the actual wreck on the seabed [s:007].

## 5. Concrete Walkthrough / Core Equation
Consider a single induced magnetic dipole at depth $z = 30$ m beneath a flat surface, with the Earth's field inclined at dip angle $\theta_d = 67°$ [s:016][s:018]. The dipole moment points along the Earth's field direction. The magnetic anomaly at a surface point $(x, y)$ is proportional to the second derivative of $1/r$, where $r = \sqrt{x^2 + y^2 + z^2}$ [s:008]. For a dipole $\mathbf{m} = m\,\hat{\mathbf{B}}$ with $\hat{\mathbf{B}} = (\cos\theta_d,\, 0,\, \sin\theta_d)$ (pointing downward and northward), the anomaly at $(x, y, 0)$ is:

$$\Delta B \propto \frac{3(\mathbf{m}\cdot\hat{\mathbf{r}})(\mathbf{m}\cdot\mathbf{r}) - m^2 r^2}{r^5}$$

where $\mathbf{r} = (x, y, -z)$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Parameters from spans [s:009], [s:016], [s:018]
z = 30.0          # depth in metres
theta_d = np.radians(67.0)  # dip angle

# Dipole direction (along Earth's field: northward + downward)
m_hat = np.array([np.cos(theta_d), 0.0, np.sin(theta_d)])  # unit vector

# Evaluate anomaly at a grid of surface points
def dipole_anomaly(x, y, z, m_hat):
    r_vec = np.array([x, y, -z])
    r = np.linalg.norm(r_vec)
    r_hat = r_vec / r
    m_dot_r = np.dot(m_hat, r_hat)
    return (3.0 * m_dot_r * m_dot_r - 1.0) / r**3

# At the point directly above the dipole (x=0, y=0)
anomaly_above = dipole_anomaly(0.0, 0.0, z, m_hat)

# At a point displaced northward (y = 32 m, as in span [s:017])
anomaly_north = dipole_anomaly(0.0, 32.0, z, m_hat)

# At a point displaced southward (y = -4 m, as in span [s:017])
anomaly_south = dipole_anomaly(0.0, -4.0, z, m_hat)

# The anomaly directly above should be positive (field enhanced)
assert anomaly_above > 0, "Anomaly above source must be positive"

# The anomaly northward should be negative (field reduced)
assert anomaly_north < 0, "Anomaly northward must be negative"

# The magnitude of the negative peak should be smaller than the positive peak
# (span [s:017]: minimum is ~12% of maximum magnitude)
assert abs(anomaly_north) < abs(anomaly_above), "Negative peak must be smaller than positive peak"

# Verify inverse-cube decay: anomaly at 2x distance should be ~1/8 of anomaly at 1x
a1 = dipole_anomaly(0.0, 0.0, z, m_hat)
a2 = dipole_anomaly(0.0, 0.0, 2*z, m_hat)
ratio = a2 / a1
assert abs(ratio - 1.0/8.0) < 1e-10, f"Inverse-cube law violated: ratio = {ratio}"

print("All assertions passed. Core dipole anomaly relation verified.")
```

## 6. Verification & Where It Breaks
The model was validated against real survey data from the wrecks of *Ystroom* and *Bouboulina* in Liverpool Bay, where diver observations of the seabed wreck provided ground truth for the fitted model [s:007][s:002]. The rectangular-tube model for *Ystroom* reproduced many features of the observed anomaly, including the spatial extent and the energy-distribution pattern [s:040][s:041]. However, the approach has clear limits. First, semi-permanent magnetisation — acquired during the ship's lifetime and possibly persisting on the seabed — adds an unknown dipole component that is not captured by induced magnetisation alone [s:028][s:031]. Second, for old wrecks the Earth's field direction has changed since construction (magnetic north shifted by ~19° in Liverpool between 1877 and 2011), compounding uncertainty [s:033]. Third, if the wreck has collapsed or been partially salvaged, no accurate geometric model of the material distribution exists, and the fitting becomes underdetermined [s:025]. Fourth, the assumption of uniform depth and uniform magnetisation direction — needed for direct inversion without a geometric model — can produce negative "material" regions, signalling that the assumption is invalid [s:027]. Finally, high-tensile steel retains permanent magnetisation longer than mild steel, and no reliable quantitative data exist for ship-building steel plates [s:032].
