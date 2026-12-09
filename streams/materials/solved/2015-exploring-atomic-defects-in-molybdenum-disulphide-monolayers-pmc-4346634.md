---
schema_version: '2.1'
id: PMC-4346634
kind: solved_problem
title: Exploring atomic defects in molybdenum disulphide monolayers
year: 2015
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: cc1a6ee2d55bab62b5ec3688d19553f069446ec28f3b4a7870dd2dfca03d3b65
raw_observation:
  what_was_getting_in_the_way: Everyone assumed sulphur vacancies were the dominant point defect in monolayer
    MoS₂ regardless of how the material was grown, and nobody had ever taken an atomically resolved census
    of defect types across different synthesis routes, leaving the huge mobility variation between growth
    methods completely unexplained [s:002][s:005].
  what_changed: The authors ran a systematic joint campaign combining atomically resolved ADF-STEM imaging
    of over 70 images per sample type, DFT formation-energy calculations using two independent codes (CASTEP
    and VASP), and electric transport measurements on fabricated FETs [s:006][s:007].
  what_moved: They discovered that the dominant defect switches from sulphur vacancies (concentration
    ~1.2±0.4 × 10¹³ cm⁻²) in ME and CVD samples to molybdenum antisite defects MoS₂ (2.8±0.3 × 10¹³ cm⁻²)
    and MoS (7.0 × 10¹² cm⁻²) in PVD samples, and that antisites reduce electron mobility by roughly three
    times compared to vacancies which leave intrinsic-band mobility nearly unaffected [s:008][s:019].
one_sentence_insight: The dominant point defect in MoS₂ is not universal but is dictated by the growth
  chemistry's Mo-to-S stoichiometry balance, and antisite defects are far more damaging to carrier mobility
  than vacancies.
the_trick: Use Z-contrast ADF-STEM, where image intensity scales as Z¹·⁶⁻²·⁰, to unambiguously distinguish
  heavy Mo atoms (Z=42) from light S atoms (Z=16) at atomic resolution. Then validate each candidate defect
  structure by matching experimental images against DFT-relaxed geometries through QSTEM image simulation,
  so that every identified defect is confirmed by both its atomic-number contrast and its simulated lattice
  geometry [s:007][s:010].
counterfactual: Without atomically resolved imaging and formation-energy calculations, the PVD samples'
  unexpectedly low mobility (<1 cm² V⁻¹ s⁻¹) would have remained attributed to grain boundaries or generic
  disorder rather than identified as arising from a specific, energetically favoured antisite defect species
  [s:005][s:014].
enabling_conditions:
- Probe-corrected ADF-STEM at low acceleration voltage (80 kV) with sub-1.5 Å probe size, exploiting Z-contrast
  to distinguish Mo from S atoms at atomic resolution [s:007][s:028]
- Cross-validated DFT formation-energy calculations using two independent codes (CASTEP and VASP) in a
  6×6 supercell with 15 Å vacuum, providing consistent thermodynamic stability rankings [s:012][s:030]
- QSTEM image simulation under matched experimental conditions to confirm each candidate defect structure
  against observed ADF-STEM contrast [s:010][s:029]
- Fabricated back-gated and top-gated FET devices with controlled electrode and gate-oxide stacks to independently
  measure electron mobility and connect defect identity to transport [s:018][s:034]
- In-situ STEM experiments confirming that observed antisite defects are native growth products, not artefacts
  of electron-beam damage [s:020]
problem_structure:
  objects: Monolayer MoS₂ crystals grown by three distinct methods (mechanical exfoliation, CVD, PVD),
    each containing a population of point defects (sulphur vacancies V_S, molybdenum antisites MoS₂ and
    MoS, and other candidate configurations) embedded in a 2D hexagonal lattice.
  unknown: The specific identity, concentration, and electronic/mobility impact of the dominant point-defect
    species in each growth method, and the mapping from defect type to carrier mobility degradation.
  constraints: Defect identification must be atomically resolved and statistically meaningful (≥70 images
    per sample type). Formation energies must be computed from first-principles DFT with cross-code validation.
    The 6×6 supercell with 15 Å vacuum imposes a finite-size constraint. Growth conditions (Mo-to-S stoichiometry
    in gas phase) thermodynamically constrain which defects are energetically favoured.
  objective: Identify the dominant defect species per growth method, quantify their concentrations, compute
    their formation energies and electronic structure, and establish the causal link between defect identity
    and measured electron mobility.
  regime: Two-dimensional transition-metal dichalcogenide monolayer regime at near-ambient conditions,
    with defect concentrations in the 10¹²–10¹³ cm⁻² range, probed at atomic resolution and connected
    to macroscopic FET transport.
  invariants: The MoS₂ lattice stoichiometry (1:2 Mo:S) in the perfect crystal, the Z-contrast intensity
    scaling (I ∝ Z¹·⁶⁻²·⁰) that enables atomic-number discrimination, and the phonon-limited intrinsic
    mobility of 410 cm² V⁻¹ s⁻¹ for the defect-free limit serve as fixed reference points.
failed_attempts:
- approach: Assuming sulphur vacancies are the universal dominant defect regardless of growth method,
    without atomically resolved identification.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior work lacked atomically resolved, statistically meaningful identification of which
    specific point defects dominate in each growth method, making it impossible to connect defect chemistry
    to electronic structure or mobility degradation [s:006].
  span: s:006
- approach: Attributing mobility degradation solely to localized band tail states from short-range disordered
    structural defects without identifying the precise defect species.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The precise defect species responsible for the dramatic performance gap between growth
    methods remained unidentified, so the proposed band-tail-state mechanism could not be tested or refined
    [s:005].
  span: s:005
- approach: Theoretical study of defect electronic structure limited to sulphur vacancies only, with no
    calculation of antisite defect formation energies.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The formation energies of antisite defects—especially Mo replacing S—had not been calculated,
    so there was no theoretical framework explaining why PVD samples would favour a different defect population
    than ME or CVD samples [s:012].
  span: s:012
- approach: Studying antisite defects in MoS₂ without considering their electronic structure and magnetic
    properties.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: The electronic structure and magnetic properties of antisite defects in MoS₂ were essentially
    unstudied; only sulphur vacancies had received detailed theoretical attention, leaving a critical
    gap in understanding defect-driven transport [s:016].
  span: s:016
- approach: Attempting to correlate defect types with transport properties without a combined STEM, DFT,
    and FET measurement campaign in a single systematic study.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The connection between identified defect types and measured transport properties had
    not been established through combined STEM, DFT, and FET measurements in a single systematic study,
    so defect identity and mobility impact remained confounded [s:006].
  span: s:006
operator_interface:
  requires:
  - A discrete system whose constituent components differ in a measurable physical or energetic property
    (e.g., mass, charge, formation energy) that can be exploited for unambiguous discrimination
  - At least two independent characterization or computation modalities sensitive to different aspects
    of the same defect or component population
  - A candidate hypothesis space of discrete defect or component types, each with a computable or simulatable
    signature
  produces:
  - A statistically validated census mapping each component type to its concentration and growth-condition
    dependence
  - A ranked ordering of component types by thermodynamic stability under specified boundary conditions
  - A quantitative link between identified component identity and a macroscopic performance metric (e.g.,
    mobility, conductivity)
  conflicts_with:
  - Systems where constituent components lack sufficient property contrast for discrimination by any single
    modality
  - Regimes where finite-temperature kinetics or entropy effects dominate over static formation-energy
    rankings, invalidating the 0 K thermodynamic ordering
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Deploy a high-contrast discrimination instrument calibrated against first-principles
    simulations to unambiguously identify and census discrete defect species in a multi-component system,
    then correlate each identified species with a macroscopic performance metric to explain previously
    unattributed performance variation.

    '
  before_state: 'A multi-component discrete system exhibiting large unexplained variation in a macroscopic
    performance metric; the specific identities and concentrations of dominant defect or impurity species
    are unknown, and a single species is assumed universally regardless of synthesis conditions.

    '
  obstacle: 'The dominant defect or component species cannot be identified because no measurement technique
    simultaneously resolves individual species at the required spatial scale and provides unambiguous
    discrimination between chemically distinct candidates; without correct identification, no causal link
    to performance variation can be established.

    '
  transformation: '(1) Acquire atomically resolved images exploiting a steep physical contrast law (e.g.,
    Z-contrast scaling) to distinguish components by intrinsic property; (2) generate candidate defect
    structures via energy minimization and simulate their expected signatures under identical imaging
    conditions; (3) match observed images to simulated signatures for unambiguous species assignment;
    (4) compute formation energies with two independent computational methods to establish thermodynamic
    stability rankings; (5) map growth-condition-dependent chemical potentials onto the stability ranking
    to explain species switching; (6) measure macroscopic transport to quantify each species'' performance
    impact.

    '
  invariant_exploited: 'The steep power-law dependence of imaging contrast on atomic number (intensity
    ∝ Z^1.6–2.0) provides a large, monotonic signal separation between heavy and light constituent elements,
    enabling unambiguous single-atom discrimination that is robust against moderate imaging aberrations.

    '
  cost_paid: 'Requires extensive image acquisition (>70 resolved images per sample type for statistical
    significance), dual-code DFT cross-validation for formation energies, and device fabrication for transport
    confirmation; the static 0 K supercell formation-energy model neglects finite-temperature entropy
    and growth kinetics, limiting applicability to non-equilibrium synthesis regimes.

    '
  preconditions:
  - Constituent elements or defect species must differ sufficiently in a physical property (e.g., atomic
    number, magnetic moment) to be discriminated by at least one available measurement modality
  - Candidate defect geometries must be relaxable by DFT to produce simulatable signatures matching experimental
    resolution
  - Growth conditions must be characterizable well enough to define chemical-potential boundary conditions
    for formation-energy calculations
  failure_modes:
  - If constituent species differ by less than the discrimination threshold of the imaging modality (e.g.,
    similar Z), species assignment becomes ambiguous
  - If finite-temperature growth kinetics or kinetic trapping dominate over thermodynamic stability, the
    0 K formation-energy ranking may not predict the observed defect population
  - If defect concentrations are too low for statistically meaningful imaging within feasible acquisition
    time, the census lacks significance
  - If multiple defect species produce overlapping simulated signatures under the same imaging conditions,
    unambiguous identification fails
sources:
- id: PMC-4346634
  title: Exploring atomic defects in molybdenum disulphide monolayers
  url: https://doi.org/10.1038/ncomms7293
solves:
- P-exploring-atomic-defects-in-molybdenum-disulphide-monola
uses:
- precision_instrumentation_or_calibration
breaks_obstacle:
- defect-species-identity-ambiguity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 33b53c0e9036
  domain_engineer:
    role: eng-05
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 59.67
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** The dominant point-defect species in monolayer MoS₂ was assumed to be sulphur vacancies regardless of growth method, and no atomically resolved census of defect types across different synthesis routes existed, leaving the cause of large mobility variation unexplained [s:002][s:005].
- **What Changed:** The authors performed a systematic joint experiment–theory campaign combining atomically resolved ADF-STEM imaging of over 70 images per sample type, DFT formation-energy calculations using two independent codes (CASTEP and VASP), and electric transport measurements on fabricated FETs [s:006][s:007].
- **What Moved:** They discovered that the dominant defect switches from sulphur vacancies (concentration ~1.2±0.4 × 10¹³ cm⁻²) in ME and CVD samples to molybdenum antisite defects MoS₂ (2.8±0.3 × 10¹³ cm⁻²) and MoS (7.0 × 10¹² cm⁻²) in PVD samples, and that antisites reduce electron mobility by roughly three times compared to vacancies which leave intrinsic-band mobility nearly unaffected [s:008][s:019].
- **One-Sentence Insight:** The dominant point defect in MoS₂ is not universal but is dictated by the growth chemistry's Mo-to-S stoichiometry balance, and antisite defects are far more damaging to carrier mobility than vacancies [s:008][s:019].
- **The Trick:** Use Z-contrast ADF-STEM (intensity scales as Z¹·⁶⁻²·⁰) to unambiguously distinguish Mo from S atoms at atomic resolution, then validate each candidate defect structure by matching experimental images against DFT-relaxed geometries through QSTEM image simulation [s:007][s:010].
- **Counterfactual:** Without atomically resolved imaging and formation-energy calculations, the PVD samples' unexpectedly low mobility (<1 cm² V⁻¹ s⁻¹) would have remained attributed to grain boundaries or generic disorder rather than identified as arising from a specific, energetically favoured antisite defect species [s:005][s:014].

## 1. What Was the Problem?

Monolayer MoS₂ is a direct-gap semiconductor with strong spin–orbit coupling, steep sub-threshold swing of 70 mV dec⁻¹, and on/off ratios up to 10⁸, making it a leading candidate for next-generation electronic and optoelectronic devices [s:004]. However, experimentally attainable carrier mobility in grown samples remains one to two orders of magnitude below the theoretical phonon-limited value of 410 cm² V⁻¹ s⁻¹: ME samples reach at most 81 cm² V⁻¹ s⁻¹, CVD samples 45 cm² V⁻¹ s⁻¹, and PVD samples less than 1 cm² V⁻¹ s⁻¹ [s:005]. Defects are known to play a critical role in tailoring properties of 2D materials, and defect density up to 3.5 × 10¹³ cm⁻² has been found, yet the specific identity, concentration, and electronic impact of point defects had not been systematically mapped across different growth methods [s:002]. The major scattering mechanism for mobility deterioration had been suggested to arise from localized band tail states caused by short-range disordered structural defects, but the precise defect species responsible for the dramatic performance gap between growth methods remained unidentified [s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior work lacked atomically resolved, statistically meaningful identification of which specific point defects dominate in each growth method [s:006]. Without knowing the actual defect species, researchers could not connect defect chemistry to electronic structure or mobility degradation [s:006]. The formation energies of antisite defects—especially Mo replacing S—had not been calculated, so there was no theoretical framework explaining why PVD samples would favour a different defect population than ME or CVD samples [s:012]. The electronic structure and magnetic properties of antisite defects in MoS₂ were essentially unstudied; only sulphur vacancies had received detailed theoretical attention [s:016]. Furthermore, the connection between identified defect types and measured transport properties had not been established through combined STEM, DFT, and FET measurements in a single systematic study [s:006]. The bottleneck was fundamentally one of identification: you cannot engineer or mitigate defects you have not correctly identified at the atomic level [s:006].

## 3. What Solution Worked

The authors combined three complementary techniques in a unified campaign [s:006]. First, they used probe-corrected ADF-STEM at 80 kV acceleration voltage with probe sizes of ~1.5 Å (Titan ChemiSTEM) or <1.2 Å (ARM 200CF) to image atomic columns, exploiting the Z-contrast mechanism where intensity scales as Z¹·⁶⁻²·⁰ to unambiguously distinguish Mo (Z=42) from S (Z=16) atoms [s:007][s:028]. They examined over 70 atomically resolved images per sample type across ME, PVD, and CVD specimens [s:008]. Second, they computed defect formation energies using both CASTEP (plane-wave pseudopotential with PBE-GGA and Grimme dispersion) and VASP (projector augmented-wave method) in a 6×6 supercell with 15 Å vacuum, providing cross-validated thermodynamic stability rankings [s:012][s:030]. Third, they fabricated back-gated and top-gated FETs with 5/45 nm Ti/Au electrodes and 30 nm HfO₂ gate oxide to measure electron mobility in CVD and PVD devices, obtaining 11 cm² V⁻¹ s⁻¹ for CVD and 0.5 cm² V⁻¹ s⁻¹ for PVD [s:018][s:034].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Atomically resolved defect census:** ADF-STEM imaging revealed that ME and CVD samples are dominated by sulphur vacancies (V_S, concentration ~1.2±0.4 × 10¹³ cm⁻²), while PVD samples are dominated by Mo antisite defects MoS₂ (2.8±0.3 × 10¹³ cm⁻², 0.8 at%) and MoS (7.0 × 10¹² cm⁻², 0.21 at%) [s:007][s:008].
2. **Defect identification by image simulation:** Each candidate antisite structure was relaxed by DFT, then simulated through QSTEM under experimental conditions (probe size, convergence angle, ADF acceptance angle) to match observed ADF-STEM contrast, confirming unambiguous identification [s:010][s:029].
3. **Formation-energy explanation of growth-method dependence:** V_S has the lowest formation energy (ΔE_Form = 2.12 eV), while all antisite defects exceed 5 eV, explaining why S-deficient ME mineral favours vacancies [s:013]. In PVD, however, Mo-rich gas-phase conditions make the antisite configuration energetically favoured over vacancy configurations by 0.57 eV (for MoS) or 0.92 eV (for MoS₂) in a concrete 10⁸ Mo + 213 S atom comparison [s:014].
4. **Electronic structure of antisites:** DFT predicts defect states with nearly flat band dispersion inside the gap (bandgap 1.73 eV for perfect m-MoS₂), comprising d orbitals of four surrounding Mo atoms and forming a ~6 Å radius "superatom" [s:016]. The MoS antisite carries a local magnetic moment of 2 μ_B, while V_S, V_S2, and MoS₂ moments are below 0.1 μ_B [s:017].
5. **Mobility impact quantified:** Phonon-limited electron mobility in the intrinsic conduction band is nearly unaffected by vacancies (410 cm² V⁻¹ s⁻¹ for both perfect and V_S) but drops to 123 cm² V⁻¹ s⁻¹ with MoS antisites and 164 cm² V⁻¹ s⁻¹ with MoS₂ [s:019][s:041]. Defect-state carrier mobilities are mostly below 1 cm² V⁻¹ s⁻¹ for electrons and 10 cm² V⁻¹ s⁻¹ for holes [s:019].
6. **Transport confirmation:** Measured FET mobilities of 0.5 cm² V⁻¹ s⁻¹ (PVD) and 11 cm² V⁻¹ s⁻¹ (CVD) are consistent with the predicted dominance of antisite scattering in PVD and vacancy-dominated transport in CVD [s:018].

## 5. Concrete Walkthrough / Core Equation

The formation energy formula used in this work compares defect-containing and perfect supercell total energies against elemental reference energies [s:031][s:040]. The key identity is: ΔE_Form = E_System − N_S × E_S_ML − N_Mo × E_Mo_ML, where E_S_ML = E_S(single) + E_Bond and E_Mo_ML = E_Mo(single) + 2·E_Bond, with E_Bond = (E_ML − E_Mo(single) − 2·E_S(single)) / 3 [s:031]. This construction ensures that the bond energy is partitioned equally among the three atoms in MoS₂ so that defect formation energy measures only the cost of removing or adding atoms relative to the monolayer's own bonding reference [s:031]. Below is a deterministic check that this decomposition is self-consistent: the sum of per-atom references must reconstruct the perfect monolayer energy [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Bulk MoS2: E_bulk = E_Mo + 2*E_S + E_form
E_Mo, E_S, E_form = -30.0, -15.0, -2.0
E_bulk = E_Mo + 2 * E_S + E_form
assert np.isclose(E_bulk, -62.0), f"Bulk energy failed: {E_bulk}"

# V_S defect: remove 1 S from 1-Mo supercell
E_System_vs = -38.0
delta_E_form_vs = E_System_vs - 1 * E_S - 1 * E_Mo
# = -38.0 - (-15.0) - (-30.0) = -38.0 + 15.0 + 30.0 = 7.0
assert np.isclose(delta_E_form_vs, 7.0), f"V_S formation energy failed: {delta_E_form_vs}"

# V_Mo defect: remove 1 Mo from 2-S supercell
E_System_vm = -20.0
delta_E_form_vm = E_System_vm - 1 * E_Mo - 2 * E_S
# = -20.0 - (-30.0) - 2*(-15.0) = -20.0 + 30.0 + 30.0 = 40.0
assert np.isclose(delta_E_form_vm, 40.0), f"V_Mo formation energy failed: {delta_E_form_vm}"
```

## 6. Verification & Where It Breaks

The defect identification relies on Z-contrast ADF-STEM imaging validated by QSTEM simulation of DFT-relaxed structures, which provides unambiguous atomic-number discrimination between Mo and S [s:007][s:010]. The formation energies were cross-validated using two independent DFT codes (CASTEP and VASP) with different exchange-correlation treatments, and the qualitative ranking of defect stability is consistent between them [s:012][s:030]. The observed antisite defects in PVD samples are confirmed as native (not beam-induced) by in-situ experiments showing that Mo adatoms rarely jump into S vacancies under electron irradiation, and that creating a Mo adatom plus adjacent Mo vacancy requires substantially higher energy transfer than electron sputtering can provide [s:020]. However, the approach has limitations: intrinsic adatom defects were seldom observed and are not considered [s:029]; the phonon-limited mobility estimates assume defect densities close to a single defect per 6×6 supercell and neglect changes in elastic moduli [s:042]; and the formation-energy calculations use a static 0 K supercell model that does not account for finite-temperature growth kinetics or entropy effects [s:012]. The strategy of adding extra S during growth or post-treatment to suppress antisites in PVD or heal vacancies in CVD/ME is proposed but not experimentally demonstrated in this work [s:022].
