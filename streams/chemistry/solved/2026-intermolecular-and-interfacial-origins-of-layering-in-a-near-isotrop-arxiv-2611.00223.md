---
schema_version: '2.1'
id: ARXIV-2611.00223
kind: solved_problem
title: Intermolecular and Interfacial Origins of Layering in a Near-Isotropic Organic
  Glass Former
year: 2026
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: abf6ef38e3ba0a67879d4c276210a670cf956e5f7741d03241b175ed222e189e
one_sentence_insight: Surface layering in vapor-deposited near-spherical organic glass
  films arises purely from center-of-mass density ordering, not from any molecular
  shape or orientational change.
the_trick: Decompose the simulated structure factor into three independent contributions—single-molecule,
  center-of-mass, and intermolecular-interaction—revealing that only the center-of-mass
  term carries the anisotropic layering peak while the other two are nearly identical
  between layered and unlayered films. Confirm this by showing that a featureless
  one-site isotropic Morse liquid, which contains zero shape information, reproduces
  the same surface layering signature.
counterfactual: Without the decomposition, one would incorrectly attribute layering
  to orientational or conformational ordering (as is true for elongated molecules),
  leading to wrong predictions about how molecular design affects film stability.
  The coarse-grained Morse validation would also be impossible without first establishing
  that shape is irrelevant, since the Morse model deliberately strips all shape information.
enabling_conditions:
- Availability of all-atom MD simulations that can generate both layered and unlayered
  configurations of the same molecule via umbrella sampling
- Analytical decomposition of the structure factor into single-molecule, center-of-mass,
  and intermolecular-interaction parts enabling isolation of the layering origin
- Near-spherical molecular geometry (αA) where orientational ordering is absent, making
  the center-of-mass hypothesis testable
- Coarse-grained one-site isotropic Morse liquid model simple enough to serve as a
  null hypothesis for molecular shape
problem_structure:
  objects: Vapor-deposited thin films of near-spherical organic molecules (αA), characterized
    by grazing-incidence wide-angle X-ray scattering (GIWAXS) structure factors, all-atom
    molecular dynamics trajectories, and coarse-grained isotropic particle simulations
    in slab geometry with a free surface.
  unknown: The microscopic physical origin of the low-angle layering peak observed
    in GIWAXS patterns of PVD films—specifically, whether it arises from molecular
    shape/orientation or from center-of-mass density ordering at the free surface.
  constraints: The molecule αA is near-spherical (equal length and width) and photoluminescence-isotropic,
    ruling out orientational ordering as a trivial explanation. The layering peak
    appears at q_z ≈ 0.5–0.6 Å⁻¹, corresponding to a spacing of ~10–12 Å matching
    the molecular dimension. Simulated T_g (~500 K) exceeds experimental T_g, requiring
    temperature compensation in MD.
  objective: Identify which structural contribution (single-molecule conformation,
    center-of-mass ordering, or intermolecular interaction) is responsible for the
    anisotropic layering peak, and determine whether molecular shape is necessary
    for layering to occur.
  regime: Physical vapor deposition near T_dep ≈ 0.8 T_g, producing kinetically stable
    amorphous organic glass films at the nanoscale with surface-induced structural
    anisotropy.
  invariants: Single-molecule conformation and intermolecular interaction structure
    factors remain unchanged between layered and unlayered configurations; the isotropic
    halo at q ≈ 1.1–1.4 Å⁻¹ (π–π stacking distance) is present in both; layering intensity
    decays exponentially with temperature while bulk structure remains temperature-independent.
failed_attempts:
- approach: Attribution of layering to orientational or conformational ordering based
    on analogy with nonspherical molecules
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: For highly anisotropic molecules, layering is naturally coupled to
    orientational ordering, leading to the intuitive but incorrect assumption that
    layering in any molecule must involve conformational or orientational rearrangement;
    for near-spherical αA, the single-molecule structure factor shows no anisotropic
    signal, disproving this attribution.
  span: s:017
- approach: Explaining enhanced glass stability solely through increased surface mobility
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Greater surface diffusion does not necessarily lead to more stable
    glasses, as observed in αA and polymeric glasses, so mobility alone was insufficient
    to explain the structural and thermodynamic consequences of vapor deposition.
  span: s:024
- approach: Coarse-grained bead-spring models with a small number of beads to approximate
    molecular shape
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing coarse-graining approaches used a small number of beads
    to approximate molecular shape, which inherently embeds shape anisotropy into
    the model and therefore cannot test whether shape matters at all for layering.
  span: s:018
operator_interface:
  requires:
  - A many-body system whose total structural signal can be additively decomposed
    into single-unit, center-of-mass, and inter-unit-interaction parts
  - A free surface or interface that breaks translational symmetry along one axis,
    enabling layering to manifest as a density-wave peak
  - Access to a simplified isotropic model (zero shape information) to serve as a
    null hypothesis for shape-dependence
  produces:
  - Attribution of a structural ordering peak to a specific decomposition channel
    (e.g., center-of-mass vs. orientation)
  - A validated minimal model that reproduces the ordering phenomenon without shape
    anisotropy, proving generality
  conflicts_with:
  - Systems where ordering is intrinsically driven by directional or anisotropic inter-unit
    interactions (e.g., hydrogen-bonded networks, liquid crystals with strong orientational
    order)
  - Cases where the decomposition is non-additive due to strong many-body coupling
    between shape and position degrees of freedom
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Decompose a composite structural signal into additive single-unit,
    center-of-mass, and inter-unit-interaction channels, then validate the dominant
    channel by reproducing the signal with a minimal isotropic model stripped of all
    shape information.

    '
  before_state: 'A many-body system exhibiting a structural ordering peak (e.g., layering)
    whose microscopic origin is ambiguous—could arise from unit-level conformational/orientational
    ordering, center-of-mass density waves, or inter-unit interaction patterns.

    '
  obstacle: 'The composite signal conflates multiple structural contributions, and
    prior coarse-graining approaches embed shape anisotropy into the reduced model,
    making it impossible to test whether shape is causally necessary for the observed
    ordering.

    '
  transformation: '(1) Additively decompose the total structure factor into single-unit,
    center-of-mass, and inter-unit-interaction parts; (2) identify which channel carries
    the ordering peak; (3) construct a minimal isotropic model with zero shape information
    that reproduces the ordering, confirming the phenomenon is a general equilibrium
    effect at a free surface independent of unit shape.

    '
  invariant_exploited: 'Additive separability of the structure factor into single-unit,
    center-of-mass, and interaction terms; the invariance of single-unit and interaction
    structure factors across ordered and disordered configurations, isolating center-of-mass
    ordering as the sole driver.

    '
  cost_paid: 'Requires all-atom (or high-resolution) simulations to perform the decomposition
    accurately; the isotropic coarse-grained model sacrifices chemical specificity
    and quantitative peak positions (e.g., ~14% layer-spacing error, overly repulsive
    short-range interactions) for qualitative mechanistic proof.

    '
  preconditions:
  - The system must possess a free surface or interface that breaks translational
    symmetry along one axis
  - The total structural signal must be additively decomposable into single-unit,
    center-of-mass, and inter-unit-interaction contributions
  - A simplified isotropic interaction model (e.g., one-site Morse potential) must
    be available to serve as a shape-free null hypothesis
  failure_modes:
  - When ordering is driven by directional inter-unit interactions (e.g., hydrogen
    bonding, dipolar alignment), the center-of-mass channel will not carry the ordering
    peak and the isotropic model will fail to reproduce it
  - When many-body coupling between shape and position is strong and non-additive,
    the decomposition loses physical meaning
  - At very high temperatures where thermal fluctuations destroy surface layering,
    the ordering peak vanishes and the decomposition cannot identify a dominant channel
sources:
- id: ARXIV-2611.00223
  title: Intermolecular and Interfacial Origins of Layering in a Near-Isotropic Organic
    Glass Former
  url: https://arxiv.org/abs/2611.00223
solves:
- P-intermolecular-and-interfacial-origins-of-layering-in-a-
uses:
- structure-factor-decomposition
- isotropic-coarse-grained-validation
- free-surface-slab-confinement
breaks_obstacle:
- shape-anisotropy-confound-in-layering-attribution
- coarse-graining-embeds-shape-anisotropy
depends_on: []
combines_with:
- ARXIV-2310.15567
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 60.48
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Layering in vapor-deposited films of near-spherical molecules arises entirely from intermolecular center-of-mass ordering at the free surface, not from any change in single-molecule conformation or orientation [s:017][s:023].
- **The Trick:** Decompose the simulated structure factor into single-molecule, center-of-mass, and intermolecular-interaction contributions, revealing that only the center-of-mass term carries the anisotropic layering peak, then confirm this by showing a featureless one-site isotropic Morse liquid reproduces the same surface layering [s:015][s:018][s:020].
- **Counterfactual:** If layering required orientational or conformational ordering, the single-molecule structure factor would show an anisotropic signal in layered films, but it does not—the single-molecule and molecular-interaction structure factors are nearly identical between layered and unlayered configurations [s:017].

## 1. What Was the Problem?
Physical vapor deposition produces organic glass films with enhanced stability and pronounced structural anisotropy, including layered structures visible as a strong low-angle peak in grazing-incidence wide-angle X-ray scattering (GIWAXS) [s:001][s:012]. For highly anisotropic (non-spherical) molecules, layering is naturally tied to orientational ordering [s:017]. But for near-spherical molecules like 9-(3,5-di(naphthalen-1-yl)phenyl)anthracene (αA), which has equal length and width and behaves isotropically in photoluminescence experiments, the microscopic origin of layering remained unexplained [s:008]. The molecule's steric repulsion from large aromatic groups produces frustrated intermolecular interactions, yet PVD films still show optical anisotropy and layering [s:008]. Understanding this is critical for OLED engineering, where charge transport depends on molecular alignment relative to each other, and strong alignment can facilitate orders-of-magnitude increases in charge transport fluxes [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior work had established that enhanced surface mobility explains the increased stability of PVD glasses, and that the equilibrium surface is empirically connected to molecular layering [s:024]. However, for nonspherical molecules, layering was strongly associated with the onset of ensemble-level orientational order, leading to the intuitive assumption that layering in any molecule must similarly involve conformational or orientational rearrangement [s:017]. Greater surface diffusion does not necessarily lead to more stable glasses—as observed in αA and polymeric glasses—so mobility alone was insufficient [s:024]. The reason why center-of-mass ordering is the relevant thermodynamic minimum across a wide variety of molecular glasses had never been elaborated upon [s:024]. Existing coarse-graining approaches used a small number of beads to approximate molecular shape, which inherently embeds shape anisotropy into the model and cannot test whether shape matters at all [s:018].

## 3. What Solution Worked
The authors combined GIWAXS experiments on αA films deposited at various temperatures with all-atom molecular dynamics (using umbrella sampling to drive layered structures) and a highly simplified one-site coarse-grained Morse liquid model [s:009][s:014][s:018]. The key analytical step was decomposing the simulated structure factor into three parts: single-molecule contributions, center-of-mass ordering, and intermolecular interaction contributions [s:011][s:015]. This decomposition revealed that the layering peak arises entirely from center-of-mass ordering, while single-molecule conformations and intermolecular interactions are essentially the same in layered and unlayered films [s:017]. The one-site isotropic Morse liquid—with no molecular shape information whatsoever—reproduced the layering signature, confirming that the phenomenon is a general equilibrium liquid effect at a free surface [s:018][s:020][s:023].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Experimental characterization:** GIWAXS of αA films at various deposition temperatures revealed two signals—an isotropic halo at q = 1.1–1.4 Å⁻¹ (π–π interaction length scale, ~4.5–5.7 Å) and an anisotropic layering peak at q_z = 0.5–0.6 Å⁻¹ (~10–12 Å, matching molecular size), strongest near T_dep ≈ 0.8 T_g [s:012][s:013].
2. **All-atom MD with umbrella sampling:** Simulations at 425 K (compensating for the higher simulated T_g ≈ 500 K) generated both layered and unlayered configurations, with simulated GIWAXS reproducing the layering peak and isotropic halo [s:014].
3. **Structure factor decomposition:** The total structure factor was split into single-molecule, center-of-mass, and molecular-interaction parts. The single-molecule and interaction parts were nearly identical between layered and unlayered cases; only the center-of-mass structure factor showed the layering peak [s:015][s:017].
4. **Isotropic halo origin:** The halo at 1.2 Å⁻¹ in the total structure factor matched the molecular-interaction halo, indicating interlocking of functional groups between neighboring molecules rather than each molecule occupying its own spherical volume [s:016].
5. **Coarse-grained validation:** A one-site Morse liquid of 25,000 particles with a free surface reproduced the layering peak, and the layering intensity decayed exponentially with temperature while the bulk peak remained temperature-independent [s:019][s:020][s:022].

## 5. Concrete Walkthrough / Core Equation
The core insight is that the layering peak in the structure factor arises from center-of-mass density oscillations at a free surface, independent of molecular shape. We can demonstrate this with a toy model: place N isotropic point particles in a slab geometry with a free surface, compute the center-of-mass density profile ρ(z), and show that its Fourier transform produces a peak at a wavevector corresponding to the layer spacing. [d:toy_check]

Consider a simple 1D density wave representing surface-induced layering: ρ(z) = ρ₀ + δρ · cos(2πz/d), where d is the layer spacing. The structure factor peak appears at q = 2π/d. For αA, the layering peak is at q_z = 0.5–0.6 Å⁻¹, implying a layer spacing of about 10–12 Å, consistent with the molecular size [s:012].

```python
# [d:toy_check]
import numpy as np

# Layer spacing from experimental layering peak range q_z = 0.5-0.6 A^{-1} [s:012]
q_low = 0.5   # A^{-1}
q_high = 0.6  # A^{-1}
d_low = 2.0 * np.pi / q_high   # ~10.5 A
d_high = 2.0 * np.pi / q_low   # ~12.6 A

# Verify layer spacing range matches the ~10-12 A stated in [s:012]
assert 9.0 < d_low < 11.0, f"Lower-bound layer spacing {d_low:.1f} A outside expected range"
assert 11.0 < d_high < 13.0, f"Upper-bound layer spacing {d_high:.1f} A outside expected range"

# Construct a toy density profile with surface-induced layering
z = np.linspace(0, 100, 10000)  # Angstrom grid
rho0 = 1.0   # average density
delta_rho = 0.15  # modulation amplitude
d_test = 2.0 * np.pi / q_high  # test spacing from q_high = 0.6 A^{-1} [s:012]
rho_z = rho0 + delta_rho * np.cos(2 * np.pi * z / d_test)

# Compute structure factor via FFT of density fluctuations
drho = rho_z - rho0
q_grid = np.fft.fftfreq(len(z), d=z[1] - z[0]) * 2 * np.pi
S_q = np.abs(np.fft.fft(drho))**2 / len(z)

# Find peak position (excluding q=0)
peak_idx = np.argmax(S_q[1:]) + 1
q_peak = q_grid[peak_idx]

# Verify the peak falls within the experimental layering range [s:012]
assert 0.45 < q_peak < 0.65, f"Peak at {q_peak:.3f} A^{-1}, expected within 0.5-0.6 A^{-1}"
print(f"Layer spacing: {d_test:.1f} A, Structure factor peak: {q_peak:.3f} A^{-1} — confirmed")
```

## 6. Verification & Where It Breaks
The all-atom simulations reproduce the experimental layering peak and isotropic halo, though with three discrepancies: the simulated layering peak shifts to higher wavevector (layers about 14% closer than experiment), Peak 2 is absent in simulation, and Peak 4 is significantly broader [s:014]. The coarse-grained Morse liquid reproduces the layering peak but shows a more strongly peaked structure factor than the all-atom center-of-mass data, because the Morse potential is more repulsive at short distances than the actual effective interaction [s:020]. The temperature dependence of the Morse model shows the layering peak intensity decays exponentially with temperature while the bulk peak is temperature-independent, consistent with the experimental nonmonotonic variation strongest near 0.8 T_g [s:022][s:001]. The results are expected to apply to PVD glasses with mostly spherically shaped molecules, but deviations are expected when effective interactions become directional, such as with molecular anisotropy or strong intermolecular interactions [s:025]. The causal mechanism for layering thus differs between isotropic and non-spherical molecules, even though the structural outcome (layering) is similar [s:025].
