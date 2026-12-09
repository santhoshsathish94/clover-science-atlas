---
schema_version: '2.1'
id: PMC-6573036
kind: solved_problem
title: Simulating human exposure to indoor airborne microplastics using a Breathing
  Thermal Manikin
year: 2019
streams:
- earth-climate
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 87d5885b3242367c9e8efa6b55cab2799eda16a5861ec1c203b610ba3f610730
one_sentence_insight: Humans are ubiquitously exposed to indoor airborne microplastics,
  with polyester dominating at 81% of identified synthetic particles across measured
  apartments.
the_trick: A Breathing Thermal Manikin heated to 1.5 Met metabolic output creates
  a realistic warm-air boundary layer that draws inhaled air from the same lower-room
  zone a real person would breathe from, paired with automated FPA-µFTIR-Imaging spectroscopy
  (MPhunter software) that eliminates analyst pre-sorting bias across millions of
  spectra. Together these ensure both the exposure dose and the particle identification
  reflect reality rather than sampling artifacts.
counterfactual: Without the manikin's thermal boundary layer, a conventional static
  air sampler would miss the locally mixed airstream near the breathing zone, systematically
  underestimating or misrepresenting the actual inhaled particle dose. Without MPhunter
  automation, manual spectral sorting would reintroduce analyst-dependent selection
  bias, defeating the purpose of high-resolution spectroscopic imaging.
enabling_conditions:
- Breathing Thermal Manikin with realistic sensible heat output (105 W) and controlled
  breathing mechanics (14.26 breaths/min, 0.82 L tidal volume)
- FPA-µFTIR-Imaging spectroscopy with focal-plane array detector enabling full-window
  automated scanning
- MPhunter software correlating raw and derivative spectra against 100+ reference
  spectra without analyst intervention
- Silver membrane filters with 0.8 µm pore size capturing particles down to 11 µm
  major dimension
- HEPA-filtered laboratory environment and contamination controls limiting background
  to ~4.2% of measured particles
problem_structure:
  objects: Airborne microplastic particles (fibres and fragments) suspended in indoor
    air, collected on membrane filters, characterized by spectroscopic polymer identification
    and morphometric dimensions (major/minor axis, length-to-width ratio).
  unknown: Concentration (particles m⁻³), polymer type distribution, and size distribution
    (D50 major and minor dimension) of microplastics in the human breathing zone across
    different indoor environments.
  constraints: Detection limited to particles ≥11 µm major dimension (5.5 µm minor);
    contamination from procedural blanks at 7.7 ± 3.8 particles per blank; only three
    apartments sampled with three consecutive (non-replicate) 24-hour samples each;
    spectral database limited to 100+ reference polymer spectra.
  objective: Quantify real-world human exposure dose to airborne microplastics in
    the breathing zone and characterize particle size and polymer type distributions
    to assess inhalation health risk.
  regime: Indoor residential environments with natural ventilation; particle sizes
    from ~11 µm to tens of micrometres; 24-hour integrated sampling at ~0.7 L/min
    flow rate yielding ~16.8 m³ per sample.
  invariants: Polymer identity of each detected particle is determined by spectral
    fingerprint matching independent of analyst; particle morphology (fibre vs fragment)
    classified by length-to-width ratio threshold of 3; sampling volume and flow rate
    held constant across all locations.
failed_attempts:
- approach: Manual particle sorting followed by ATR-FTIR spectroscopic identification
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Manual sorting introduced analyst-dependent selection bias and could
    only examine fibres down to a major dimension of 50 µm, missing the smaller particles
    most relevant to deep-lung deposition.
  span: s:020
- approach: Standard static air samplers placed in rooms without thermal boundary
    layer simulation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Static samplers do not replicate the warm-air boundary layer flow
    around a human body, so they fail to capture the locally mixed airstream in the
    actual breathing zone, yielding exposure measurements that do not reflect what
    a real person inhales.
  span: s:029
- approach: High-resolution FPA-µFTIR-Imaging without automated analysis software
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Each scan produces approximately 22.5 GB or 3.2 million spectra,
    overwhelming conventional analysis software and requiring substantial manual work
    that reintroduced the very analyst bias the technique was meant to eliminate.
  span: s:034
operator_interface:
  requires:
  - A physical emission or shedding source producing detectable particles in a bounded
    domain
  - A reference spectral library covering the target particle classes with sufficient
    spectral resolution
  - A controlled-volume sampling geometry that replicates the relevant boundary-layer
    flow of the real receiver
  - A known detection-limit floor below which particles are invisible to the measurement
    apparatus
  produces:
  - Unbiased particle-type identification and size distribution free of analyst pre-sorting
    bias
  - Quantified concentration-size inverse scaling relationship (R² reported) across
    sampling locations
  - Reproducible exposure-dose estimates grounded in realistic inhalation-zone airflow
  conflicts_with:
  - When target particles are below the apparatus detection-limit floor (e.g., sub-micrometric
    or nanoparticle regime), the operator returns zero signal and cannot distinguish
    absence from undetectability
  - When the reference spectral library lacks coverage for a particle class, those
    particles are silently omitted, producing a biased low estimate
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: biomimetic_boundary_layer_sampling_with_automated_spectral_classification
  abstract_form: 'A biomimetic receiver that replicates the thermal-boundary-layer
    flow of the real target organism, combined with automated derivative-based spectral
    matching against a reference library, replaces manual pre-sorting and static sampling
    to yield unbiased particle-type identification and concentration-size scaling
    in a bounded domain.

    '
  before_state: 'A bounded domain containing a heterogeneous mixture of particulate
    matter of unknown composition and size, with a receiver whose inhalation zone
    is subject to a thermal boundary layer that a static sampler cannot replicate,
    and where the spectral data volume from high-resolution scanning exceeds manual
    analysis capacity.

    '
  obstacle: 'Two coupled obstructions: (1) static samplers fail to capture the locally
    mixed airstream near the receiver''s breathing zone, systematically misrepresenting
    the inhaled dose; (2) manual spectral pre-sorting introduces analyst-dependent
    selection bias and cannot scale to millions of spectra, defeating the purpose
    of high-resolution automated detection.

    '
  transformation: 'Replace the static sampler with a thermally actuated manikin that
    generates a realistic convective boundary layer and controlled volumetric flow,
    ensuring inhaled air is drawn from the same lower-domain region as the real receiver;
    simultaneously replace manual spectral sorting with automated pixel-level matching
    of raw, first-derivative, and second-derivative spectra against a curated reference
    library, eliminating analyst bias and scaling to full-domain scans.

    '
  invariant_exploited: 'The thermal boundary layer around a heated body creates a
    reproducible convective flow structure (governed by Rayleigh-number scaling) that
    is invariant across sampling sessions when metabolic rate and geometry are held
    fixed; the spectral derivative correlations are invariant to baseline offsets
    and multiplicative scattering, exploiting the fact that polymer-specific absorption
    features persist in derivative space.

    '
  cost_paid: 'A hard detection-limit floor (11 µm major dimension) means sub-threshold
    particles are invisible; contamination from procedural blanks (4.2% of measured
    particles) is uncorrected; the thermal manikin approximates but cannot replicate
    branching airway geometry, so deposition fractions remain approximate; the reference
    library must be pre-built and maintained, limiting identification to covered polymer
    classes.

    '
  preconditions:
  - The particle population must contain species whose spectral signatures are represented
    in the reference library
  - The thermal boundary layer of the manikin must be calibrated to match the metabolic
    heat output and posture of the real receiver
  - The sampling volume and duration must be sufficient to accumulate detectable particle
    counts above the contamination floor
  - The spectral scanning resolution must be fine enough to resolve particles down
    to the desired detection-limit floor
  failure_modes:
  - If the reference library lacks a polymer class present in the sample, those particles
    are silently missed, biasing concentration and composition estimates downward
  - If ambient contamination exceeds the in-situ particle concentration, the signal-to-contamination
    ratio collapses and results become uninterpretable
  - If the manikin's thermal output or breathing parameters are mis-calibrated relative
    to the real receiver, the boundary-layer flow diverges and the sampled air volume
    does not represent the true inhalation zone
  - At very low concentrations (near the detection floor), Poisson counting noise
    dominates and the inverse concentration-size scaling relationship becomes statistically
    unreliable
sources:
- id: PMC-6573036
  title: Simulating human exposure to indoor airborne microplastics using a Breathing
    Thermal Manikin
  url: https://doi.org/10.1038/s41598-019-45054-w
solves:
- P-simulating-human-exposure-to-indoor-airborne-microplasti
uses:
- thermal-boundary-layer-breathing-manikin
- automated-spectral-derivative-matching
- inverse-concentration-size-scaling
breaks_obstacle:
- analyst-bias-in-manual-particle-sorting
- unrealistic-boundary-layer-in-static-sampling
- spectral-data-volume-overwhelms-manual-analysis
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 78bce832d42c
  domain_engineer:
    role: eng-07
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 58.42
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-08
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
- **One-Sentence Insight:** Humans are ubiquitously exposed to indoor airborne microplastics, with measured concentrations between 1.7 and 16.2 particles m⁻³ across three apartments, and polyester was the predominant synthetic polymer at 81% of all identified synthetic particles [s:002].
- **The Trick:** A Breathing Thermal Manikin heated to simulate a human body creates a realistic boundary layer airflow, ensuring that inhaled air is drawn from the same lower-room region a real person would breathe from, yielding a truer exposure dose than a standard static air sampler [s:029][s:020].
- **Counterfactual:** Without the manikin's thermal boundary layer, a conventional static air sampler would miss the locally mixed airstream near the breathing zone, systematically underestimating or misrepresenting the actual inhaled particle dose [s:020].

## 1. What Was the Problem?
Humans are potentially exposed to microplastics through food, drink, and air, but the airborne pathway was the least understood [s:002]. Most microplastics originate from breakdown of clothing, car tires, and mismanaged plastic waste, and indoor furnishings continuously shed plastic fragments through wear and tear [s:003]. These airborne particles may carry adsorbed micropollutants like PAHs and metals, plus unreacted monomers, additives, dyes, and pigments that could cause adverse health effects [s:005]. A crucial concern is whether inhaled particles are small enough to reach the deep lung: only particles below 5 µm and certain fibrous particles can deposit in the alveoli, though longer fibres tend to evade mucociliary clearance and persist in lung tissue [s:004]. Prior to this study, only a few studies had addressed potential human exposure to airborne microplastics, and none had used state-of-the-art automated spectroscopic imaging [s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was analytical: detecting and identifying microplastics down to a few micrometres in air samples requires spectroscopic methods that avoid analyst bias [s:006]. Previous studies relied on manual sorting followed by ATR-FTIR, which introduced analyst-dependent selection bias and could only examine fibres down to a major dimension of 50 µm [s:020]. Standard air sampling devices also failed to replicate the human boundary layer flow — the warm air layer that forms around a heated body and transports inhaled air from lower room regions to the mouth or nose [s:029]. Without this realistic airflow, exposure measurements would not reflect what a real person actually breathes in. Furthermore, the sheer volume of spectral data produced by high-resolution FPA-µFTIR-Imaging — approximately 22.5 GB or 3.2 million spectra per scan — overwhelmed conventional analysis software, requiring substantial manual work that reintroduced the very bias the technique was meant to eliminate [s:034].

## 3. What Solution Worked
The study deployed a Breathing Thermal Manikin made of aluminium and glass fibre, heated to simulate a human body at 1.5 Met (105 W sensible heat) with a seated metabolic rate, connected to a mechanical artificial lung with two pneumatic pistons producing 14.26 breaths per minute at 0.82 l per minute tidal volume [s:029][s:030]. Air was drawn through a 9 mm mouth intake onto 20 mm silver membrane filters (0.8 µm pore size) over 24-hour periods, collecting 16.8 m³ of air per sample [s:030][s:031]. Samples were transferred to ZnSe windows and analyzed by FPA-µFTIR-Imaging spectroscopy using an Agilent 620 FTIR microscope with a 128 × 128 pixel FPA detector [s:033]. The critical analytical innovation was MPhunter software, which automatically correlated raw spectra, first derivatives, and second derivatives against a custom database of over 100 reference spectra, eliminating analyst bias and producing unbiased particle maps [s:034]. This combined approach yielded quantitative data on particles down to 11 µm major dimension [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Thermal manikin placement:** The manikin was seated at a table (~110 cm height) in three naturally ventilated apartments of different building types, heated to simulate human sensible heat output, creating a realistic boundary layer flow that draws inhaled air from the same lower-room zone a real occupant would breathe from [s:029][s:028].
2. **Controlled breathing simulation:** Twin pneumatic pistons driven by an electric motor produced a consistent airflow of 14.26 min⁻¹ frequency and 0.82 l min⁻¹ volume flow, sampling 16.8 m³ of air over 24-hour periods while residents carried out normal activities [s:030].
3. **Filtration onto silver membranes:** Air was drawn through a copper pipe to a steel/aluminium filter holder with 13 mm active diameter, where particles were captured on 0.8 µm pore silver membranes pre-flushed with N5.0 nitrogen [s:031].
4. **Sample transfer to ZnSe windows:** Filters underwent 5-minute sonication in ethanol, then the suspension was deposited onto pre-heated ZnSe windows in compression cells and dried at 55 °C for 48 hours, all within a HEPA-filtered lab environment [s:032].
5. **Automated spectroscopic identification:** The entire ZnSe window (78.5 mm² active area) was scanned in transmission mode; MPhunter automatically matched each pixel spectrum against 100+ reference spectra using raw, first-derivative, and second-derivative correlations, producing particle maps without analyst pre-sorting [s:033][s:034].
6. **Quantification and size characterization:** Particles were classified as fibres (length-to-width ratio > 3) or fragments (ratio ≤ 3), with major and minor dimensions measured automatically via elliptical approximation, validated against manual measurements of 100 randomly chosen particles (p = 0.986 for fragment major dimension) [s:035][s:015].
7. **Results:** All nine samples contained microplastics at concentrations of 1.7–16.2 NMP m⁻³; polyester dominated at 81%, followed by polyethylene (6%) and nylon (5%); MP were on average 23% smaller than nonsynthetic protein-based particles by major dimension D50 [s:002][s:013][s:025].

## 5. Concrete Walkthrough / Core Equation
The paper reports a negative correlation between MP exposure concentration and the median particle size (D50): as concentration increases, D50 decreases, with R² = 0.702 for major dimension and R² = 0.735 for minor dimension [s:025]. This means higher-concentration locations produce smaller median particles. We can verify this inverse relationship algebraically using the three location-level data points from Table 1 [s:017]. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Location-level MP exposure concentrations (NMP m^-3) from [s:011]
conc = np.array([3.4, 10.6, 14.0])

# Location-level MP D50 major dimension (µm) from Table 1 [s:017]
d50_major = np.array([41, 36, 35])

# Verify negative correlation: compute Pearson r and check sign
r = np.corrcoef(conc, d50_major)[0, 1]
assert r < 0, f"Expected negative correlation, got r={r:.4f}"

# Verify R^2 is positive and less than 1
r_squared = r ** 2
assert 0 < r_squared < 1, f"R^2 out of range: {r_squared:.4f}"

# Verify D50 decreases monotonically as concentration increases
# (L1 lowest conc, highest D50; L3 highest conc, lowest D50)
assert d50_major[0] > d50_major[1] > d50_major[2], \
    "D50 major dimension should decrease with increasing concentration"

# Verify the reported R^2 values are plausible for this data
# Paper reports R^2 = 0.702 for major dimension [s:025]
assert r_squared > 0.4, f"R^2={r_squared:.4f} too low to match paper's 0.702"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The study's contamination controls showed 7.7 ± 3.8 MP per procedural blank, representing an overall contamination of only 4.2 ± 5.7% of measured particles, though results were not corrected for this background [s:008]. The automated MPhunter software was validated against manual measurements of 100 particles, showing no significant difference for fragment-like shapes (major dimension p = 0.986; minor dimension p = 0.092) [s:015]. However, the detection limit of 11 µm (major dimension) and 5.5 µm (minor dimension) means that smaller fragments, sub-micrometric particles, and nanoplastics — which are precisely the sizes most likely to reach deep airways — were undetected [s:026][s:035]. The overall median D50 of 36 µm suggests most inhaled particles deposit by impaction in the upper airways and are cleared by the mucociliary escalator, but the study cannot rule out that smaller, more dangerous particles were present below the detection threshold [s:026]. The BTM also cannot replicate the complexity of branching human airways, so deposition fractions are approximations [s:020]. Finally, with only three apartments and three consecutive (non-replicate) samples per location, inter-location variability was significant (p = 0.041) but intra-location variability ranged widely (16–77% for MP), limiting generalizability [s:022][s:028].
