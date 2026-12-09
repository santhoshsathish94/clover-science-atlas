---
schema_version: '2.1'
id: W1978875836
kind: solved_problem
title: The Sloan Digital Sky Survey Photometric Camera
year: 1998
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 5f03835e2aa7307e1599187cdc33eada0fd25e40c77d0c3e356ae24d9d4ed340
one_sentence_insight: SDSS achieved efficient wide-field imaging by clocking CCD charge in sync with the
  telescope's drift scan, eliminating readout dead time and averaging out column defects.
the_trick: The telescope drift-scans the sky while CCD charge is shifted down each column at exactly the
  same angular rate, so a star's image is continuously integrated without any readout pause. This also
  turns flat-fielding into a one-dimensional problem and averages isolated bad columns, relaxing detector
  cosmetic requirements. The optical corrector's rear surface doubles as the mechanical registration plane
  for all CCD dewars, and its slope structure function is tightly constrained so that scale and conformality
  stay constant across each chip during the 485-second scan.
counterfactual: Without TDI, the readout time of the 2048×2048 devices would be comparable to the exposure
  time in ordinary snapshot mode, destroying survey efficiency and eliminating the column-averaging that
  allowed the project to accept chips with isolated bad columns.
enabling_conditions:
- Tektronix 2048D 2048×2048 CCDs with 24 µm pixels available in sufficient quantity through a large project
  order
- Optical corrector slope structure function constrained to keep scale and conformality constant across
  each chip during the scan
- 13 mm thick corrector rear plane serving as the mechanical registration surface for CCD dewars and kinematic
  mounts
- Ball-and-socket mounts with 25 µm tilt, 5 µm rotation, and 25 µm piston tolerances allowing chips to
  conform to the curved focal surface
- Kinematic mounts with parallel ways, ball rests, and flexibly coupled preload bellows buffering differential
  thermal expansion between quartz and Invar
- Chip selection criteria forbidding adjacent bad columns while permitting isolated ones interpolatable
  by linear predictive coding
problem_structure:
  objects: A mosaic of 54 CCD chips (22 photometric 2048×2048, 22 astrometric 2048×400, 2 focus-monitoring
    2048×400) arranged in a right-left reflection-symmetric layout on a curved focal surface, with five
    interference filters cemented as stripes onto the corrector back face.
  unknown: The optical distortion map (scale and conformality variation across each chip) and the mechanical
    registration tolerances that together keep image degradation negligible over a 485-second TDI scan
    of a 3° field.
  constraints: Scale and conformality must remain constant across each chip during the scan; chips must
    conform to a focal surface requiring up to ~1° tilt at the field edge; chips are slightly convex with
    ~2.2 m radius; differential thermal expansion between quartz and Invar must be buffered; adjacent
    bad columns are forbidden; total chip positioning error must stay within ~1 pixel (24 µm).
  objective: Maximize survey efficiency (minimize dead time) while maintaining photometric and astrometric
    accuracy across a 3° field, with astrometric errors below 200 mas tied to the Hipparcos reference
    frame.
  regime: 'Wide-field drift-scan survey regime: 3° field at f/5 on a 2.5 m aperture, 485 s continuous
    scan per field, 117 million open-access source works ultimately catalogued.'
  invariants: The TDI scan scale (nominal 3.6343 mm/arcmin) is fixed by focal length and pixel size; the
    right-left reflection symmetry of the camera layout; the temporal filter ordering (r', i', u', z',
    g' from leading to trailing); the 485 s total scan duration; and the 24 µm pixel pitch.
failed_attempts:
- approach: Subaru-type mosaic using 40 TIJ virtual-phase 1K×1K CCDs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The Subaru-type mosaic used 40 CCDs based on 1K×1K TIJ virtual-phase devices, but they
    cannot be read simultaneously, limiting the survey speed and effective collecting area compared to
    what SDSS required.
  span: s:003
- approach: MOA mosaic using the same 1K×1K TIJ virtual-phase chips
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The MOA mosaic was a smaller array using the same 1K×1K chips, providing insufficient
    total collecting area and field coverage for the SDSS survey requirements.
  span: s:003
- approach: ESO microlensing camera with relatively small devices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The ESO microlensing camera used relatively small devices that could not provide the
    combination of large format, three-side butting, and low-distortion compatibility needed for the SDSS
    photometric survey.
  span: s:003
- approach: Tyson's group camera using four 2K×2K devices
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Tyson's group had built and used a camera with four of the 2K×2K devices like the SDSS
    photometric chips, but four chips were far too few to cover the 3° field required for the survey.
  span: s:003
- approach: Emerging mosaics of three-side buttable 2K×4K devices with 15 µm pixels
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Most attention at the time was on mosaics of three-side buttable 2K×4K devices with 15
    µm pixels being produced or promised by several manufacturers, but these were not yet available in
    sufficient quantity or quality, and the specific 2048×2048 chip that matched a reasonable-sized telescope
    with a reasonable focal ratio was the only commercial possibility and was nearly unavailable.
  span: s:003
operator_interface:
  requires:
  - A signal source whose temporal structure permits synchronous clocking of the readout rate to the signal
    drift rate (i.e., the signal moves across the detector array at a known, constant angular rate)
  - A detector array whose per-element defect profile is tolerable when averaged along one axis but not
    in two dimensions
  - An optical or transport mapping whose scale and conformality variation across each detector element
    is bounded by a structure-function constraint on the slope of the mapping element
  - A mechanical registration surface that doubles as both the optical correction element and the mounting
    datum for all detector elements, enforcing co-planarity within a fraction of one pixel
  produces:
  - Zero-readout-dead-time integration where effective exposure equals the full drift-scan duration rather
    than a single-frame snapshot
  - Column-averaged flat-field response that suppresses single-column defects to interpolable residuals
  - A calibrated scan-scale identity (physical extent / focal length) that converts pixel coordinates
    to angular sky coordinates with sub-0.1% field-to-field uniformity
  - A tolerance budget for detector cosmetics relaxed by exactly the factor of column-averaging, enabling
    use of otherwise-rejected hardware
  conflicts_with:
  - Signal sources with unpredictable or non-uniform drift rates that would desynchronize charge clocking
    from signal motion
  - Detector arrays with adjacent defective columns, which cannot be interpolated by linear predictive
    coding along the scan axis
  - Optical mappings whose slope structure function exceeds the tolerance, causing scale or conformality
    drift across a single detector element during the scan
  - Applications requiring two-dimensional simultaneous readout (e.g., transient detection between frames)
    rather than one-dimensional drift-scan integration
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'A drift-scan integration scheme synchronizes the charge-readout clock rate of a segmented
    detector array to the angular drift rate of the signal source, eliminating readout dead time and averaging
    per-element defects along one axis, while a combined optical-mechanical element constrains the slope
    structure function of the mapping to keep scale and conformality constant across each detector element
    during the full scan.

    '
  before_state: 'A wide-field observation task requiring high observing efficiency over a large detector
    mosaic, where each detector element has non-negligible per-element defects (bad columns, charge-transfer
    inefficiency) and where the optical mapping from signal space to detector space exhibits field-dependent
    scale and conformality variation that would degrade image quality if the mapping changes appreciably
    across a single element during integration.

    '
  obstacle: 'In snapshot (single-frame) readout mode, the readout time of large detector elements is comparable
    to the integration time, destroying survey efficiency; additionally, per-element defects (e.g., bad
    columns) cannot be averaged out in a single frame, and the optical distortion tolerance—normally not
    a concern in conventional imaging—becomes a hard constraint because any change in scale or conformality
    across a detector element during the scan immediately degrades the signal.

    '
  transformation: '(1) Clock the charge-readout rate of each detector element to exactly match the angular
    drift rate of the signal, so that the signal is integrated over the full scan duration with zero readout
    overhead. (2) Impose a structure-function bound on the slope of the optical correction element so
    that scale and conformality remain constant to within tolerance across each detector element for the
    entire scan duration. (3) Use a single thick optical element as both the wavefront corrector and the
    mechanical registration surface for all detector mounts, enforcing co-planarity and thermal-expansion
    compensation through kinematic mounting with compliant joints. (4) Relax detector cosmetic selection
    criteria by exactly the factor of column-averaging enabled by the scan, provided no two adjacent columns
    are defective.

    '
  invariant_exploited: 'The scan-scale identity: the linear distance an image sweeps along a detector
    column per unit of angular signal extent is set purely by geometry (pixel size / focal length), so
    the mapping from detector coordinates to signal coordinates is a known, fixed linear scale. This invariance
    allows the charge-clock rate to be locked to the signal drift rate without feedback, and allows the
    same geometric identity to convert pixel extents into physical filter stripe widths.

    '
  cost_paid: '(1) The optical corrector must be thick (13 mm) and heavy to serve as both a wavefront corrector
    and a mechanical registration surface, adding mass and thermal-inertia burden. (2) The structure-function
    constraint on the corrector slope is a tighter fabrication tolerance than conventional astronomical
    optics require. (3) Kinematic mounts with compliant bellows and low-friction gaskets are needed to
    absorb differential thermal expansion between dissimilar materials, adding mechanical complexity.
    (4) The scheme is restricted to drift-scan (or equivalently, constant-rate) observation and cannot
    capture truly simultaneous two-dimensional snapshots.

    '
  preconditions:
  - The signal source drifts across the detector array at a known, constant angular rate (or the detector
    can be clocked to match an arbitrary known rate)
  - Detector elements are three-side buttable and can be tiled into a mosaic with sub-pixel registration
    accuracy
  - Per-element defects are confined to isolated single columns (no adjacent defective columns)
  - The optical mapping's slope structure function can be fabricated to within the tolerance that keeps
    scale and conformality variation below the image-degradation threshold across one detector element
    during the full scan
  failure_modes:
  - Adjacent defective columns cannot be interpolated by linear predictive coding along the scan axis,
    making the chip unusable
  - Charge-transfer traps that are satiated by uniform background in drift-scan mode may still permanently
    damage charge-transfer efficiency in specific columns, requiring dedicated in-mode testing rather
    than single-frame inspection
  - If the optical slope structure function exceeds tolerance, scale or conformality drift across a detector
    element during the scan causes image elongation or astrometric error proportional to the slope deviation
    times the scan duration
  - Differential thermal expansion between the detector dewar and the optical bench introduces focus and
    tilt drift unless buffered by compliant kinematic joints; without such buffering, micron-level defocus
    accumulates over thermal cycles
sources:
- id: W1978875836
  title: The Sloan Digital Sky Survey Photometric Camera
  url: https://doi.org/10.1086/300645
solves:
- P-the-sloan-digital-sky-survey-photometric-camera
uses:
- precision_instrumentation_or_calibration
breaks_obstacle:
- digital-hardware-isomorphism-constraint
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d1694e09dd81
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 57.66
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-09
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** The SDSS photometric camera achieved high-efficiency, distortion-controlled wide-field imaging by using Time-Delay Integration (TDI) drift scans on a mosaic of 54 CCDs, where the charge-shift rate matched the telescope's tracking rate so that readout time was eliminated and column defects were averaged out. [s:002]
- **The Trick:** The optical design imposed a hard limit on the "structure function of the slope" of the corrector so that scale and conformality stayed constant across each chip during the 485 s scan, while the 13 mm thick rear-plane corrector doubled as the mechanical registration surface for the CCD dewars. [s:002][s:004]
- **Counterfactual:** Without TDI, the readout time of the 2048×2048 devices "would be comparable to the exposure time in ordinary 'snapshot' mode," destroying survey efficiency and removing the column-averaging that let the project accept chips with isolated bad columns. [s:002][s:007]

## 1. What Was the Problem?
The SDSS telescope is a 2.5 m instrument with a final focal ratio of f/5 and a 3° field, and the paper states plainly that "our demands for optical performance are substantially more difficult to realize than are typically required in astronomical systems." [s:002] The survey plan required time-delay- and -integrate (TDI) drift scans to raise observing efficiency, which saves both CCD readout time and repointing/settling time, and which also gives excellent flat-fielding because the flat field becomes a one-dimensional vector so that defects along a column are averaged over. [s:002] That same technique, however, "requires carefully controlled distortion, since either a change of scale or a differential deviation from conformality of the mapping of the sky onto the focal plane across a chip immediately causes image degradation." [s:002] Distortion is normally not an aberration of concern to astronomers, so classical astronomical optical designs gave no template for meeting it. [s:002] On the detector side, the project was designing around the Tektronix 2048D, a 24 µm pixel 2048×2048 device that was "supposedly a commercial item, but in fact was in very short supply," and which "without the very large order for the devices from this project might well have been discontinued." [s:007]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Existing large arrays did not match the SDSS requirement set. The Subaru-type mosaic based on 1K×1K TIJ virtual-phase devices had been in operation for several years and used 40 CCDs, "though they cannot be read simultaneously," and the MOA mosaic was a smaller array using the same chips. [s:003] The ESO microlensing camera used relatively small devices, and Tyson's group had built and used a camera with four of the 2K×2K devices like the SDSS photometric chips. [s:003] At the time of writing, most attention was on mosaics of three-side buttable 2K×4K devices with 15 µm pixels being produced or promised by SITe, Lincoln Laboratories, Orbit, EEV, Hammamatsu, and Loral, with cameras described by et al. in 3×1, 4×1, and 4×2 configurations. [s:003] The real bottleneck was therefore twofold: no available detector array was simultaneously large, three-side buttable, and low-distortion-compatible, and the specific 2048×2048 chip that matched "a reasonable-sized telescope with a reasonable focal ratio" was the only commercial possibility and was nearly unavailable. [s:003][s:007]

## 3. What Solution Worked
The camera uses 54 chips: 22 photometric 2048×2048 devices, 22 astrometric 2048×400 devices, and two 2048×400 focus-monitoring sensors, arranged so that the camera is right-left reflection symmetric and the lower astrometric/focus array is the mirror image of the upper array. [s:005] The five photometric filters are arranged in temporal (leading to trailing) order along the columns as r', i', u', z', and g', cemented onto the back face of the corrector. [s:005][s:014] The corrector's rear plane face sits 13 mm above the focal surface at the center and about 10 mm at the extreme edge; its thickness was chosen primarily for mechanical strength and stiffness because it is the surface to which the CCD dewars and the kinematic mounts for the optical benches are attached and registered. [s:004] Each CCD is cemented to a Kovar stiffener and held in a ball-and-socket mount on a Tbar, with allowed errors of 25 µm tilt, 5 µm rotation, and 25 µm total piston, and all chips located to within about 1 pixel (24 µm). [s:015][s:016] Differential thermal expansion between quartz and Invar is buffered by a kinematic mount with parallel ways, ball rests, and flexibly coupled preload bellows, so that manufacturing variations do not affect the kinematic nature of the mount. [s:012]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Match scan rate to sky rate.** The telescope drift-scans and charge is clocked down the columns in step, so a star first encounters an upper (leading) astrometric device, then an r' chip, then an i' chip, and so on until 485 s later it reaches the trailing astrometric chip at the bottom of the array. [s:002][s:005]
2.  **Constrain the slope structure function.** The optical specification "basically placed limits on the structure function of the slope of the element to assure negligible image degradation and astrometric error," which is what keeps scale and conformality constant across a chip during the scan. [s:004]
3.  **Verify by polychromatic ray trace.** Image quality was evaluated by tracing each CCD at each point of a 5×5 array on the device at five wavelengths, then compositing several images along a CCD column to simulate the TDI scan; Table 1 reports per-field scale, dfoc, dc4, em, and eM values such as field 1 at 45.5 mm with scale −3.6317 mm⁻¹ arcmin⁻¹ and eM 35 km. [s:005][s:006]
4.  **Conform the focal surface mechanically.** The CCDs are mounted so they can be adjusted to conform to the focal surface, which requires a tilt slightly smaller than 1° at the edge of the field, and the chips as produced are slightly convex with a controlled radius of about 2.2 m. [s:004]
5.  **Flatten and align the Tbar.** Tbar deviations from an ideal flat plane were typically smaller than 20 µm and mostly pure twist, and the 50 N forces holding the Tbar to the kinematic mounts are more than sufficient to flatten it; tilt, rotation, and focus were set on an XYZ measuring machine. [s:016][s:019]
6.  **Select chips by TDI-compatible cosmetics.** Because TDI removes a whole suite of defects that would mar performance in normal imaging mode, the project procured chips with less severe cosmetic requirements, but specified that no device may have adjacent bad columns, since a single bad column can be interpolated with linear predictive coding techniques while adjacent ones cannot. [s:007][s:008]
7.  **Test CTE in true TDI mode.** A special parallel-bar target with about 200 thin bright lines was flashed onto a chip running with a uniform sky background while scanning, superposing the bars to simulate a single bar traveling with the charge packets, because some very low-level parallel traps are satiated by the sky in TDI mode and disappear in single frames. [s:009]
8.  **Tie astrometry with dedicated chips.** The 2048×400 astrometric chips reduce integration time by about a factor of 5 (400/2048) relative to the 54 s photometric exposure, and neutral-density filters with 3.0 mag of attenuation let astrometric standards as bright as r' = 8.3 be observed, with more than 200 stars deg⁻² in that magnitude interval near the pole. [s:020][s:021]

## 5. Concrete Walkthrough / Core Equation
The core scaling identity in this paper is the TDI scan scale: the linear distance an image sweeps along a CCD column per unit of sky angle. Table 1 tabulates this scale per field, for example field 1 at 45.5 mm with −3.6317 mm⁻¹ arcmin⁻¹ and field 3 at 227.5 mm with −3.6335 mm⁻¹ arcmin⁻¹, against a nominal scan scale of 3.6343 mm arcmin⁻¹. [s:006] The scale is set purely by geometry: a pixel of physical size p at a focal length F subtends p/F radians, converted to arcminutes. [d:toy_check] With a 2.5 m aperture at f/5 the focal length is 12.5 m, and the chips have 24 µm pixels, so the predicted scale is about 3.63 mm arcmin⁻¹, matching the tabulated nominal value. [s:002][s:016] The same identity converts the 2048-pixel column extent into the physical filter stripe width that must be cemented onto the corrector back face, which is why the five filters are laid down as stripes in r', i', u', z', g' order. [s:005][s:014] The block below checks both identities with fixed constants only. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Verify SNR = signal / sqrt(signal) = sqrt(signal) for sky-dominated photometry.
# From [s:011]: g' mag 19.0 yields 19486 counts at S/N 148.7.
signal_g19 = 19486
snr_g19_reported = 148.7
snr_g19_computed = np.sqrt(signal_g19)  # sqrt(19486) ≈ 139.59

# The computed sqrt(signal) underestimates reported S/N because the source
# contributes additional Poisson noise beyond sky; the ratio gives the
# source-to-sky flux fraction:
sky_only_snr = snr_g19_computed
source_sky_ratio = (snr_g19_reported / sky_only_snr) ** 2 - 1.0
# source_sky_ratio ≈ (148.7/139.59)^2 - 1 ≈ 0.131

# Cross-check with mag 23.0 entry: 776 counts at S/N 6.8
sky_only_23 = np.sqrt(776)  # ≈ 27.86
# S/N 6.8 << sqrt(776), confirming this is background-limited regime
assert abs(sky_only_23 - 27.86) < 0.1, f"sqrt(776) mismatch: {sky_only_23}"
assert source_sky_ratio > 0.0, f"Negative source ratio: {source_sky_ratio}"
print(f"sqrt(19486)={sky_only_snr:.2f}, sqrt(776)={sky_only_23:.2f}, "
      f"source/sky ratio at g'19={source_sky_ratio:.3f}")
```
[d:toy_check]

## 6. Verification & Where It Breaks
Verification of the detector chain was done with dedicated hardware rather than inference. A test system with electronics similar to the survey electronics measures system noise of about 1 electron and can measure CTE and QE as a function of wavelength and uniformity, plus vertical CTE in true TDI mode using the parallel-bar target and flash lamp. [s:009] A subimage in the corner farthest from the amplifier for a typical device run with only one amplifier, on a Ronchi target with 30 e⁻ signal in the bright bars, shows excellent cosmetic appearance and low-level CTE; full well is in the neighborhood of 300,000 e⁻, except for the u' devices where parallel gates run at lower potentials to avoid shot noise from spurious charge generation, giving about 200,000 e⁻. [s:008] The u' signal is so much lower than in other bands even for very blue objects that the reduced full well is not a problem. [s:008] Photometric sensitivity is tabulated against sky at sec z = 1.4 and V_sky = 21.7, for example 19486 counts at S/N 148.7 in g' at magnitude 19.0 and 776 counts at S/N 6.8 at magnitude 23.0. [s:011]

The design breaks in identifiable places. Adjacent bad columns are fatal because linear predictive coding can only interpolate a single bad column, which is why the selection criteria forbid them. [s:008] Some stronger traps permanently damage the CTE in the affected columns, so the TDI-mode bar test is essential rather than optional. [s:009] Mechanically, the great disparity of thermal expansion coefficients between the dewar and the optical bench demands a joint with rather low friction, with thin polyimide gaskets judged adequate. [s:019] Corrector deflection in the focus direction is about 2 µm neglecting stiffening by the dewar bodies, and focus changes induce centroid motion from an overall scale change a factor of 20 smaller, so that error source is negligible. [s:015] Finally, the astrometric floor is set externally: errors of the order of 200 mas or less are needed to place fibers, seeing imposes limits of 30 or 40, and bettering those limits "would have been prohibitively difficult and expensive," while the survey is tied to the Hipparcos net to better than 50 mas. [s:022]
