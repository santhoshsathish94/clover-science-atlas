---
schema_version: '2.1'
id: PMC-13077791
kind: solved_problem
title: Validation of ATR FT-IR to identify polymers of plastic marine debris, including those ingested
  by marine organisms
year: 2018
streams:
- earth-climate
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 0d3677e026c1729cb77de1e179f6409b75ff14c23d4aea6320c1f4658a18ec45
one_sentence_insight: ATR FT-IR spectroscopy identifies ingested marine plastic polymers by binning the
  1377 cm⁻¹ methyl-band intensity into seven decision bins with a density-test fallback for ambiguous
  cases.
the_trick: 'The relative intensity of a small CH₃ bending absorption band at 1377 cm⁻¹ within the 1400–1330
  cm⁻¹ spectral window serves as a branching-content proxy: absent or tiny means HDPE, dominant means
  LDPE, and intermediate readings trigger a supplementary ethanol float/sink density test at 0.935 and
  0.941 g/mL. This seven-bin decision tree converts a continuous spectral ambiguity into discrete, actionable
  classifications without requiring expensive spectral libraries.'
counterfactual: Without the seven-bin criterion and density fallback, 22.3% of polyethylene samples would
  remain unresolvable even after ATR FT-IR analysis, and thin bag fragments consistently produce the most
  ambiguous spectra. PCA alone cannot separate HDPE from LDPE because both polymers share identical major
  structural units and overlapping wavenumbers.
enabling_conditions:
- In-house spectral library built from consumer goods with known resin codes
- Surface cleaning with water and cleanroom wiper raising identification rate from 58% to 100%
- Minimum four matching absorption bands required for polymer acceptance
- Two-solution ethanol float/sink density test at 0.935 g/mL and 0.941 g/mL for ambiguous PE bins
- PCA ordination on absorbance data to cluster unknown spectra near known polymer groups
problem_structure:
  objects: Polymer fragments (HDPE, LDPE, LLDPE, PETE, PP, PS, PVC) collected as weathered, biofouled
    marine debris; each fragment yields an ATR FT-IR absorbance spectrum spanning 4000–450 cm⁻¹ at 4 cm⁻¹
    resolution.
  unknown: 'The polymer type (specifically the isomeric polyethylene variant: HDPE vs. LDPE vs. LLDPE)
    of each ingested or environmental plastic fragment.'
  constraints: HDPE and LDPE share identical major structural units, functional groups, and chemical bonds,
    producing many overlapping IR wavenumbers; only a small CH₃ bending band at 1377 cm⁻¹ differs in intensity.
    Biological surface residue degrades spectral quality. Thin sheet bags produce the most ambiguous spectra.
    LLDPE is spectrally indistinguishable from LDPE by ATR FT-IR alone.
  objective: Correctly classify each fragment to its polymer type using a reproducible decision protocol
    accessible to labs without expensive spectral libraries, validated against independent HT-SEC and
    XPS measurements.
  regime: Weathered marine plastic fragments of varying thickness and surface roughness, ingested or environmentally
    dispersed, analyzed at ambient conditions with diamond-crystal ATR contact under ≥80 N compression
    force.
  invariants: The CH₃ bending band at 1377 cm⁻¹ is absent in HDPE (≤10 CH₃/1000 total C) and present in
    LDPE (higher methyl content); density ordering HDPE < LDPE holds across all samples; the 1400–1330
    cm⁻¹ spectral window consistently contains the diagnostic band regardless of sample origin.
failed_attempts:
- approach: GC/MS (gas chromatography / mass spectrometry) for bulk polymer identification
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: GC/MS methods are limited to volatile or ionizable compounds such as small oligomeric
    fragments or additives, missing the bulk polymer backbone entirely and therefore unable to identify
    the intact polymer type.
  span: s:005
- approach: Principal Component Analysis (PCA) on consumer-good FT-IR spectra for HDPE/LDPE separation
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: PCA explained 78.3% of variance in two components but showed zero separation between
    HDPE and LDPE, confirming that multivariate methods alone cannot resolve the branching difference
    because both polymers share identical major structural units and overlapping wavenumbers.
  span: s:023
- approach: Raw ATR FT-IR spectral matching without a structured binning protocol for PE discrimination
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: The only spectral discriminator—the small CH₃ bending band at 1377 cm⁻¹—varies continuously
    across samples, creating ambiguous intermediate cases with no prior validated step-by-step decision
    protocol for ingested marine debris.
  span: s:011
operator_interface:
  requires:
  - A continuous-signal measurement whose discriminating feature is a single low-amplitude sub-band within
    a shared spectral window
  - A physically accessible secondary scalar property (e.g., density) that provides an independent decision
    boundary for ambiguous cases
  - A reference library of known-category signals with validated ground-truth labels
  produces:
  - Categorical assignment of each sample to one of two or more structurally isomeric classes via a binned
    decision tree on the discriminating sub-band
  - A flagged ambiguous subset requiring secondary physical-property testing for final resolution
  conflicts_with:
  - Samples whose surface morphology prevents sufficient signal-to-noise for the discriminating sub-band
    to be detected
  - Category pairs whose discriminating feature intensity varies continuously with no natural bin boundaries
    (intermediate bins remain unresolved)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A continuous spectral signal is partitioned via a multi-bin threshold decision tree
    on a single low-amplitude discriminating sub-band, with ambiguous intermediate bins escalated to an
    independent physical-property measurement for final categorical resolution.

    '
  before_state: 'A set of samples whose structural categories share identical dominant spectral signatures,
    producing overlapping high-amplitude features and a single weak discriminating sub-band whose intensity
    varies continuously across samples, leaving many cases unresolvable by the primary signal alone.

    '
  obstacle: 'Two or more structurally isomeric categories produce nearly identical dominant spectral features;
    the sole discriminating sub-band has low amplitude and continuous intensity variation, creating a
    large ambiguous intermediate zone that no single-threshold or multivariate (PCA) method can resolve.

    '
  transformation: '(1) Magnify the discriminating sub-band region and assign each sample to one of N discrete
    bins by relative intensity of the weak feature. (2) Map extreme bins (absent/dominant) directly to
    categories. (3) Escalate intermediate bins to a secondary physical-property test (e.g., two-solution
    density float/sink) that provides an independent, orthogonal decision boundary. (4) Cross-validate
    ambiguous assignments with a third high-resolution measurement when available.

    '
  invariant_exploited: 'A single molecular sub-structure (branching methyl groups) produces a weak but
    category-specific absorption band whose presence/absence is invariantly tied to one structural isomer;
    the secondary physical property (density) is monotonically related to the same structural variable,
    providing an independent confirmation axis.

    '
  cost_paid: 'Approximately 22% of samples fall into ambiguous intermediate bins requiring a secondary
    physical test; thin or morphologically complex samples may yield insufficient signal for the discriminating
    sub-band to be detected at all; the method cannot resolve sub-categories that share both spectral
    and density signatures.

    '
  preconditions:
  - A validated reference library of known-category spectra exists for the target signal domain
  - The discriminating sub-band is physically attributable to a structural difference between categories
    (not a confound)
  - A secondary scalar physical property exists that is monotonically coupled to the same structural variable
  - Sample surface can be cleaned or prepared to achieve sufficient signal-to-noise for the weak sub-band
  failure_modes:
  - Intermediate-bin samples whose secondary physical property also falls in an ambiguous range remain
    unresolved
  - Morphologically degraded or contaminated samples where the discriminating sub-band is below detection
    threshold
  - Category pairs that are structurally isomeric in both the spectral sub-band and the secondary physical
    property (e.g., two sub-types sharing branching density)
  - Samples with surface topography that prevents adequate contact with the measurement interface, reducing
    effective signal quality below the four-band matching minimum
sources:
- id: PMC-13077791
  title: Validation of ATR FT-IR to identify polymers of plastic marine debris, including those ingested
    by marine organisms
  url: https://doi.org/10.1016/j.marpolbul.2017.12.061
solves:
- P-validation-of-atr-ft-ir-to-identify-polymers-of-plastic-
uses:
- binned-threshold-decision-tree
- density-gradient-float-sink-separation
- pca-ordination-clustering
breaks_obstacle:
- indistinguishable-isomeric-categories-via-overlapping-signatures
- degraded-signal-quality-from-surface-contamination
depends_on: []
combines_with:
- PMC-5864935
provenance:
  domain_engineer:
    role: eng-07
    exec_on: eng-07
    box: BoxB
    port: '19007'
    tok_s: 52.39
  clarity_editor:
    role: eng-08
    exec_on: eng-05
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-02
    box: BoxA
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** ATR FT-IR spectroscopy can reliably identify polymer composition of ingested marine plastic debris without costly spectral databases, provided analysts use a strict seven-bin decision tree on the 1377 cm⁻¹ methyl-band region to separate HDPE from LDPE and apply a float/sink density test for ambiguous cases [s:007][s:029].
- **The Trick:** The relative intensity of a small absorption band at 1377 cm⁻¹ (CH₃ bending deformation) within the 1400–1330 cm⁻¹ spectral window acts as a branching-content proxy: absent or tiny means HDPE, dominant means LDPE, and intermediate bins trigger a supplementary float/sink density test in ethanol solutions [s:011][s:024][s:027].
- **Counterfactual:** Without the seven-bin criterion and density fallback, 22.3% of PE samples would remain unresolvable even after ATR FT-IR, and thin bags consistently produce the most ambiguous spectra [s:034][s:025].

## 1. What Was the Problem?

Marine plastic debris accumulates at concentrations up to 334,271 pieces/km² in the North Pacific central gyre, with 4.8 to 12.7 million metric tons entering the ocean annually [s:002]. Ingestion by marine species spans zooplankton to large vertebrates—2,880 plastic pieces were found in the GI tracts of 50 sea turtles caught by Hawaiian longline fisheries [s:003][s:013]. Identifying the polymer type of each fragment matters because polymer density controls water-column stratification, chemical bonds determine degradation rates, and different polymers carry different ecological risks [s:004]. Resin codes stamped on consumer goods are rarely legible on weathered marine fragments, so chemical testing is mandatory [s:004]. The core bottleneck: distinguishing structurally isomeric polyethylenes (HDPE vs. LDPE vs. LLDPE) from degraded, biofouled, ingested fragments using a technique accessible to labs without expensive spectral libraries [s:006][s:007].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

GC/MS methods are limited to volatile or ionizable compounds such as small oligomeric fragments or additives, missing the bulk polymer backbone entirely [s:005]. FT-IR spectroscopy overcomes this but struggles with HDPE vs. LDPE because both share identical major structural units, functional groups, and chemical bonds, producing many overlapping wavenumbers [s:006][s:023]. PCA on consumer-good spectra explained 78.3% of variance in two components but showed zero separation between HDPE and LDPE, confirming that multivariate methods alone cannot resolve the branching difference [s:023]. The only spectral discriminator—a small CH₃ bending band at 1377 cm⁻¹—is absent in HDPE but present in LDPE, yet its intensity varies continuously across samples, creating ambiguous intermediate cases [s:011][s:024]. No prior study had established a validated, step-by-step decision protocol for ingested marine debris, nor addressed how biological surface residue degrades spectral quality [s:007][s:030].

## 3. What Solution Worked

The team built an in-house spectral library from consumer goods labeled with resin codes #1–#7, validated against NIST Standard Reference Materials, and established a seven-bin decision tree keyed to the 1377 cm⁻¹ band intensity within the 1400–1330 cm⁻¹ region [s:009][s:010][s:011]. Bins 1–2 (band absent or tiny shoulder) → HDPE; bins 6–7 (band dominant or software-detected) → LDPE/LLDPE; bins 3–5 (intermediate) → unknown PE requiring a float/sink density test in ethanol solutions targeting 0.935 g/mL and 0.941 g/mL [s:024][s:029]. For sample preparation, cleaning with water and a cleanroom wiper produced the highest number of detectable peaks and 100% identification rate, while cutting rugose fragments exposed fresh surfaces for better crystal contact [s:031][s:032][s:033]. A minimum of four matching absorption bands was required for polymer acceptance [s:010]. PCA clustering of ambiguous spectra helped assign six previously unknown ingested pieces [s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. Collect ATR FT-IR spectra from 4000 cm⁻¹ to 450 cm⁻¹ at 4 cm⁻¹ resolution, compressing each sample against the diamond crystal with ≥80 N force [s:010].
2. Clean the fragment surface with water and a cleanroom wiper (or cut rugose pieces) to remove biological residue—this raised identification rate from 58% to 100% [s:031][s:032].
3. Match absorption bands against the in-house library; require ≥4 matching bands for polymer acceptance [s:010].
4. For PE samples, magnify the 1400–1330 cm⁻¹ region and assign the spectrum to one of seven bins based on the 1377 cm⁻¹ band's relative intensity [s:011][s:024].
5. Assign bins 1–2 as HDPE, bins 6–7 as LDPE/LLDPE; flag bins 3–5 as unknown PE [s:029].
6. For unknown PE, perform a float/sink test in ethanol solutions at 0.935 g/mL and 0.941 g/mL—sinking at 0.935 g/mL is consistent with HDPE, while floating at 0.941 g/mL is consistent with LDPE [s:027][s:028].
7. Cross-validate ambiguous PE assignments with HT-SEC IR detector branching measurements: HDPE has ≤10 CH₃/1000 total C, LDPE has higher methyl content [s:037].
8. Use PCA ordination on absorbance data to cluster unknown spectra near known polymer groups, recovering additional identifications [s:035].

## 5. Concrete Walkthrough / Core Equation

The float/sink density test uses two ethanol solution densities—0.935 g/mL and 0.941 g/mL—to help resolve ambiguous PE spectra (bins 3–5). An object sinks in a solution if its density exceeds the solution density, and floats if its density is below the solution density. The paper reports that all bin-1 samples sank in 0.935 g/mL solution (consistent with HDPE), and 85% of bin-6 samples floated in 0.941 g/mL solution (consistent with LDPE) [s:028]. The toy below illustrates the two-solution classification logic using representative density values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Float/sink classification logic from the paper's protocol [s:027][s:028]
# An object SINKS if rho_sample > rho_solution (denser than fluid)
# An object FLOATS if rho_sample < rho_solution (less dense than fluid)
#
# Paper solution densities:
rho_soln_1 = 0.935   # g/mL — first solution density [s:028]
rho_soln_2 = 0.941   # g/mL — second solution density [s:028]

# Representative densities for illustration [d:toy_check]
rho_hdpe_example = 0.930  # below both solutions => floats in both
rho_ldpe_example = 0.945  # above both solutions => sinks in both

# Classification function: does sample sink or float at each density?
def classify(rho_sample, rho_soln):
    """Returns True if sample sinks (rho_sample > rho_soln)."""
    return rho_sample > rho_soln

# HDPE example: density below 0.935, floats in both solutions
assert classify(rho_hdpe_example, rho_soln_1) == False, \
    "HDPE example should float at 0.935"
assert classify(rho_hdpe_example, rho_soln_2) == False, \
    "HDPE example should float at 0.941"

# LDPE example: density above 0.941, sinks in both solutions
assert classify(rho_ldpe_example, rho_soln_1) == True, \
    "LDPE example should sink at 0.935"
assert classify(rho_ldpe_example, rho_soln_2) == True, \
    "LDPE example should sink at 0.941"

# Verify ordering constraint that makes the two-solution test work
assert rho_soln_1 < rho_soln_2, "0.935 must be less than 0.941"

# A sample between the two densities sinks at 0.935 but floats at 0.941
rho_mid = 0.938
assert classify(rho_mid, rho_soln_1) == True, "Mid sample sinks at 0.935"
assert classify(rho_mid, rho_soln_2) == False, "Mid sample floats at 0.941"
```

## 6. Verification & Where It Breaks

The method was validated through three independent checks: (1) a blind test where 11 consumer goods with known resin codes were correctly identified by an analyst without prior knowledge [s:022]; (2) inter-laboratory HT-SEC confirmation showing 100% accuracy on 16 of 17 ingested samples with unambiguous ATR FT-IR spectra [s:036][s:040]; and (3) float/sink density testing confirming that 86% of bin-2 samples sank (HDPE) and 85% of bin-6 samples floated (LDPE) [s:028]. The method breaks down in specific ways: bins 3–5 produce ambiguous PE assignments (22.3% of PE samples) requiring density testing [s:034]; thin sheet bags consistently generate the most ambiguous spectra [s:025]; LLDPE cannot be distinguished from LDPE by ATR FT-IR alone [s:029]; and one sample misidentified as PETE by ATR FT-IR was actually polyurethane per XPS elemental analysis [s:039]. Rugose fragments yield fewer detectable peaks unless cut to expose smooth surfaces [s:033].
