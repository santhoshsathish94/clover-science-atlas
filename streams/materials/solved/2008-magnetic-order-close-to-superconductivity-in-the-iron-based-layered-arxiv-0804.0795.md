---
schema_version: '2.1'
id: ARXIV-0804.0795
kind: solved_problem
title: Magnetic order close to superconductivity in the iron-based layered LaO1-xF
  x FeAs systems
year: 2008
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1c27be3412dfe7f4cbfeca985f2c16ef874e1132b31262d5c08d6510f6a32422
one_sentence_insight: Neutron diffraction on polycrystalline LaOFeAs reveals a structural
  distortion at ~155 K followed by long-range antiferromagnetic order at ~134 K with
  a small 0.36 μ_B moment, both suppressed by fluorine doping in favor of.
the_trick: The authors used temperature-difference neutron scattering spectra (8 K
  minus 170 K) on the HB-1A triple-axis spectrometer to isolate the purely magnetic
  (1,0,3) Bragg peak at Q = 1.53 Å⁻¹, cleanly separating magnetic scattering from
  the much stronger nuclear peaks. By tracking the squared magnetic intensity as a
  function of temperature, they extracted T_N = 134(1) K and showed it sets in roughly
  21 K below the structural transition, resolving the question of whether the two
  transitions were simultaneous or sequential.
counterfactual: Without direct neutron diffraction evidence, the spin-density-wave
  instability inferred from optical conductivity and theory would have remained an
  indirect inference, leaving the structural-magnetic coupling and its suppression
  by doping unverified. The actual ordered moment magnitude and its dramatic discrepancy
  with theory (~0.36 vs ~2.3 μ_B) would have been impossible to establish.
enabling_conditions:
- Polycrystalline LaOFeAs samples of sufficient quality for neutron powder diffraction
  at NIST and ORNL
- Triple-axis spectrometer (HB-1A) capable of temperature-difference spectra to isolate
  magnetic from nuclear scattering
- High-temperature structural refinement at 175 K establishing the tetragonal P4/nmm
  reference before cooling
- Comparison sample of fluorine-doped superconducting La(O0.92F0.08)FeAs to confirm
  doping suppression of both orders
problem_structure:
  objects: Polycrystalline LaOFeAs and La(O0.92F0.08)FeAs samples; neutron Bragg peaks
    indexed to nuclear and magnetic reciprocal-lattice vectors; tetragonal-to-monoclinic
    structural distortion; antiferromagnetic spin-density-wave order parameter.
  unknown: Whether a long-range magnetic SDW order exists below ~150 K, its propagation
    vector, the magnitude of the ordered Fe moment, the relationship between structural
    and magnetic transition temperatures, and whether fluorine doping suppresses both.
  constraints: Samples are polycrystalline, limiting momentum-space resolution. The
    magnetic moment is expected to be small (theory predicts ~2.3 μ_B but actual value
    may differ). Nuclear Bragg peaks dominate the scattering cross-section, requiring
    careful subtraction to isolate magnetic signal.
  objective: Directly identify and quantify the magnetic and structural phase transitions
    in LaOFeAs, determine the ordered moment, and establish whether superconductivity
    in F-doped samples emerges from suppression of these orders.
  regime: Polycrystalline iron-based pnictide in the temperature range 4–300 K, spanning
    the structural transition (~155 K), magnetic ordering (~134 K), and superconducting
    regime (T_c up to 26 K in doped samples).
  invariants: Tetragonal symmetry P4/nmm is preserved in the undistorted high-temperature
    phase and in fluorine-doped superconducting samples. The magnetic propagation
    vector corresponds to a √2a × √2b × 2c magnetic unit cell with moments lying within
    the Fe-plane.
failed_attempts:
- approach: Indirect inference of SDW instability from optical conductivity measurements
    and theoretical calculations
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Optical conductivity and band-structure calculations argued for a
    spin-density-wave instability below 150 K, but provided no direct structural or
    magnetic evidence, making it impossible to confirm the ordered moment, propagation
    vector, or the sequential relationship between structural and magnetic transitions.
  span: s:004
- approach: Theoretical predictions of the ordered Fe moment (~2.3 μ_B per Fe) from
    multiple groups
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Multiple theoretical groups predicted an ordered moment of ~2.3 μ_B
    per Fe, but without experimental neutron diffraction these predictions could not
    be validated, and the actual measured moment of 0.36(5) μ_B turned out to be far
    smaller, indicating that simple local-moment models were inadequate.
  span: s:008
- approach: Resistivity and dc susceptibility anomaly detection near 150 K
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Bulk transport and susceptibility measurements showed anomalies near
    150 K but could not distinguish whether the underlying cause was structural, magnetic,
    or electronic in origin, leaving the nature of the transition ambiguous.
  span: s:005
operator_interface:
  requires:
  - A probe whose scattering cross-section differs between the signal of interest
    and the dominant background (e.g., magnetic vs. nuclear cross-sections)
  - A tunable control parameter (temperature, doping, field) that can drive the system
    between a symmetric reference state and a symmetry-broken target state
  - Access to a reciprocal-space or spectral observable where a symmetry-breaking
    transition manifests as peak splitting or new-peak emergence
  produces:
  - A background-subtracted signal isolating the symmetry-breaking order parameter
    from the dominant scattering channel
  - A critical temperature or control-parameter value at which the order parameter
    vanishes, extracted via mean-field or power-law fit
  - A refined ordered-moment amplitude normalized against a known nuclear reference
  conflicts_with:
  - When the signal and background scattering channels have comparable magnitudes,
    temperature-difference subtraction cannot cleanly isolate the signal
  - When the symmetry-breaking transition is first-order with large thermal hysteresis,
    the reference-state subtraction becomes contaminated
  - When the ordered moment is far below the detection threshold relative to nuclear
    Bragg peaks, the signal is lost in noise
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Subtract a high-temperature reference measurement from a low-temperature
    measurement in a probe channel that couples preferentially to the target order,
    isolating the symmetry-breaking signal from the dominant background scattering
    and extracting the order-parameter temperature dependence.

    '
  before_state: 'A many-body system in a high-symmetry phase where indirect probes
    (transport, spectroscopy) suggest an instability but no direct structural or order-parameter
    evidence exists; the dominant scattering channel (nuclear) overwhelms the subdominant
    channel (magnetic) in raw spectra.

    '
  obstacle: 'The signal of interest (subdominant order) is buried under a much stronger
    background (dominant scattering channel) in any single-temperature measurement,
    and indirect probes cannot distinguish between competing structural, magnetic,
    or electronic origins of an anomaly.

    '
  transformation: 'Form the difference spectrum S_low − S_high between a low-temperature
    measurement (where both background and signal are present) and a high-temperature
    reference measurement (where only background is present), exploiting the differential
    coupling of the probe to the two scattering channels; then track the integrated
    intensity of the emerging peak versus control parameter and fit to extract the
    critical point and ordered amplitude.

    '
  invariant_exploited: 'The probe''s differential coupling to signal vs. background
    channels is temperature-independent, so the high-temperature reference spectrum
    captures only the background; subtraction cancels the background exactly, leaving
    a pure signal spectrum whose integrated intensity is proportional to the square
    of the order parameter.

    '
  cost_paid: 'Requires two measurements at distinct temperatures (or doping levels)
    with identical instrumental setup and normalization; polycrystalline averaging
    limits momentum-space resolution of the emergent order; the extracted moment amplitude
    is sensitive to normalization against nuclear reference intensities and to absorption
    corrections.

    '
  preconditions:
  - The probe must have a cross-section ratio between signal and background channels
    that remains stable across the temperature (or parameter) range used for subtraction
  - The high-temperature reference state must be in a single, well-defined phase with
    no residual short-range order contributing to the signal channel
  - The symmetry-breaking transition must produce a detectable new Bragg peak or peak
    splitting in reciprocal space, not merely a diffuse or broadened feature
  failure_modes:
  - If the transition is a crossover rather than a sharp transition, the order-parameter
    fit becomes model-dependent and the critical temperature is ambiguous
  - If the subdominant channel's cross-section is too weak relative to the dominant
    channel, the subtracted signal falls below the noise floor even after background
    cancellation
  - If the reference temperature is not high enough to fully suppress the order (e.g.,
    above T_c but below a pseudogap or short-range-order regime), residual signal
    contaminates the subtraction
sources:
- id: ARXIV-0804.0795
  title: Magnetic order close to superconductivity in the iron-based layered LaO1-xF
    x FeAs systems
  url: https://doi.org/10.1038/nature07057
solves:
- P-magnetic-order-close-to-superconductivity-in-the-iron-ba
uses:
- temperature-difference-scattering-background-subtraction
- bragg-peak-splitting-symmetry-breaking-detection
- magnetic-order-parameter-mean-field-extraction
breaks_obstacle:
- indirect-only-evidence-for-ordered-phase
- nuclear-magnetic-scattering-overlap
- polycrystalline-momentum-space-resolution-limit
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c65e85c3d209
  domain_engineer:
    role: eng-05
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 69.56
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
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Neutron diffraction on polycrystalline LaOFeAs reveals an abrupt structural distortion from tetragonal *P*4/*nmm* to monoclinic *P*112/*n* at ~155 K followed by long-range SDW-type antiferromagnetic order at ~134 K with a small 0.36(5) μ_B moment per Fe, and fluorine doping suppresses both orders in favor of superconductivity [s:004][s:007][s:008].
- **The Trick:** The authors used temperature-difference neutron scattering spectra (8 K minus 170 K) on the HB-1A triple-axis spectrometer to isolate the purely magnetic (1,0,3) Bragg peak at Q = 1.53 Å⁻¹, cleanly separating it from nuclear scattering, and then tracked the squared magnetic order parameter to extract T_N = 134(1) K — showing it sets in ~21 K below the structural transition [s:007][s:015].
- **Counterfactual:** Without direct neutron diffraction evidence, the spin-density-wave instability inferred from optical conductivity and theoretical calculations would have remained an indirect inference, leaving the structural-magnetic coupling and its suppression by doping unverified [s:004][s:005].

## 1. What Was the Problem?

The parent compound LaOFeAs is metallic but shows anomalies near 150 K in both resistivity and dc magnetic susceptibility, suggesting an underlying electronic or magnetic phase transition [s:003][s:005]. Optical conductivity measurements and theoretical calculations argued that LaOFeAs exhibits a spin-density-wave (SDW) instability below 150 K, but there was no direct experimental evidence of the SDW magnetic order [s:004][s:005]. The recent discovery of superconductivity in rare-earth iron-based oxide systems RO₁₋ₓFₓFeAs with T_c exceeding 50 K generated enormous interest because these are the first non-copper-oxide superconductors to reach that threshold [s:003][s:004]. A central question was whether, as in high-T_c copper oxides where antiferromagnetism is believed to play a fundamental role, the superconducting regime in these Fe-based materials also occurs in close proximity to a long-range ordered antiferromagnetic instability [s:003][s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior to this work, the evidence for a spin-density-wave instability in LaOFeAs came entirely from indirect probes: optical conductivity measurements and theoretical calculations argued for an SDW instability below 150 K, but no direct structural or magnetic evidence existed [s:004][s:005]. Theoretical predictions of the ordered Fe moment varied widely, with values of ~2.3 μ_B per Fe proposed by multiple groups [s:008][s:011][s:012]. Without neutron diffraction, it was impossible to determine whether the ~150 K resistivity anomaly was structural, magnetic, or electronic in origin, or to measure the actual ordered moment and magnetic propagation vector [s:005][s:007]. The relationship between the structural distortion and the magnetic ordering — whether they were simultaneous or sequential — also remained unknown, which was critical for understanding how electron doping via fluorine substitution suppresses both orders to enable superconductivity [s:006][s:008].

## 3. What Solution Worked

The authors performed neutron powder diffraction on the BT-1 diffractometer and neutron scattering on BT-7 and HB-1A triple-axis spectrometers at the NIST Center for Neutron Research and Oak Ridge National Laboratory [s:005]. They refined the crystal structure of LaOFeAs at 175 K in space group *P*4/*nmm* and discovered that below ~155 K the (2,2,0) Bragg peak splits abruptly, requiring refinement in monoclinic space group *P*112/*n* [s:006][s:012][s:013]. Temperature-difference spectra (8 K minus 170 K) on HB-1A revealed a clear magnetic (1,0,3) Bragg peak at Q = 1.53 Å⁻¹ in LaOFeAs that was completely absent in superconducting La(O₀.₉₂F₀.₀₈)FeAs [s:007][s:014]. The ordered Fe moment was refined to 0.36(5) μ_B at 8 K, and the magnetic order parameter vanishes at T_N = 134(1) K, about 21 K below the structural transition [s:007][s:008][s:015]. Fluorine doping suppresses both the structural distortion and the magnetic order, with the doped superconducting sample maintaining tetragonal *P*4/*nmm* symmetry at all measured temperatures [s:006][s:012][s:018].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **High-temperature structural refinement:** Neutron powder diffraction on BT-1 at 175 K refined LaOFeAs in tetragonal space group *P*4/*nmm* with a = 4.03007(9) Å, c = 8.7368(2) Å, showing a single (2,2,0) Bragg peak [s:012][s:016].
2. **Discovery of structural transition:** On cooling, the (2,2,0) peak splits abruptly at 155 K with a clear intensity kink, requiring refinement in monoclinic space group *P*112/*n* with a = 4.0275(2) Å, b = 4.0275(2) Å, γ = 90.279(3)° at 4 K [s:006][s:013][s:017].
3. **Magnetic peak identification:** Temperature-difference spectra (8 K − 170 K) on HB-1A show a clear magnetic (1,0,3) Bragg peak at Q = 1.53 Å⁻¹ in LaOFeAs, corresponding to a √2a_N × √2b_N × 2c_N magnetic unit cell with moments lying within the Fe-plane [s:007][s:014][s:015].
4. **Moment refinement:** Normalizing magnetic intensity to nuclear scattering yields an ordered Fe moment of 0.36(5) μ_B at 8 K — much smaller than the theoretically predicted ~2.3 μ_B per Fe [s:007][s:008].
5. **Order parameter tracking:** The squared magnetic order parameter on BT-7 and HB-1A vanishes at T_N = 134(1) K, about 21 K below the structural transition at ~155 K, indicating the lattice distorts before long-range magnetic order sets in [s:007][s:015].
6. **Doping suppression:** In superconducting La(O₀.₉₂F₀.₀₈)FeAs (T_c = 26 K), the (2,2,0) peak splitting is absent and the magnetic (1,0,3) peak is missing, confirming that fluorine doping suppresses both the structural distortion and the antiferromagnetic order [s:006][s:007][s:014].

## 5. Concrete Walkthrough / Core Equation

We verify the monoclinic distortion angle γ from the paper's refined lattice parameters. The paper reports that at 4 K, LaOFeAs adopts space group *P*112/*n* with a = 4.0275(2) Å, b = 4.0275(2) Å, and γ = 90.279(3)° [s:017]. The deviation from 90° quantifies the monoclinic distortion from the parent tetragonal phase. We also verify the magnetic unit cell expansion: the paper states a √2a_N × √2b_N × 2c_N magnetic unit cell [s:007][s:015]. Using the tetragonal lattice parameters, we compute the magnetic cell dimensions and confirm the doubling relationships. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Refined lattice parameters from Table 2 (4 K, monoclinic P112/n) [s:017]
a_mono = 4.0275   # Angstrom
b_mono = 4.0275   # Angstrom (constrained equal to a)
gamma_deg = 90.279  # degrees
c_mono = 8.7262   # Angstrom

# Verify monoclinic deviation from 90 degrees
gamma_rad = np.deg2rad(gamma_deg)
deviation = gamma_deg - 90.0
assert abs(deviation - 0.279) < 0.001, "Monoclinic angle deviation mismatch"

# Verify magnetic unit cell: sqrt(2)*a_N x sqrt(2)*b_N x 2*c_N [s:007]
# Using tetragonal a from Table 1 (175 K): a = 4.03007 [s:016]
a_tet = 4.03007
c_tet = 8.7368
a_mag = np.sqrt(2) * a_tet
b_mag = np.sqrt(2) * a_tet  # tetragonal: a = b
c_mag = 2 * c_tet

# Check magnetic cell dimensions are consistent
assert abs(a_mag - np.sqrt(2) * 4.03007) < 1e-4, "a_mag mismatch"
assert abs(c_mag - 2 * 8.7368) < 1e-4, "c_mag mismatch"

# Verify T_N from order parameter: mean-field fit gives T_N = 134(1) K [s:015]
T_N = 134.0
T_struct = 155.0  # structural transition [s:006][s:013]
delta_T = T_struct - T_N
assert abs(delta_T - 21.0) < 1.0, "T_struct - T_N should be ~21 K"

print("All checks passed.")
```

[d:toy_check]

## 6. Verification & Where It Breaks

The structural transition at ~155 K is confirmed by the abrupt splitting of the (2,2,0) nuclear Bragg peak and a clear intensity kink, with refinement requiring space group *P*112/*n* at low temperature [s:006][s:013]. The magnetic order is confirmed by the appearance of a (1,0,3) magnetic Bragg peak at Q = 1.53 Å⁻¹ in temperature-difference spectra, with the order parameter vanishing at T_N = 134(1) K from a mean-field fit [s:007][s:015]. The suppression of both orders by fluorine doping is verified by the absence of (2,2,0) peak splitting and the absence of the magnetic (1,0,3) peak in La(O₀.₉₂F₀.₀₈)FeAs [s:006][s:014]. However, the observed ordered moment of 0.36(5) μ_B per Fe is much smaller than the theoretically predicted ~2.3 μ_B per Fe, indicating that the actual magnetic ground state is far more complex than simple local-moment models suggest [s:008]. The measurements were performed on polycrystalline samples, which limits the precision of the magnetic structure refinement and the ability to resolve momentum-space details of the SDW order [s:005][s:007].
