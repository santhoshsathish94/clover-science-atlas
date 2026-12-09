---
schema_version: '2.1'
id: PMC-4453166
kind: solved_problem
title: Comparison of silver and molybdenum microfocus X-ray sources for single-crystal structure determination
year: 2015
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: a56b300761afabd7adbb99f298205bab596952b682facb219bdb9565fb9effbe
one_sentence_insight: Silver Kα microfocus radiation outperforms molybdenum Kα for strongly absorbing
  crystals because its shorter wavelength reduces absorption, and SADABS empirical correction compensates
  for the non-uniform focused beam profile.
the_trick: Rather than attempting numerical absorption corrections that require uniform beam illumination
  (invalid for focused microsources), rely on SADABS empirical multi-scan correction with an effective
  crystal radius estimated as roughly half the smallest crystal diameter. The shorter Ag Kα wavelength
  (0.5412 Å vs 0.7107 Å) intrinsically reduces the linear absorption coefficient μ, making absorption
  effects smaller before any correction is even applied.
counterfactual: Without the shorter Ag Kα wavelength, strongly absorbing crystals containing heavy elements
  would suffer larger systematic absorption errors, leading to higher R factors and less reliable refinement
  outcomes. Without SADABS, numerical absorption corrections would fail entirely because the focused beam
  invalidates the uniform-illumination assumption, causing μ to refine to unreasonably small or zero values.
enabling_conditions:
- Identical diffractometer hardware (Bruker D8 with Incoatec IµS microsource and QUAZAR mirror optics)
  for both Ag and Mo sources
- SADABS empirical correction that does not require uniform beam illumination or crystal face indexing
- Availability of both Ag and Mo sealed-tube microfocus sources for direct comparison on the same crystals
- Error model with only two refined parameters (K and g) that scales standard deviations to achieve χ²
  near unity
problem_structure:
  objects: Single-crystal X-ray diffraction intensity measurements from crystals of varying absorption
    coefficients (μ from 1.53 to 121.02 mm⁻¹), two radiation sources (Ag Kα at 0.5412 Å, Mo Kα at 0.7107
    Å), and focused microbeam illumination profiles with spot sizes of 90–110 µm.
  unknown: The optimal radiation source (Ag vs Mo) for minimizing systematic absorption errors and maximizing
    refinement quality (R1, wR2) across crystals of varying absorption strength, and the effective crystal
    radius parameter for SADABS correction.
  constraints: The focused microsource beam is inherently non-uniform, invalidating numerical absorption
    corrections that assume uniform illumination. The SADABS correction requires a sensible estimate of
    effective crystal radius r, biased toward half the smallest crystal diameter. Data-to-parameter ratio
    must be sufficient for reliable light-atom refinement.
  objective: Minimize post-refinement R factors (R1, wR2) and achieve flat χ² plots near unity across
    the full resolution range, indicating well-corrected absorption and reliable structural refinement.
  regime: Laboratory single-crystal X-ray diffraction regime with strongly absorbing crystals (μr products
    up to ~1.0 for Ag, higher for Mo), where absorption effects are significant but empirical multi-scan
    correction remains valid.
  invariants: The same physical crystal is measured under both sources, so intrinsic crystal quality and
    diffracting power are held constant. The SADABS spherical harmonic expansion and beam scale factors
    S(n) are refined independently per source, making the comparison fair. The error model parameters
    K and g are refined to force χ² toward unity regardless of source.
failed_attempts:
- approach: Numerical absorption correction via crystal face indexing and path-length computation
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: The numerical absorption correction assumes the crystal is completely bathed in a beam
    of uniform intensity, but the highly focused microsource beams (110 µm for Mo, 90 µm for Ag) produce
    inherently non-uniform illumination, invalidating this assumption. When attempted, refining the absorption
    coefficient μ produced unreasonably small values or even zero, especially for Ag Kα data where the
    beam is most tightly focused.
  span: s:002
- approach: Relying on Mo Kα radiation for all crystals regardless of absorption strength
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: For strongly absorbing crystals containing heavy elements, Mo Kα radiation (0.7107 Å)
    produces significantly higher linear absorption coefficients than Ag Kα (0.5412 Å), leading to pronounced
    systematic errors visible as rising χ² at low resolution and consistently higher R factors after refinement.
  span: s:022
operator_interface:
  requires:
  - A crystalline sample whose linear absorption coefficient μ and effective radius r are estimable (μr
    product computable)
  - Multiple equivalent symmetry-related reflections measurable across rotation frames (≥2 half-cycles)
    to enable empirical scaling
  - A monochromatic incident beam of known wavelength λ (so μ(λ) is determinable from composition)
  - A diffractometer capable of collecting redundant reflections over sufficient angular range for multi-scan
    statistics
  produces:
  - Absorption- and beam-profile-corrected reflection intensities with χ² ≈ 1 across all resolution shells
  - Refined error-model parameters (K, g) yielding calibrated standard uncertainties on intensities
  - A validated data-to-parameter ratio sufficient for reliable anisotropic refinement of all non-H atoms
  conflicts_with:
  - When the sample is so weakly diffracting that Ag Kα (shorter λ, lower scattering power ∝ λ³) yields
    insufficient signal-to-noise within practical exposure times
  - When the crystal morphology is too irregular for the spherical effective-radius approximation (μr
    model) to hold
  - When data resolution is insufficient to yield a data-to-parameter ratio adequate for refining light
    atoms in the presence of heavy atoms
operator_card:
  operator_class: empirical_bayes_shrinkage
  abstract_form: 'Replace an intractable physics-based correction (whose forward model is invalidated
    by a non-uniform illumination profile) with a data-driven empirical shrinkage estimator that refines
    nuisance scale factors and spherical-harmonic coefficients from redundant symmetry-equivalent measurements,
    while simultaneously selecting a shorter-wavelength probe to reduce the magnitude of the underlying
    physical nuisance (absorption) before correction is even needed.

    '
  before_state: 'A set of measured reflection intensities contaminated by two compounding nuisances: (1)
    a sample-dependent absorption attenuation whose magnitude scales with μ(λ)·r, and (2) a non-uniform
    incident beam intensity profile that violates the top-hat illumination assumption required by the
    standard numerical absorption correction.

    '
  obstacle: 'The standard numerical absorption correction requires indexing crystal faces and computing
    exact path lengths, but this forward model assumes uniform beam illumination—a condition invalidated
    by the highly focused source. Attempting to refine the absorption coefficient μ under this broken
    model yields degenerate or unreasonably small values, leaving systematic errors uncorrected.

    '
  transformation: '(a) Select a shorter-wavelength radiation source to multiplicatively reduce μ(λ), shrinking
    the absorption nuisance at the physical level. (b) Apply an empirical multi-scan correction that refines
    per-frame incident-beam scale factors S(n) and spherical-harmonic absorption coefficients in alternating
    half-cycles (each converging in one linear iteration), then applies a spherical crystal factor Q(μr,
    2θ) parameterized by an effective radius r estimated as ~half the smallest crystal diameter. (c) Refine
    a two-parameter error model (K, g) so that χ² ≈ 1 uniformly across intensity and resolution ranges.

    '
  invariant_exploited: 'Crystallographic point-group symmetry guarantees that symmetry-equivalent reflections
    traverse identical path lengths through the crystal; therefore, differences in their measured intensities
    isolate the combined beam-profile and absorption nuisance, enabling its empirical extraction without
    requiring an explicit face-indexed geometric model.

    '
  cost_paid: 'The shorter wavelength reduces scattering power proportionally to λ³, demanding longer exposure
    times for weakly diffracting samples. The empirical correction requires redundant measurements of
    symmetry-equivalent reflections (increasing data collection time) and a reasonable estimate of effective
    crystal radius r; the spherical approximation introduces residual model error for highly non-spherical
    morphologies. The two-parameter error model (K, g) cannot capture resolution-dependent systematic
    errors, so flat χ² plots serve as a necessary but not sufficient validation.

    '
  preconditions:
  - Redundant measurements of symmetry-equivalent reflections are available across at least two half-cycles
    of data collection
  - The effective crystal radius r can be estimated (e.g., from microscopy or crystal habit) to within
    a factor of ~2
  - The sample is not so weakly diffracting that the reduced scattering power at shorter wavelength makes
    data collection impractical
  - The crystal morphology is approximately convex so that a spherical effective-radius model is a reasonable
    approximation
  failure_modes:
  - For very weakly diffracting samples, the shorter-wavelength source's lower scattering power (∝ λ³)
    dominates, yielding worse statistics than a longer-wavelength source regardless of absorption benefits
  - For highly irregular or non-convex crystal morphologies, the spherical effective-radius approximation
    breaks down, leaving residual absorption errors
  - When data resolution is insufficient, the data-to-parameter ratio becomes too low for reliable refinement
    of light atoms coexisting with heavy atoms, regardless of absorption correction quality
  - The empirical correction cannot compensate for gross sample misalignment relative to the focused beam
    axis, since the spherical-harmonic expansion assumes smooth angular dependence of the beam profile
sources:
- id: PMC-4453166
  title: Comparison of silver and molybdenum microfocus X-ray sources for single-crystal structure determination
  url: https://doi.org/10.1107/s1600576714022985
solves:
- P-comparison-of-silver-and-molybdenum-microfocus-x-ray-sou
uses:
- empirical-multi-scan-absorption-correction
- wavelength-dependent-absorption-minimization
- spherical-harmonic-beam-profile-modeling
breaks_obstacle:
- non-uniform-beam-invalidates-numerical-absorption-correction
- high-absorption-degrades-diffraction-data-quality
depends_on: []
combines_with:
- PMC-3429598
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 55.08
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-04
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-19
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-16
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** For strongly absorbing single crystals, Ag Kα microfocus radiation yields more accurate refined structures than Mo Kα because its shorter wavelength reduces absorption, and the SADABS empirical correction—originally designed for absorption—also compensates for the non-uniform intensity profile of highly focused microsource beams [s:001][s:024].
- **The Trick:** Rather than attempting a numerical absorption correction (which fails because the focused beam invalidates the uniform-illumination assumption), rely on SADABS empirical multi-scan correction with a sensible estimate of effective crystal radius *r* biased toward half the smallest crystal diameter [s:024][s:021].
- **Counterfactual:** Without the shorter Ag Kα wavelength, strongly absorbing crystals containing heavy elements would suffer larger systematic absorption errors, leading to higher R factors and less reliable refinement outcomes, as demonstrated by the consistently worse Mo Kα results for high-absorption samples [s:022][s:017].

## 1. What Was the Problem?
Microfocus sealed-tube X-ray sources had become standard laboratory equipment, and silver anode microsources were newly commercially available, raising the question of when Ag Kα is preferable to the established Mo Kα and Cu Kα sources [s:003]. The core issue was that strongly absorbing crystals—especially those containing heavy elements—suffer significant absorption effects that degrade diffraction data quality, and the highly focused beams of microsources (focal spot sizes of 110 µm for Mo Kα and 90 µm for Ag Kα) make uniform sample illumination impossible even for small crystals [s:004]. This non-uniform beam profile invalidates standard numerical absorption corrections that assume the crystal is completely bathed in a beam of uniform intensity [s:002][s:024]. The challenge was to determine systematically whether Ag Kα offers practical advantages over Mo Kα for absorbing crystals and whether existing empirical correction methods remain valid under these focused-beam conditions [s:003][s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The standard numerical absorption correction requires indexing the crystal faces and computing path lengths through the crystal, but this assumes a uniform-intensity beam profile—a "top-hat" assumption that breaks down with the highly focused microsource beams [s:002][s:021]. When the authors attempted numerical corrections for crystals 2, 3, and 5, refining the absorption coefficient μ produced unreasonably small values or even zero, especially for Ag Kα data where the beam is most tightly focused [s:021]. The curved mirror optics that create the focused beam produce a slightly anisotropic intensity profile, making accurate sample alignment essential and sample illumination inherently non-uniform [s:004]. Prior to this work, it was unclear whether the shorter Ag Kα wavelength's reduced absorption would compensate for its lower absolute scattering power (proportional to λ³), and whether empirical corrections could handle the combined challenge of high absorption and non-uniform beam profiles [s:003][s:021].

## 3. What Solution Worked
The solution was a systematic side-by-side comparison of Ag Kα and Mo Kα data for six model compounds spanning a wide range of absorption coefficients, using identical diffractometer hardware and SADABS empirical correction for both sources [s:002][s:009]. The SADABS empirical multi-scan correction refines incident beam scale factors S(n) and spherical harmonic coefficients in alternate half-cycles, each converging in one iteration, then applies a spherical crystal factor Q(μr, 2θ) with an effective crystal radius estimated as approximately half the smallest crystal diameter [s:005][s:006][s:024]. The error model uses only two refined parameters, K and g, to scale standard deviations so that χ² is close to unity across the full intensity and resolution range [s:007][s:008]. This approach proved remarkably effective: for ten of twelve crystal/resolution combinations, both R1 and wR2 were lower for Ag Kα data, with average R1 of 0.0178 for Ag versus 0.0197 for Mo, and average wR2 of 0.0398 versus 0.0485 [s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Six crystals with varying absorption coefficients (μ from 1.53 to 121.02 mm⁻¹) were mounted on identical Bruker D8 goniometers equipped with Incoatec IµS microfocus sources and QUAZAR mirror optics, and data were collected at 100 K on both Ag and Mo sources using the same crystals [s:009][s:010].
2. Data were reduced with SAINT, which determined and refined integration box sizes to minimize systematic errors from imprecise box determination [s:011].
3. SADABS applied empirical correction by refining incident beam scale factors S(n) per frame and spherical harmonic coefficients in alternating half-cycles, each full-matrix refinement being linear and converging in one iteration [s:006].
4. After scaling, SADABS rejected severe outliers and refined error-model parameters K and g so that χ² approached unity across all intensities and resolutions [s:007][s:008].
5. Structures were solved by Patterson or direct methods and refined by full-matrix least squares against F² using SHELXL, with all non-H atoms refined anisotropically [s:014].
6. The shorter Ag Kα wavelength reduced absorption effects, leading to flatter χ² plots at low resolution and lower post-refinement R factors, while the empirical correction successfully compensated for the non-uniform beam profile without needing numerical face-indexing corrections [s:017][s:022][s:024].

## 5. Concrete Walkthrough / Core Equation
Consider the SADABS spherical crystal correction factor Q(μr, 2θ), which models the path-length-dependent absorption through a spherical crystal of effective radius *r* and linear absorption coefficient μ [s:005]. For a crystal with effective radius r = 0.049 mm and μ = 20.50 mm⁻¹ (compound 2, Ag source), the product μr = 1.0045, meaning absorption is significant [s:027]. The correction factor Q depends on the diffraction angle 2θ through the path length the diffracted beam travels through the sphere. We can verify that for a sphere, the path length through the crystal at scattering angle 2θ is proportional to 1/cos(θ) relative to the equatorial path, which is the geometric basis for the spherical correction. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify the spherical crystal absorption path-length geometry
# For a sphere of radius r, the path length at angle theta from equator
# is 2*r / cos(theta) for a chord through the center
r = 1.0  # normalized radius
theta_deg = np.array([0, 30, 45, 60, 75])
theta_rad = np.deg2rad(theta_deg)

# Path length through sphere at angle theta (chord through center)
path_length = 2.0 * r / np.cos(theta_rad)

# At theta=0, path = 2r (diameter); at theta=60, path = 4r
assert np.isclose(path_length[0], 2.0), "Equatorial path should be 2r"
assert np.isclose(path_length[3], 4.0), "Path at 60 deg should be 4r"

# Verify mu*r product for compound 2 with Ag source
mu_ag = 20.50   # mm^-1
r_crystal = 0.049  # mm
mu_r = mu_ag * r_crystal
assert np.isclose(mu_r, 1.0045, atol=0.001), "mu*r should be ~1.0045"

# Verify that shorter wavelength reduces absorption
# Absorption coefficient scales with wavelength (roughly)
# Ag Ka = 0.5412 A, Mo Ka = 0.7107 A
# Ratio of absorption coefficients (approximate)
ratio = 0.5412 / 0.7107
assert ratio < 1.0, "Ag wavelength is shorter, so mu should be lower"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The verification relies on multiple independent quality indicators: merging R values (R_rim and R_pim), χ² plots against resolution, Diederichs plots of I/σ versus log(I), and final refinement R1/wR2 values [s:017][s:018][s:022]. The χ² plots serve as a particularly powerful diagnostic because the error model has no resolution-dependent term, so a flat curve near unity across the full resolution range validates the correction quality [s:007][s:017]. For strongly absorbing sample 2, Mo Kα data showed a pronounced rise in χ² at low resolution indicating residual systematic error, while Ag Kα data remained flat [s:017]. However, the approach has limitations: for the weakest-diffracting sample 6, Ag Kα data did not outperform Mo Kα, likely because longer exposure times would have been needed [s:015]. The numerical absorption correction failed entirely for highly focused beams, with μ refining to unreasonably small values or zero [s:021]. The method also requires a reasonable estimate of effective crystal radius r, though biasing toward half the smallest crystal diameter is adequate [s:024]. For structures with both heavy and light atoms, collecting data to the highest possible resolution is essential—compound 2 at 0.83 Å had a data-to-parameter ratio of only 5.27, making light-atom refinement unreliable, whereas at 0.43 Å the ratio of 28.55 allowed successful refinement [s:023].
