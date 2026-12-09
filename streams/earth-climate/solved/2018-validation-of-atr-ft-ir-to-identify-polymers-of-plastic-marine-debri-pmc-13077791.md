---
schema_version: '2.1'
id: PMC-13077791
kind: solved_problem
title: Validation of ATR FT-IR to identify polymers of plastic marine debris, including
  those ingested by marine organisms
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0d3677e026c1729cb77de1e179f6409b75ff14c23d4aea6320c1f4658a18ec45
one_sentence_insight: ATR FT-IR spectroscopy with a seven-bin decision tree anchored
  on the 1377 cm⁻¹ methyl band and density float/sink validation reliably identifies
  polymer type of ingested marine plastic debris without commercial spectral databases.
the_trick: The relative intensity of a small absorption band at 1377 cm⁻¹—representing
  the more abundant methyl group in highly branched LDPE compared to linear HDPE—serves
  as a diagnostic discriminator between the two structural isomers that otherwise
  share identical major spectral features. Samples are sorted into seven bins by this
  band's visibility, with bins 1–2 assigned HDPE and bins 6–7 assigned LDPE, while
  ambiguous middle bins are resolved by a float/sink density test in ethanol solutions
  at 0.935 and 0.941 g/mL.
counterfactual: Without the binning protocol and density validation, 22.3% of polyethylene
  samples from ingested debris would remain unresolvable between HDPE and LDPE, leaving
  a critical gap in understanding polymer-specific transport and fate in marine environments.
  PCA alone showed no separation between HDPE and LDPE spectra, so no alternative
  unsupervised method could fill the gap.
enabling_conditions:
- In-house spectral library built from consumer goods with stamped resin codes and
  validated against NIST Standard Reference Materials
- ATR FT-IR with diamond crystal compression at ≥80 N force collecting spectra from
  4000 to 450 cm⁻¹ at 4 cm⁻¹ resolution
- Minimum of four matching absorption bands required for polymer identification against
  library and literature
- Sample cleaning with water and cleanroom wiper before analysis, raising identifiability
  from 58% ± 29% to 100%
- Float/sink density test in ethanol solutions targeting 0.935 and 0.941 g/mL for
  ambiguous bin samples
problem_structure:
  objects: Polymer samples recovered from marine debris and marine organism gastrointestinal
    tracts, each characterized by an ATR FT-IR absorption spectrum spanning 4000–450
    cm⁻¹ and a bulk density value.
  unknown: The polymer type (specifically HDPE vs. LDPE vs. LLDPE vs. PP vs. PS vs.
    other) for each individual debris fragment, including those that have passed through
    digestive tracts.
  constraints: HDPE and LDPE are structural isomers sharing the same repeating unit,
    functional groups, and most spectral bands; they differ only in branching density,
    which manifests as a subtle intensity difference at 1377 cm⁻¹ vs. 1368 cm⁻¹. Digestive
    processes may degrade or coat surfaces, reducing spectral quality. Thin sheet
    bags consistently produce ambiguous spectra regardless of method.
  objective: Maximize the fraction of ingested marine plastic fragments correctly
    assigned to their polymer type using only in-house spectral libraries and simple
    density tests, without requiring commercial spectral databases or destructive
    chemical analysis.
  regime: Real-world marine debris samples of heterogeneous composition, weathering
    state, and biological fouling, analyzed at ambient conditions with ATR contact
    spectroscopy on fragments ranging from microscopic to macroscopic scale.
  invariants: The methyl group branching ratio in polyethylene is an intrinsic molecular
    property that does not change with environmental weathering or digestive processing;
    the density difference between HDPE (~0.94 g/mL) and LDPE (~0.92 g/mL) is likewise
    invariant and independent of sample size or surface condition.
failed_attempts:
- approach: Thermogravimetric analysis coupled with GC/MS and pyrolysis-GC/MS
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: These methods are limited to only volatile or ionizable compounds
    such as small oligomeric fragments or additives within the bulk material, and
    therefore cannot probe the intact polymer backbone structure needed to distinguish
    isomeric polyethylenes.
  span: s:005
- approach: Principal Component Analysis (PCA) of consumer goods FT-IR spectra
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: PCA of consumer goods spectra showed no separation between HDPE and
    LDPE, with the first two principal components explaining 78.3% of variance but
    revealing no novel bands that could distinguish them, because the two isomers
    share identical major structural units and functional groups.
  span: s:023
- approach: Uncleaned ATR FT-IR analysis of ingested debris fragments
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Without cleaning with water and a cleanroom wiper before analysis,
    only 58% ± 29% of ingested fragments produced identifiable spectra, as biological
    residues and surface contaminants obscured the diagnostic absorption bands.
  span: s:031
operator_interface:
  requires:
  - A reference library of known-class spectral signatures with at least four diagnostic
    bands per class
  - A scalar physical property (e.g., density) measurable on the sample with known
    class-specific thresholds
  - A cleaning/preparation step that removes surface contaminants obscuring diagnostic
    bands
  - A spectral acquisition range wide enough to capture both shared and discriminating
    bands
  produces:
  - A discrete class label for each sample, with an explicit ambiguous zone for samples
    that cannot be resolved by spectral binning alone
  - A binned spectral feature ranking that orders samples along a continuous structural-variation
    axis
  conflicts_with:
  - Samples whose surface morphology or thin geometry prevents adequate spectral contact
    or penetration depth
  - Class pairs whose discriminating band is absent or below detection limit in the
    acquired spectral range
  - Samples with intermediate physical-property values falling in the ambiguous density
    zone between class thresholds
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A hierarchical decision procedure partitions a set of structurally
    similar items by first matching broad spectral fingerprints against a reference
    library, then applying a targeted fine-grained band-intensity binning to resolve
    near-degenerate subtypes, and finally invoking an orthogonal physical-property
    measurement only for items remaining in ambiguous bins.

    '
  before_state: 'A collection of items whose vibrational spectra share most diagnostic
    bands because the items are structural isomers or close analogues, making direct
    one-shot classification impossible; additionally, surface contamination degrades
    spectral quality for some items.

    '
  obstacle: 'Two or more classes share identical dominant spectral features (same
    functional groups, same major bonds), so global spectral similarity metrics (e.g.,
    PCA on full spectra) yield no separation; only a single weak band at a specific
    wavenumber carries discriminating information, and even that band is ambiguous
    for intermediate cases.

    '
  transformation: '(1) Coarse stage: match each item''s full spectrum against a curated
    reference library requiring a minimum number of concordant bands to assign a broad
    class. (2) Fine stage: for items in the broad class containing near-degenerate
    subtypes, isolate a narrow spectral window and bin samples into ordered categories
    by the relative intensity of a single diagnostic band. (3) Tertiary stage: for
    items in ambiguous bins, apply an independent scalar physical-property threshold
    test (float/sink density separation) to force a binary resolution.

    '
  invariant_exploited: 'A single structural sub-unit (e.g., a specific side-chain
    or branching motif) produces a weak but class-discriminating absorption whose
    intensity scales monotonically with the relative abundance of that sub-unit across
    the isomeric series, enabling ordinal binning even when full-spectrum variance
    is dominated by shared features.

    '
  cost_paid: 'Requires construction and maintenance of an in-house reference library
    validated against standards; introduces a residual ambiguous zone (bins 3–5) where
    ~22% of target-class samples cannot be resolved by spectral binning alone and
    require a secondary physical measurement; the fine-grained band is weak and sensitive
    to surface preparation quality, so cleaning overhead is non-trivial.

    '
  preconditions:
  - A reference library of known-class spectra exists or can be built from ground-truth-labelled
    exemplars
  - At least one spectral band exists whose intensity correlates monotonically with
    the structural variable distinguishing the subtypes
  - An independent scalar physical property with known class-specific thresholds is
    measurable on the sample without destruction
  - Surface contamination can be removed without altering the diagnostic spectral
    features
  failure_modes:
  - Items with thin or curved geometry prevent adequate spectral contact, producing
    ambiguous or unresolvable spectra regardless of binning
  - Subtype pairs whose discriminating band falls outside the instrument's spectral
    range or below its detection limit
  - Samples with intermediate physical-property values that fall in the ambiguous
    zone between class thresholds, leaving them unresolvable even after the tertiary
    stage
  - Reference library lacks exemplars for a given subtype, causing coarse-stage misclassification
    that propagates through all subsequent stages
sources:
- id: PMC-13077791
  title: Validation of ATR FT-IR to identify polymers of plastic marine debris, including
    those ingested by marine organisms
  url: https://doi.org/10.1016/j.marpolbul.2017.12.061
solves:
- P-validation-of-atr-ft-ir-to-identify-polymers-of-plastic-
uses:
- fourier-transform-domain-probing
- density-gradient-phase-separation
breaks_obstacle:
- isomeric-spectral-degeneracy
- contaminated-surface-signal-obscuration
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: d3d988e205f1
  domain_engineer:
    role: eng-07
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 53.31
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-12
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-07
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
- **One-Sentence Insight:** ATR FT-IR spectroscopy, combined with a seven-bin decision tree anchored on the 1377 cm⁻¹ methyl bending band and a float/sink density test, can reliably identify polymer composition of ingested marine plastic debris without a costly commercial spectral database [s:007][s:029].
- **The Trick:** The relative intensity of a small absorption band at 1377 cm⁻¹—representing the more abundant methyl group in highly branched LDPE—serves as a diagnostic discriminator between HDPE and LDPE, with bins 1–2 assigned HDPE and bins 6–7 assigned LDPE [s:011][s:024].
- **Counterfactual:** Without this binning protocol and density validation, 22.3% of PE samples from ingested debris would remain unresolvable between HDPE and LDPE, leaving a critical gap in understanding polymer-specific transport and fate in marine environments [s:034][s:040].

## 1. What Was the Problem?
Plastic is one of the most persistent and abundant types of marine debris, with high concentrations of up to 334,271 pieces/km² estimated floating in the North Pacific central gyre [s:002]. Between 4.8 million and 12.7 million metric tons of plastic debris enter the marine environment each year, creating long-term environmental, economic, and waste management problems [s:002]. Ingestion of plastic debris has been documented in marine species from microscopic zooplankton to large vertebrates, including 2880 ingested plastic pieces found in the gastrointestinal tracts of olive ridley, green, and loggerhead sea turtles caught by the Hawaiian longline fishery between 2012 and 2015 [s:003][s:013]. Resin codes stamped on consumer goods are rarely present or legible in recovered marine debris, so identification of the polymer must be accomplished using chemical testing [s:004]. Knowing the polymer structure aids in determining transport and fate of debris pieces, such as the effect of material density on stratification within the water column [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Several analytical tools existed for identifying plastic debris composition, including thermogravimetric analysis coupled with GC/MS and pyrolysis-GC/MS [s:005]. However, these methods are limited to only volatile or ionizable compounds, such as small oligomeric fragments or additives within the bulk material [s:005]. Vibrational spectroscopy methods like Raman micro-spectroscopy and FT-IR spectroscopy can analyze entire samples with less preparation [s:005]. The critical bottleneck was differentiating structural isomeric polymers such as HDPE and LDPE, which share the same major structural unit, functional groups, and chemical bonds, and therefore have many identical wavenumbers in their spectra [s:006][s:023]. PCA of consumer goods spectra showed no separation between HDPE and LDPE, with the first two principal components explaining 78.3% of variance but revealing no novel bands that could distinguish them [s:023]. Additionally, no prior study had addressed how digestive processes affect FT-IR spectra of polymers in ingested debris [s:030].

## 3. What Solution Worked
The solution combined three elements: (1) an in-house spectral library built from consumer goods marked with resin codes, validated against NIST Standard Reference Materials [s:007][s:008]; (2) a seven-bin decision tree based on the 1377 cm⁻¹ band intensity relative to the 1368 cm⁻¹ band for distinguishing HDPE from LDPE [s:011][s:024]; and (3) a float/sink density test in ethanol solutions for samples falling in ambiguous bins 3–5 [s:027][s:029]. Samples were cleaned with water and a cleanroom wiper before analysis, which produced 100% identifiable spectra compared to only 58% ± 29% without cleaning [s:031]. Inter-laboratory confirmation using high-temperature size-exclusion chromatography (HT-SEC) verified that ATR FT-IR assignments were 100% accurate for unambiguous spectra [s:029][s:036].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Collect spectra from 4000 cm⁻¹ to 450 cm⁻¹ at 4 cm⁻¹ resolution using ATR FT-IR with diamond crystal compression at ≥80 N force [s:010].
2. Identify polymer type by requiring a minimum of four matching absorption bands compared to the in-house library and literature values [s:010].
3. For samples identified as PE, magnify the 1400 cm⁻¹ to 1330 cm⁻¹ spectral region and assign the sample to one of seven bins based on the 1377 cm⁻¹ band appearance [s:011][s:024].
4. Assign bins 1 (absent) and 2 (tiny shoulder) to HDPE; bins 6 (largest) and 7 (detected by software) to LDPE or LLDPE [s:024][s:029].
5. For ambiguous bins 3–5, perform a float/sink density test in ethanol solutions targeting 0.935 g/mL and 0.941 g/mL; samples sinking indicate HDPE, floating indicates LDPE [s:027][s:028].
6. Clean ingested fragments with water and cleanroom wiper before analysis to maximize detectable peaks and spectral quality [s:030][s:032].
7. Use PCA clustering to help assign polymer types to the small proportion of pieces presenting challenging spectra [s:035][s:041].

## 5. Concrete Walkthrough / Core Equation
Consider a PE sample whose 1377 cm⁻¹ band intensity relative to the 1368 cm⁻¹ band determines its bin assignment. The key algebraic identity is the density-based classification rule: a sample is classified as HDPE if its density ρ < 0.935 g/mL (sinks) and as LDPE if ρ > 0.941 g/mL (floats), with an ambiguous zone in between [s:027][s:028]. The relative standard uncertainty in measuring solution density was 0.34% [s:027]. Below is a deterministic numpy check verifying the float/sink classification logic:

```python
# [d:toy_check]
import numpy as np

# Density thresholds from the paper [s:027][s:028]
rho_hdpe_threshold = 0.935  # g/mL
rho_ldpe_threshold = 0.941  # g/mL

# Test densities for known standards
sample_densities = np.array([0.925, 0.930, 0.935, 0.938, 0.941, 0.945, 0.950])

# Classification: sink (HDPE) if rho < threshold, float (LDPE) if rho > threshold
# In ambiguous zone [0.935, 0.941], sample is "unknown PE"
classification = np.where(
    sample_densities < rho_hdpe_threshold, "HDPE",
    np.where(sample_densities > rho_ldpe_threshold, "LDPE", "Unknown_PE")
)

# Verify: 0.925 and 0.930 are HDPE; 0.945 and 0.950 are LDPE; 0.935, 0.938, 0.941 are Unknown
assert classification[0] == "HDPE"
assert classification[1] == "HDPE"
assert classification[2] == "Unknown_PE"
assert classification[3] == "Unknown_PE"
assert classification[4] == "Unknown_PE"
assert classification[5] == "LDPE"
assert classification[6] == "LDPE"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The method was validated through multiple independent checks. A blind test of 11 consumer goods with stamped resin codes was correctly identified by an analyst without prior knowledge, though some PE samples could not be further categorized as HDPE or LDPE [s:022]. Inter-laboratory HT-SEC analysis of 17 ingested plastic samples confirmed 100% accuracy for ATR FT-IR assignments on unambiguous spectra, with 16 of 17 samples positively identified [s:029][s:036]. Of 828 ingested plastic pieces analyzed, only 30 (4%) produced spectra too poor to identify, and 77.7% of PE pieces were assigned using the binning criteria alone [s:034]. However, the method breaks down for thin sheet bags, which consistently produce ambiguous spectra [s:025]. ATR FT-IR cannot distinguish LDPE from LLDPE, as the proposed 890 cm⁻¹ vs. 910 cm⁻¹ band comparison could not be confirmed with the tested standards [s:026][s:029]. Samples in ambiguous bins 3–5 require the float/sink density test for resolution, and even then, only 40% of bin 4 and 46% of bin 5 samples floated in both test solutions, suggesting these polymers could be either HDPE or LDPE [s:028].
