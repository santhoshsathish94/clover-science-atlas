---
schema_version: '2.1'
id: ARXIV-2111.01886
kind: solved_problem
title: Optical dipole orientation of interlayer excitons in MoSe$_{2}$-WSe$_{2}$ heterostacks
year: 2021
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 361e6c4c595d5208a4fc8cf2d2890a65da1fceb658f9bced00a04885c690a513
one_sentence_insight: All interlayer exciton transitions in MoSe₂-WSe₂ heterostacks
  emit with 99±1% in-plane dipole character, regardless of stacking type, power, or
  temperature.
the_trick: Back focal plane imaging captures the far-field angular emission pattern
  of interlayer excitons, which encodes the dipole orientation. Fitting this pattern
  to a transfer-matrix source-term model that accounts for the full multilayer dielectric
  environment (hBN, heterostack, SiO₂, Si) quantitatively extracts the in-plane versus
  out-of-plane dipole ratio from a single angular parameter α.
counterfactual: Without the transfer-matrix treatment of wavelength-dependent refractive
  indices and interference in the multilayer stack, the differing far-field patterns
  of intralayer (~1.645 eV) and interlayer (~1.4 eV) excitons would be misread as
  indicating different dipole orientations, when both are in fact 99±1% in-plane.
enabling_conditions:
- Cryogenic BFP imaging (1.7–20 K) with high-NA objective (0.81) resolving s- and
  p-polarized far-field emission
- Transfer-matrix source-term model (Benisty et al.) incorporating measured layer
  thicknesses and refractive indices of the full dielectric stack
- Validation on intralayer MoSe₂ excitons with known selection rules confirming model
  accuracy before applying to interlayer case
problem_structure:
  objects: Interlayer excitons in van der Waals heterobilayers (MoSe₂-WSe₂) embedded
    in a multilayer dielectric stack (hBN/heterostack/hBN/SiO₂/Si), characterized
    by transition dipole moments with in-plane and out-of-plane components.
  unknown: The relative fraction η of in-plane versus out-of-plane transition dipole
    moment strength for each interlayer exciton transition, parameterized by the dipole
    angle α from the out-of-plane normal.
  constraints: The far-field emission pattern is reshaped by wavelength-dependent
    interference in the multilayer dielectric stack, so raw BFP images cannot be read
    naively. Intralayer and interlayer excitons emit at different wavelengths, producing
    different angular patterns even for identical dipole orientations.
  objective: Extract the in-plane dipole fraction η = sin²(α) for each observed interlayer
    exciton transition by fitting the model-predicted s- and p-polarized far-field
    intensity profiles to measured BFP images.
  regime: Cryogenic temperatures (1.7–20 K), monolayer-scale van der Waals heterostructures
    encapsulated in hBN on Si/SiO₂ substrates, with emission wavelengths spanning
    ~1.4 eV (interlayer) to ~1.645 eV (intralayer).
  invariants: The dipole orientation η is invariant across stacking type (H-type and
    R-type), excitation power (890 nW to 1.16 mW), and temperature (1.7–20 K), all
    yielding 99±1% in-plane character.
failed_attempts:
- approach: Naive readout of dipole orientation from raw back focal plane emission
    patterns without dielectric stack modeling
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The multilayer dielectric environment reshapes the angular intensity
    distribution through wavelength-dependent interference, so intralayer and interlayer
    excitons produce different far-field patterns even when both have identical in-plane
    dipole orientation, making it impossible to distinguish dipole character from
    environmental artifacts without a full transfer-matrix model.
  span: s:013
- approach: Room-temperature BFP measurements on single molecules and TMD monolayer
    intralayer excitons extrapolated to the interlayer exciton case
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior BFP work addressed only intralayer excitons in monolayers or
    single molecules at room temperature and did not cover the interlayer exciton
    case in heterostacks or the low-temperature regime where interlayer excitons dominate,
    leaving the relevant physical regime entirely unmeasured.
  span: s:006
operator_interface:
  requires:
  - A multilayer dielectric stack with known layer thicknesses and wavelength-dependent
    refractive indices
  - Angular far-field emission intensity resolved in both s- and p-polarization channels
  - A single-parameter dipole orientation model (angle α between dipole and surface
    normal)
  produces:
  - Quantitative in-plane vs. out-of-plane transition dipole fraction η = sin²(α)
    with uncertainty bounds
  - Polarization-resolved far-field intensity profiles I_p,s(α, θ_out) for arbitrary
    emitter orientation
  conflicts_with:
  - Emitter ensembles with strong inter-emitter correlations or coherent condensation
    where the incoherent-dipole superposition assumption breaks
  - Layer thicknesses or refractive indices unknown or highly anisotropic beyond isotropic
    uniaxial approximation
operator_card:
  operator_class: interferometric_differential_sensing
  abstract_form: 'Fit a single-parameter angular emission model—derived from transfer-matrix
    propagation through a known multilayer dielectric stack—to polarization-resolved
    far-field intensity patterns, extracting the intrinsic orientation of an embedded
    dipole source by deconvolving the environment-induced distortion from the raw
    angular signal.

    '
  before_state: 'A dipole emitter embedded in a multilayer dielectric stack produces
    a far-field angular emission pattern that is a convolution of the intrinsic dipole
    orientation and environment-dependent interference/refraction effects; the raw
    pattern does not directly reveal the dipole orientation.

    '
  obstacle: 'Wavelength-dependent refractive indices and thin-film interference in
    the multilayer stack reshape the far-field angular intensity distribution, so
    that emitters at different wavelengths—or with different environments—produce
    different patterns even when their intrinsic dipole orientations are identical,
    confounding naive readout.

    '
  transformation: 'Construct a forward model I_{p,s}(α, θ_out) via transfer-matrix
    propagation of dipole source terms through the full dielectric stack, parameterized
    by a single dipole-tilt angle α; fit this model to measured polarization-resolved
    far-field intensities to extract α and hence η = sin²(α).

    '
  invariant_exploited: 'The far-field radiation pattern of a dipole in a planar multilayer
    stack is fully determined by a single orientation angle α and the known stack
    transfer matrix; the s- and p-polarization channels provide independent constraints
    that break the degeneracy between dipole orientation and environment-induced pattern
    distortion.

    '
  cost_paid: 'Requires precise independent measurement of all layer thicknesses (via
    AFM or reflectometry) and refractive indices; assumes isotropic incoherent dipole
    ensemble; accuracy degrades if layer thicknesses vary laterally across the probed
    area or if the emitter has significant momentum-space spread beyond the incoherent
    approximation.

    '
  preconditions:
  - Full multilayer dielectric stack geometry (layer thicknesses and refractive indices)
    independently characterized
  - Far-field emission collected with polarization resolution (s- and p-channels)
    over a range of emission angles
  - Emitter ensemble is incoherent and isotropically distributed in momentum space
    (no condensation or strong correlations)
  failure_modes:
  - Lateral inhomogeneity in layer thickness across the collection area smears the
    fitted angular pattern, biasing α
  - Coherent emitter ensembles (e.g., polariton condensates) violate the incoherent-dipole
    superposition assumption, invalidating the source-term model
  - Highly anisotropic or biaxial dielectric layers break the isotropic transfer-matrix
    formulation, requiring a generalized matrix approach
sources:
- id: ARXIV-2111.01886
  title: Optical dipole orientation of interlayer excitons in MoSe$_{2}$-WSe$_{2}$
    heterostacks
  url: https://arxiv.org/abs/2111.01886
solves:
- P-optical-dipole-orientation-of-interlayer-excitons-in-mos
uses:
- transfer-matrix-multilayer-emission
- back-focal-plane-angular-imaging
- polarization-resolved-far-field-detection
breaks_obstacle:
- dielectric-environment-distorted-dipole-pattern
- wavelength-dependent-emission-pattern-confound
depends_on: []
combines_with:
- ARXIV-2201.07732
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.09
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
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
- **One-Sentence Insight:** All observed interlayer exciton transitions (IX⁽¹⁾, IX⁽²⁾, IX⁽³⁾) in MoSe₂-WSe₂ heterostacks emit with $(99\pm1)\%$ in-plane transition dipole moment, regardless of stacking type (H- or R-type), excitation power, or temperature between 1.7 K and 20 K [s:002][s:020].
- **The Trick:** Back focal plane (BFP) imaging captures the far-field angular emission pattern of interlayer excitons, which encodes the dipole orientation; fitting this pattern to a transfer-matrix source-term model in a layered dielectric environment quantitatively extracts the in-plane vs. out-of-plane dipole ratio [s:006][s:011].
- **Counterfactual:** Without accounting for the wavelength-dependent refractive indices and interference effects of the multilayer dielectric stack, one would misinterpret the differing far-field patterns of intralayer and interlayer excitons as indicating different dipole orientations, when in fact both are $(99\pm1)\%$ in-plane [s:013].

## 1. What Was the Problem?
Interlayer excitons (IXs) in van der Waals heterostacks like MoSe₂-WSe₂ have electrons and holes in adjacent monolayers due to type-II band alignment, yielding long lifetimes of hundreds of nanoseconds [s:003]. A key open question was the optical dipole orientation of these IXs — specifically, the relative contributions of in-plane (IP) versus out-of-plane (OP) transition dipole moments to their photon emission [s:002][s:006]. Theory predicts both IP and OP optical transition dipoles for both R- and H-type stacking [s:021], but experimental determination of the IX dipole orientation had not been achieved at low temperatures [s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The far-field emission pattern of a dipole in a multilayer dielectric environment is not simply the free-space dipole radiation pattern — wavelength-dependent refractive indices and interference effects in the hBN/SiO₂/Si stack reshape the angular intensity distribution [s:013]. This means one cannot naively read out dipole orientation from raw BFP images [s:013]. Additionally, intralayer and interlayer excitons emit at different wavelengths (~1.645 eV vs. ~1.4 eV), so their far-field patterns differ even when both have the same dipole orientation [s:013]. Without a model that incorporates the full transfer-matrix treatment of the dielectric environment, the modified emission patterns could be misinterpreted as indicating different dipole characters [s:013]. Prior room-temperature BFP work on single molecules and monolayer excitons did not address the interlayer exciton case or the low-temperature regime where IXs dominate [s:006].

## 3. What Solution Worked
The authors employed back focal plane imaging at cryogenic temperatures (1.7–20 K) on hBN-encapsulated MoSe₂-WSe₂ heterostacks and compared the measured angular emission patterns against an analytical source-term model by Benisty et al. [s:006][s:011]. This model combines a transfer matrix method with dipole emission source terms, accounting for the full multilayer dielectric environment (top hBN, heterostack, bottom hBN, SiO₂, Si substrate) [s:011][s:025]. The model takes a single parameter — the angle $\alpha$ between the dipole and the out-of-plane direction — and computes s- and p-polarized far-field intensity profiles $I_{\text{p,s}}(\alpha, \theta^{\text{out}})$ [s:011]. By fitting this model to the BFP data, the authors extracted $\eta$, the relative IP dipole contribution, finding $(99\pm1)\%$ for all observed IX transitions across all samples, stacking types, powers, and temperatures [s:015][s:016][s:017].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Sample fabrication and characterization:** MoSe₂-WSe₂ heterobilayers were encapsulated in top and bottom hBN on Si/SiO₂ substrates; layer thicknesses were measured by AFM (hBN) and whitelight reflectometry (SiO₂) to input into the transfer-matrix model [s:025].
2. **BFP imaging setup:** A low-temperature microscope objective (NA = 0.81) both focuses excitation light at 639 nm and collects emitted photoluminescence; relay lenses and a Bertrand lens project the back focal plane onto a CCD camera, with a linear polarizer distinguishing s- and p-polarized emission [s:008].
3. **Validation on intralayer excitons:** The model was first validated on monolayer MoSe₂ intralayer excitons X⁰, yielding $(99\pm1)\%$ IP dipole moment ($\alpha = 85°$), consistent with known selection rules [s:012].
4. **IX measurement and fitting:** BFP images of IX emission (~1.4 eV) were recorded and fitted with the source-term model, extracting $\eta = (99\pm1)\%$ for all IX lines across H-type and R-type stacking, all excitation powers, and temperatures from 1.7 K to 20 K [s:013][s:015][s:016][s:017].
5. **Physical interpretation:** The near-pure IP character is consistent with atomic reconstruction at $\Delta\phi \simeq 0°$, which creates laterally extended high-symmetry domains (e.g., H$_h^h$ for $\phi = 60°$) that suppress OP oscillator strength [s:021].

## 5. Concrete Walkthrough / Core Equation
The core equation is the far-field intensity from a dipole at angle $\alpha$ in a multilayer dielectric stack [s:011]:

$$I_{\text{p,s}}(\alpha, \theta^{\text{out}}) = \frac{1}{\cos(\theta^{\text{out}})} \left| E_{\text{p,s}}^{\text{out}}(\alpha, \theta^{\text{out}}) \right|^2$$

where $E_{\text{p,s}}^{\text{out}}$ comes from a transfer-matrix calculation [s:011]. The key extracted quantity is $\eta$, the fraction of IP dipole strength, related to $\alpha$ via $\eta = \sin^2(\alpha)$ [s:012]. For $\alpha = 87°$, $\eta = \sin^2(87°) \approx 0.998$, consistent with $(99\pm1)\%$ IP [s:013]. [d:toy_check]

Below is a simplified verification: we check that the IP fraction $\eta = \sin^2(\alpha)$ yields the reported values for the fitted angles [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Verify that fitted angles map to reported IP percentages
# For alpha = 85 degrees (intralayer exciton X0):
alpha_intra = np.radians(85.0)
eta_intra = np.sin(alpha_intra)**2
assert abs(eta_intra - 0.9924) < 0.005, f"Expected ~99% IP for alpha=85°, got {eta_intra:.4f}"

# For alpha = 87 degrees (interlayer exciton, sample I):
alpha_ix = np.radians(87.0)
eta_ix = np.sin(alpha_ix)**2
assert abs(eta_ix - 0.9971) < 0.005, f"Expected ~99% IP for alpha=87°, got {eta_ix:.4f}"

# Verify that a purely out-of-plane dipole (alpha=0) gives eta=0
alpha_op = np.radians(0.0)
eta_op = np.sin(alpha_op)**2
assert eta_op == 0.0, "Pure OP dipole should give eta=0"

# Verify that a purely in-plane dipole (alpha=90) gives eta=1
alpha_ip = np.radians(90.0)
eta_ip = np.sin(alpha_ip)**2
assert eta_ip == 1.0, "Pure IP dipole should give eta=1"

# Verify the apodization factor: 1/cos(theta) diverges at theta=90°
theta = np.radians(89.0)
apod = 1.0 / np.cos(theta)
assert apod > 50.0, f"Apodization factor should be large near 90°, got {apod:.1f}"

print("All checks passed.")
```

## 6. Verification & Where It Breaks
The $(99\pm1)\%$ IP result was verified across three independent samples with both H-type ($g = -14.8\pm0.2$) and R-type ($g = +4.8\pm0.1$) stacking, at temperatures from 1.7 K to 20 K, and at excitation powers spanning ~890 nW to ~1.16 mW [s:014][s:015][s:016][s:017]. The model was validated against the known intralayer exciton case in monolayer MoSe₂, recovering $(99\pm1)\%$ IP as expected from selection rules [s:012]. However, the technique has limitations: the authors note that correlation effects in exciton ensembles cannot be resolved by this far-field measurement, as the observed momentum distributions do not show signatures of condensation-like occupation at $k \approx 0$ unlike polariton condensates with much lighter effective masses [s:022]. The model also assumes an isotropic radial distribution of incoherent dipoles, and the accuracy depends on precise knowledge of layer thicknesses and refractive indices [s:011][s:025]. The OP contribution is bounded to $<2\%$ of total oscillator strength, but the measurement cannot distinguish between momentum-direct and momentum-indirect IX transitions since both inherit the K-valley polarization [s:019].
