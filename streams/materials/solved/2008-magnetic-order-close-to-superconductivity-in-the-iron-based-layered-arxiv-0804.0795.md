---
schema_version: '2.1'
id: ARXIV-0804.0795
kind: solved_problem
title: Magnetic order close to superconductivity in the iron-based layered LaO1-xF x FeAs systems
year: 2008
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 1c27be3412dfe7f4cbfeca985f2c16ef874e1132b31262d5c08d6510f6a32422
one_sentence_insight: Neutron diffraction on polycrystalline LaOFeAs reveals a structural distortion at
  ~155 K followed by long-range SDW antiferromagnetic order at ~134 K, both suppressed by fluorine doping
  into superconductivity.
the_trick: Temperature-difference neutron spectra (8 K minus 170 K) on the HB-1A triple-axis spectrometer
  isolated the purely magnetic (1,0,3) Bragg peak at Q = 1.53 Å⁻¹, which appeared clearly in undoped LaOFeAs
  but vanished entirely in superconducting La(O₀.₉₂F₀.₀₈)FeAs. Combined with Rietveld refinement of low-temperature
  powder data, this simultaneously resolved the structural transition and the magnetic order as two distinct
  but coupled phenomena.
counterfactual: Without direct neutron diffraction, the ~150 K resistivity anomaly and susceptibility
  drop in LaOFeAs could have remained attributed to unverified theoretical predictions of spin-density-wave
  instability, with no confirmed magnetic Bragg peak, refined moment, or structural symmetry assignment.
enabling_conditions:
- Polycrystalline samples of sufficient mass (~2 g) for neutron powder diffraction at BT-1 and triple-axis
  spectroscopy at BT-7 and HB-1A
- Access to multiple neutron instruments (powder diffractometer plus two triple-axis spectrometers) enabling
  independent cross-validation of structural and magnetic signals
- Temperature-difference spectral technique to cleanly subtract nuclear and phonon backgrounds and isolate
  the magnetic contribution
- Rietveld refinement framework capable of jointly fitting nuclear and magnetic Bragg peaks to extract
  ordered moment and magnetic propagation vector
problem_structure:
  objects: Polycrystalline LaOFeAs and La(O₀.₉₂F₀.₀₈)FeAs samples; neutron powder diffraction patterns;
    triple-axis neutron spectra at discrete Q-points; crystallographic space groups (tetragonal P4/nmm
    vs monoclinic P112/n); magnetic propagation vectors and ordered Fe moments.
  unknown: Whether LaOFeAs hosts a long-range static antiferromagnetic (SDW) ground state; the precise
    crystal symmetry and lattice parameters at low temperature; the magnitude and orientation of the ordered
    Fe moment; whether fluorine doping suppresses both structural and magnetic orders.
  constraints: Samples are polycrystalline (powder-averaged), limiting resolution of magnetic domain populations
    and in-plane moment directions. Neutron scattering cross-sections require gram-scale masses. The magnetic
    signal is weak (0.36 μ_B per Fe), demanding careful background subtraction via temperature-difference
    spectra.
  objective: Identify the structural phase transition temperature and symmetry, confirm or refute long-range
    magnetic order, refine the ordered moment magnitude, and determine whether fluorine doping suppresses
    both orders to enable superconductivity.
  regime: Polycrystalline iron-based pnictide parent compound and lightly doped superconductor (x = 0.08),
    measured from 4 K to ~175 K via neutron scattering at NIST and ORNL.
  invariants: Tetragonal P4/nmm symmetry is preserved above ~155 K in undoped samples and at all temperatures
    in fluorine-doped samples. The magnetic propagation vector corresponds to a √2a × √2b × 2c magnetic
    cell. The ordered moment lies within the FeAs plane.
failed_attempts:
- approach: Optical conductivity measurements and LDA+U band-structure calculations predicting SDW instability
    below 150 K
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Optical conductivity and theory predicted an antiferromagnetic SDW instability but could
    not resolve whether a true long-range static magnetic Bragg peak existed or whether the anomalies
    arose from orbital ordering or structural distortion alone, leaving the magnetic ground state unconfirmed.
  span: s:004
- approach: Assumption that LaOFeAs retains tetragonal P4/nmm symmetry at all temperatures without low-temperature
    structural refinement
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The parent compound was assumed to remain tetragonal at low temperature, but careful
    Rietveld refinement of neutron powder data revealed a monoclinic distortion to P112/n below ~155 K,
    meaning the structural transition was confounded with the magnetic transition and could not be disentangled
    without direct diffraction.
  span: s:006
- approach: Theoretical predictions of ordered Fe moment (~2.3 μ_B per Fe) from mean-field-type calculations
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Theoretical calculations predicted an ordered moment of ~2.3 μ_B per Fe, far larger than
    the experimentally observed 0.36(5) μ_B, indicating that mean-field or weak-correlation approximations
    broke down in this regime of strong electron correlations and quantum fluctuations.
  span: s:008
operator_interface:
  requires:
  - A polycrystalline or single-crystal sample of the undoped parent phase with a known high-symmetry
    reference temperature above all transitions
  - A doped variant of the same material whose dopant level is tuned to suppress the candidate order
  - A probe whose scattering cross-section couples to the order parameter (magnetic form factor for spin
    order, nuclear structure factor for lattice distortion)
  - Temperature-stable sample environment spanning at least one full transition width below and above
    the candidate ordering temperature
  produces:
  - Definitive identification of the broken-symmetry space group and propagation vector of the ordered
    phase via peak splitting and magnetic Bragg indices
  - Quantitative ordered-moment magnitude and temperature dependence of the order parameter with mean-field
    or critical exponent characterization
  - Binary confirmation or denial that a given dopant level suppresses the order, establishing the magnetic-to-superconducting
    phase boundary
  conflicts_with:
  - Samples with high incoherent scattering (e.g., large natural Gd or Sm content) that bury weak magnetic
    Bragg peaks in background
  - Systems where the ordered moment is below ~0.1 mu_B per site, which falls below the detection threshold
    of standard triple-axis or powder diffractometers
  - Cases where the structural and magnetic transitions are exactly coincident and inseparable by temperature-difference
    subtraction alone
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Subtract a reference-state signal from a target-state signal to isolate a weak symmetry-breaking
    component, then independently refine both nuclear and magnetic contributions to a shared structural
    model to disentangle coupled order parameters.

    '
  before_state: 'A material system exhibiting transport and thermodynamic anomalies at a candidate transition
    temperature, but with no direct structural or spectroscopic evidence identifying whether the anomaly
    is structural, magnetic, or a coupled order; the low-temperature symmetry is assumed but unverified,
    and competing theoretical predictions for the order-parameter magnitude disagree by large factors.

    '
  obstacle: 'Indirect probes (transport, optical conductivity, bulk susceptibility) detect anomalies but
    cannot distinguish between structural distortion, spin-density-wave order, orbital ordering, or a
    combination thereof; a single-probe measurement cannot separate a weak magnetic Bragg signal from
    nuclear Bragg peaks or phonon backgrounds, and theoretical predictions of the ordered moment span
    a factor of ~6, leaving the true ground state ambiguous.

    '
  transformation: '(1) Record a high-temperature reference diffraction pattern above all candidate transitions
    and a low-temperature target pattern; (2) compute the temperature-difference spectrum to cancel nuclear
    and structural contributions, isolating the purely magnetic scattering channel; (3) track a specific
    Bragg reflection versus temperature to detect abrupt peak splitting that signals a symmetry-lowering
    structural transition; (4) perform joint Rietveld refinement of both nuclear and magnetic structure
    factors on the same dataset to extract the magnetic propagation vector, ordered moment magnitude,
    and moment direction simultaneously; (5) repeat the full protocol on a doped variant to test whether
    the identified order is suppressed by carrier injection.

    '
  invariant_exploited: 'The magnetic scattering cross-section and the nuclear scattering cross-section
    have distinct Q-dependence (magnetic form factor vs. nuclear structure factor) and distinct temperature
    dependence (magnetic intensity vanishes above T_N while nuclear intensity persists), allowing their
    separation by temperature-difference subtraction; additionally, a symmetry-lowering structural transition
    produces a characteristic multiplet splitting of a single Bragg peak into resolvable components whose
    number and angular separation encode the subgroup relation.

    '
  cost_paid: 'Requires access to a neutron source or reactor facility with triple-axis and powder-diffractometer
    beamlines; approximately 2 g of phase-pure polycrystalline sample per compound; long counting statistics
    to resolve weak magnetic peaks (ordered moment ~0.36 mu_B is near the detection floor); polycrystalline
    averaging limits resolution of magnetic domain populations and in-plane moment anisotropy, requiring
    follow-up single-crystal measurements for full magnetic structure determination.

    '
  preconditions:
  - The candidate ordered phase must produce a magnetic Bragg peak with sufficient integrated intensity
    to rise above instrumental background at the available flux
  - The structural transition (if present) must produce a resolvable peak splitting, meaning the distortion
    magnitude must exceed the instrumental resolution function
  - The reference temperature must be genuinely above all transitions so that the subtraction baseline
    is clean
  - The doped sample must be phase-pure and structurally analogous to the parent, so that absence of the
    magnetic peak is attributable to doping rather than a different crystal structure
  failure_modes:
  - If the ordered moment is too small (< ~0.1 mu_B/Fe), the magnetic Bragg peak is buried in nuclear
    and incoherent background and cannot be distinguished from noise even after temperature-difference
    subtraction
  - If the structural and magnetic transitions occur at exactly the same temperature, temperature-difference
    subtraction cannot temporally separate the two contributions, and joint refinement becomes necessary
    but may be underdetermined with polycrystalline data alone
  - If the dopant introduces parasitic magnetic phases or changes the space group independently of suppressing
    the parent order, the absence of the parent magnetic peak is confounded and cannot be attributed solely
    to carrier doping
  - Polycrystalline averaging collapses domain populations, making it impossible to determine whether
    the observed moment reduction (e.g., 0.36 vs. 2.3 mu_B) arises from quantum fluctuations, frustration,
    or domain averaging effects
sources:
- id: ARXIV-0804.0795
  title: Magnetic order close to superconductivity in the iron-based layered LaO1-xF x FeAs systems
  url: https://doi.org/10.1038/nature07057
solves:
- P-magnetic-order-close-to-superconductivity-in-the-iron-ba
uses:
- temperature-difference-signal-isolation
- bragg-peak-splitting-symmetry-detection
- rietveld-nuclear-magnetic-corefinement
- dopant-suppression-comparative-probe
breaks_obstacle:
- indirect-probe-ambiguity-in-phase-identification
- hidden-symmetry-breaking-undetected-by-single-probe
depends_on: []
combines_with:
- ARXIV-2204.09811
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 65.1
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
    exec_on: eng-13
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Neutron diffraction on polycrystalline LaOFeAs reveals an abrupt structural distortion from tetragonal *P*4/*nmm* to monoclinic *P*112/n at ~155 K followed by long-range SDW-type antiferromagnetic order at ~134 K with a small 0.36(5) μ_B moment per Fe, and fluorine doping suppresses both orders in favor of superconductivity [s:004][s:007][s:008].
- **The Trick:** The authors used temperature-difference neutron spectra (8 K minus 170 K) on the HB-1A triple-axis spectrometer to isolate the purely magnetic (1,0,3) Bragg peak at Q = 1.53 Å⁻¹, which is clearly present in undoped LaOFeAs but completely absent in superconducting La(O₀.₉₂F₀.₀₈)FeAs, thereby providing the first direct evidence of SDW order [s:005][s:007][s:014].
- **Counterfactual:** Without neutron diffraction, the ~150 K resistivity anomaly and susceptibility drop in LaOFeAs could have remained unexplained, since optical conductivity and theory alone had only inferred a spin-density-wave instability without direct structural or magnetic proof [s:004][s:005].

## 1. What Was the Problem?
The recently discovered rare-earth iron-based oxide superconductors RO₁₋ₓFₓFeAs exhibited superconductivity with T_c exceeding 50 K, making them the first non-copper-oxide superconductors to reach that threshold [s:003][s:004]. The parent compound LaOFeAs is metallic but shows clear anomalies near 150 K in both resistivity and DC magnetic susceptibility [s:005]. In high-T_c copper oxides, antiferromagnetism is generally believed to play a fundamental role in superconductivity because superconductivity emerges when mobile carriers are doped into antiferromagnetic parent compounds [s:003]. The critical open question was whether LaOFeAs also possessed a hidden antiferromagnetic ground state analogous to the copper oxides, and whether fluorine electron doping suppressed that magnetic order to create superconductivity [s:004][s:008].

Optical conductivity measurements and theoretical calculations suggested that LaOFeAs exhibits a spin-density-wave instability below 150 K that is suppressed with electron doping to form superconductivity [s:004][s:005]. However, there was no direct experimental evidence of the SDW order—no observed magnetic Bragg peaks, no refined magnetic structure, and no confirmed structural phase transition accompanying the resistivity anomaly [s:004]. The parent compound's crystal symmetry at low temperature was also unknown; it was assumed to remain tetragonal, but no one had performed low-temperature neutron powder diffraction to test this assumption [s:006][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was the absence of direct neutron-scattering evidence for magnetic order in LaOFeAs [s:004]. Optical conductivity measurements and theoretical calculations predicted an antiferromagnetic SDW instability below 150 K, but these were indirect probes that could not resolve whether a true long-range static magnetic Bragg peak existed [s:004][s:005]. Theoretical predictions of the ordered Fe moment varied widely, with some calculations suggesting ~2.3 μ_B per Fe [s:008], far larger than what would later be observed experimentally [s:007].

Furthermore, the structural symmetry of LaOFeAs at low temperature had not been carefully refined from neutron powder data. The parent compound was assumed to remain in the tetragonal space group *P*4/*nmm* at all temperatures, but careful Rietveld refinement of low-temperature neutron diffraction data revealed that the structure actually distorts to monoclinic *P*112/n below ~155 K [s:006][s:012][s:013]. Without resolving both the structural transition and the magnetic order independently, it was impossible to determine whether the ~150 K resistivity anomaly was structural, magnetic, or a combination of both [s:006][s:007].

## 3. What Solution Worked
The authors performed neutron powder diffraction on BT-1 and neutron triple-axis spectroscopy on BT-7 and HB-1A at the NIST Center for Neutron Research and Oak Ridge National Laboratory, using ~2 grams each of polycrystalline LaOFeAs and superconducting La(O₀.₉₂F₀.₀₈)FeAs (x = 0.08, T_c = 26 K) [s:005]. Rietveld refinement of the 175 K data confirmed the tetragonal *P*4/*nmm* structure of LaOFeAs, with a = 4.03007(9) Å and c = 8.7368(2) Å [s:016]. Refinement of the 4 K data revealed a monoclinic distortion to space group *P*112/n with a = b = 4.0275(2) Å, c = 8.7262(5) Å, and γ = 90.279(3)° [s:017]. The key structural signature was the abrupt splitting of the (2,2,0) nuclear Bragg peak at 155 K, which is present in undoped LaOFeAs but absent in the fluorine-doped superconductor [s:006][s:012][s:013].

For the magnetic structure, temperature-difference scans on HB-1A revealed a clear magnetic (1,0,3) Bragg peak at Q = 1.53 Å⁻¹ in LaOFeAs at 8 K that was completely absent in La(O₀.₉₂F₀.₀₈)FeAs [s:007][s:014]. The magnetic order parameter, measured on both BT-7 and HB-1A, followed mean-field behavior and vanished at T_N = 134(1) K, about 21 K below the structural transition [s:007][s:015]. The refined ordered moment was 0.36(5) μ_B per Fe at 8 K, much smaller than theoretical predictions of ~2.3 μ_B [s:007][s:008].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Neutron powder diffraction at 175 K** on BT-1 with Ge(3,1,1) monochromator confirmed the tetragonal *P*4/*nmm* structure of LaOFeAs, with a single (2,2,0) peak visible in the inset of Fig. 1a [s:012][s:016].
2. **Neutron powder diffraction at 4 K** revealed that the (2,2,0) peak splits into two peaks, (-2,2,0)_M and (2,2,0)_M, indicating a monoclinic distortion to space group *P*112/n [s:006][s:012][s:013][s:017].
3. **Temperature-dependent tracking of the (2,2,0) reflection** showed an abrupt peak splitting and intensity kink at 155 K, confirming a structural phase transition associated with the resistivity and specific heat anomalies [s:006][s:013].
4. **Temperature-difference neutron spectra** (8 K minus 170 K) on HB-1A isolated the magnetic signal: a clear peak at Q = 1.53 Å⁻¹ corresponding to the (1,0,3) magnetic Bragg peak appeared in LaOFeAs but was absent in superconducting La(O₀.₉₂F₀.₀₈)FeAs [s:007][s:014].
5. **Rietveld refinement including both nuclear and magnetic contributions** on BT-7 data yielded a √2a_N × √2b_N × 2c_N magnetic unit cell with an ordered Fe moment of 0.36(5) μ_B at 8 K, with moments lying within the Fe plane [s:007][s:015].
6. **Order parameter measurement** of the (1,0,3) magnetic peak on both BT-7 and HB-1A showed mean-field temperature dependence vanishing at T_N = 134(1) K, approximately 21 K below the structural transition at ~155 K [s:007][s:015].
7. **Fluorine doping** with x = 0.08 suppressed both the structural distortion (no (2,2,0) peak splitting at 10 K) and the magnetic order (no (1,0,3) magnetic peak), while the doped sample remained tetragonal *P*4/*nmm* at all measured temperatures and became superconducting with T_c = 26 K [s:006][s:012][s:014][s:018].

## 5. Concrete Walkthrough / Core Equation
The monoclinic distortion is characterized by the deviation of the γ angle from 90°. At 4 K, the refined lattice parameters give γ = 90.279(3)°, yielding a distortion parameter δ = γ − 90° = 0.279° [s:017]. The magnetic unit cell is √2a_N × √2b_N × 2c_N [s:007][s:015]. The observed ordered moment of 0.36(5) μ_B per Fe is much smaller than the ~2.3 μ_B predicted by some theoretical calculations [s:007][s:008].

```python
# [d:toy_check]
import numpy as np

# Refined lattice parameters for LaOFeAs at 4 K (monoclinic P112/n) [s:017]
a = 4.0275   # Angstrom
b = 4.0275   # Angstrom (constrained equal to a)
c = 8.7262   # Angstrom
gamma_deg = 90.279  # degrees

# Monoclinic distortion parameter
delta_deg = gamma_deg - 90.0
assert abs(delta_deg - 0.279) < 0.001, "Distortion angle mismatch"

# Verify monoclinic cell volume: V = a * b * c * sin(gamma)
gamma_rad = np.radians(gamma_deg)
V = a * b * c * np.sin(gamma_rad)
V_refined = 141.54  # Angstrom^3 from Table 2 [s:017]
assert abs(V - V_refined) / V_refined < 0.001, "Volume mismatch"

# Magnetic unit cell: sqrt(2)*a x sqrt(2)*b x 2*c
a_mag = np.sqrt(2) * a
b_mag = np.sqrt(2) * b
c_mag = 2 * c
V_mag = a_mag * b_mag * c_mag  # gamma ~ 90 deg for magnetic cell
assert abs(V_mag / (4 * V) - 1.0) < 0.01, "Magnetic cell volume ratio mismatch"

# Ordered moment vs theoretical prediction
moment_obs = 0.36   # Bohr magnetons [s:007]
moment_theory = 2.3  # Bohr magnetons [s:008]
assert moment_obs < moment_theory, "Observed moment should be smaller than theory"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The structural transition at ~155 K and magnetic order at T_N = 134(1) K were verified independently on two triple-axis spectrometers (BT-7 and HB-1A) and a powder diffractometer (BT-1), giving consistent results across three instruments [s:005][s:007][s:015]. The absence of both the (2,2,0) peak splitting and the (1,0,3) magnetic peak in superconducting La(O₀.₉₂F₀.₀₈)FeAs confirms that fluorine doping suppresses both orders [s:006][s:012][s:014]. The mean-field temperature dependence of the magnetic order parameter provides additional confidence in the assignment of T_N = 134(1) K [s:015].

However, the observed ordered moment of 0.36(5) μ_B per Fe is much smaller than theoretical predictions of ~2.3 μ_B per Fe, indicating a significant discrepancy between experiment and theory [s:007][s:008]. The structural transition precedes the magnetic transition by ~21 K, indicating that the lattice distortion and magnetic ordering are closely coupled but occur at distinct temperatures [s:007][s:015]. The measurements were performed on polycrystalline samples [s:005], which limits the resolution of magnetic domain populations and in-plane moment directions.
