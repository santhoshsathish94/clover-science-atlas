---
schema_version: '2.1'
id: PMC-3261713
kind: solved_problem
title: The quantitative proteome of a human cell line
year: 2011
streams:
- chemistry
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 7fe1338f90d0b972778b88a83dec619e8d1c6eb7dde15d882e09e4184e3df540
one_sentence_insight: A single human cell line expresses at least 10,000 proteins
  spanning seven orders of magnitude, revealing a fundamental split between high-copy
  structural proteins and low-copy regulatory proteins.
the_trick: The team split the proteome digest into 16 manageable fractions via off-gel
  isoelectric focusing, then applied directed mass spectrometry with rolling inclusion
  lists to maximize coverage per fraction. Heavy-isotope-labeled AQUA reference peptides
  spiked at three known concentration tiers calibrated relative spectral indices into
  absolute copy numbers per cell.
counterfactual: Without the multi-tier AQUA spike-in calibration, relative abundance
  indices would remain arbitrary unitless scales with no anchor to physical copy numbers,
  making cross-species comparison and systems-biology modeling impossible. Without
  fractionation, the seven-order-of-magnitude dynamic range would overwhelm any single
  chromatographic or spectral acquisition window.
enabling_conditions:
- Off-gel isoelectric focusing at pH 3–10 reduces peptide-mixture complexity to 16
  manageable fractions
- Rolling inclusion lists for directed MS enable deep coverage when target masses
  exceed 500
- 144 heavy-isotope AQUA peptides covering 84 proteins at three concentration tiers
  (0.5, 5, 50 pmol/μl) provide calibration anchors
- Mayu software controls protein-level FDR without error-propagation inflation from
  peptide-level FDR
- XPRESS algorithm extracts heavy-to-light ratios from complex fractionated spectra
problem_structure:
  objects: Tryptic peptide mixtures derived from whole-cell lysates, each peptide
    characterized by mass, charge, retention time, and spectral intensity; proteins
    represented as sets of proteotypic peptides with known theoretical observability.
  unknown: Absolute copy number per cell for each of >10,000 proteins, spanning a
    dynamic range of seven orders of magnitude (from ~10 to ~20,000,000 copies per
    cell).
  constraints: LC-MS/MS dynamic range and scan speed are finite; unfractionated digests
    exceed single-run coverage capacity; epitope tagging is non-portable to mammalian
    cells and perturbs the proteome; relative spectral indices require external calibration
    to become absolute quantities.
  objective: Maximize protein identifications at controlled FDR while converting relative
    MS-derived abundance indices into absolute molar copy numbers per cell.
  regime: Whole-mammalian-cell proteome complexity (~10,000+ proteins, 7 orders of
    magnitude dynamic range) far exceeding single-celled organisms where prior MS-based
    quantification was established.
  invariants: Total protein mass per cell is fixed by cell volume and dry-weight fraction;
    proteotypic peptide observability is a deterministic function of protein sequence;
    heavy-to-light isotope ratios are invariant to ionization efficiency differences.
failed_attempts:
- approach: Epitope tagging of proteins with antibodies for quantitative Western blotting
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Epitope tagging is not generally portable to mammalian cells and
    perturbs the proteome by the presence of tagged proteins, limiting it to yeast
    where 3868 proteins were characterized but not scalable to higher eukaryotes.
  span: s:004
- approach: Single-run shotgun LC-MS/MS on unfractionated whole-cell tryptic digest
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: LC-MS/MS systems at the dynamic range and scan speed then achievable
    were incapable of covering a whole unfractionated proteome digest in a single
    run due to the enormous peptide-mixture complexity of a human cell.
  span: s:006
- approach: MS-based relative quantification strategies established for low-complexity
    single-celled proteomes
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Previous MS-based quantification strategies were established for
    low-to-medium complexity proteomes such as single-celled species and were not
    directly scalable to the more complex proteomes of multicellular species, particularly
    mammals.
  span: s:005
operator_interface:
  requires:
  - A complex mixture whose component dynamic range exceeds the single-pass detection
    window by multiple orders of magnitude
  - A set of known-concentration reference standards spanning at least two concentration
    tiers within the expected abundance range
  - A fractionation axis (e.g., charge, size, hydrophobicity) orthogonal to the detection
    axis, reducing per-fraction complexity below the detection window
  produces:
  - Absolute per-component copy numbers (or concentrations) anchored to physical reference
    standards, on a scale comparable across experiments and species
  - A calibrated abundance index (monotone in true concentration) for every component
    detected in every fraction
  conflicts_with:
  - Components lacking any detectable signature peptide (e.g., membrane-embedded species
    with poor ionization or accessibility)
  - Systems where the fractionation axis is degenerate with the detection axis (no
    complexity reduction achieved)
  - Reference standards whose concentration tiers do not bracket the full dynamic
    range of the mixture
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a high-complexity mixture along an orthogonal axis into
    sub-populations each tractable by a single-pass detector, then reassemble component-level
    absolute quantities by calibrating each sub-population''s relative readout against
    known-concentration reference standards spiked at multiple tiers.

    '
  before_state: 'A single heterogeneous mixture whose component abundances span many
    orders of magnitude, exceeding the dynamic range and identification capacity of
    any single measurement pass.

    '
  obstacle: 'The combined complexity (number of distinct components) and dynamic range
    (spread of abundances) of the mixture overwhelms the single-pass detection window,
    so no single acquisition can simultaneously identify and quantify all components
    at usable signal-to-noise.

    '
  transformation: '(1) Partition the mixture along an orthogonal separation axis into
    K sub-populations, each with complexity below the detection window. (2) Measure
    each sub-population independently, recording relative signal indices per component.
    (3) Introduce known-concentration reference standards at multiple tiers into each
    sub-population. (4) Map each relative index to an absolute scale via the heavy-to-light
    ratio of the reference standard in the same sub-population, then aggregate across
    sub-populations to yield a single absolute abundance per component.

    '
  invariant_exploited: 'Monotonicity of the relative detection index with respect
    to true concentration, combined with the linearity of the heavy-to-light ratio
    with respect to known spike-in concentration, provides a calibration anchor that
    is invariant to sub-population-specific measurement noise.

    '
  cost_paid: 'K-fold increase in measurement passes (one per fraction), plus synthesis
    and spiking of reference standards; detection floor is set by the lowest spike-in
    tier, so components below that tier remain unquantified; components with poor
    detectability along the separation axis (e.g., extreme charge or hydrophobicity)
    are systematically underrepresented.

    '
  preconditions:
  - An orthogonal fractionation axis exists that reduces per-fraction complexity below
    the single-pass detection window
  - At least a minimal set of reference standards with known concentrations spanning
    the expected abundance range is available
  - The relative detection index is monotone in true concentration (not necessarily
    linear) within each fraction
  failure_modes:
  - Components whose physicochemical properties place them outside the effective range
    of the fractionation axis are lost entirely (e.g., membrane-embedded species in
    isoelectric fractionation)
  - If the reference standard tiers do not bracket the full abundance range, extrapolation
    introduces uncontrolled error at the extremes
  - Saturation of the detection window within a single fraction (too many co-eluting
    components) degrades the relative index, breaking monotonicity locally
sources:
- id: PMC-3261713
  title: The quantitative proteome of a human cell line
  url: https://doi.org/10.1038/msb.2011.82
solves:
- P-the-quantitative-proteome-of-a-human-cell-line
uses:
- isoelectric-fractionation-complexity-reduction
- heavy-isotope-spike-in-calibration
- directed-ms-rolling-inclusion-list
breaks_obstacle:
- dynamic-range-overwhelm-of-single-acquisition-window
- relative-to-absolute-scale-anchoring
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 24d9939a3900
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 67.73
  clarity_editor:
    role: eng-08
    exec_on: eng-12
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single human cell line (U2OS) expresses at least ∼10 000 proteins spanning a concentration range of seven orders of magnitude up to 20 000 000 copies per cell, and this absolute abundance landscape reveals a fundamental split between high-copy core-function proteins and low-copy regulatory proteins. [s:002] [s:012]
- **The Trick:** The team combined extensive peptide isoelectric focusing fractionation (off-gel electrophoresis) to reduce per-fraction complexity, directed MS with rolling inclusion lists for deep coverage, and AQUA heavy-isotope-labeled reference peptides spiked at three concentration tiers (0.5, 5, or 50 pmol/μl) to calibrate relative spectral indices into absolute copy numbers per cell. [s:005] [s:019] [s:021]
- **Counterfactual:** Without the multi-tier AQUA spike-in calibration, the relative abundance indices (emPAI, Top3, normalized PSI) would remain arbitrary scales with no anchor to physical copy numbers, making cross-species comparison and systems-biology modeling impossible. [s:021] [s:003]

## 1. What Was the Problem?
Systems biology demands absolute knowledge of protein concentrations per cell to build and validate mathematical models of signaling, metabolism, and structural stoichiometry. [s:003] Before this work, systematic estimates of cellular protein concentrations were exceptionally scarce for any multicellular eukaryote. [s:002] The most extensively studied quantitative proteome belonged to *Saccharomyces cerevisiae*, where epitope tagging had yielded concentrations for 3868 proteins, but that technique is costly, not portable to other species, and risks perturbing the proteome itself. [s:004] Mass-spectrometry-based methods had been scaled to bacterial species (*Mycoplasma pneumoniae*, *Leptospira interrogans*) and yeast, but technical limitations made large-scale absolute quantification in higher eukaryotes remain challenging. [s:004] The human U2OS osteosarcoma cell line, a workhorse of cell biology, had no comparable absolute proteome map. [s:005] The problem was therefore both a coverage problem (identifying >10 000 proteins in an enormously complex mixture) and a calibration problem (converting relative MS signals into copies per cell). [s:005] [s:006]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was sample complexity at the peptide level. [s:006] LC-MS/MS systems, at the dynamic range and scan speed then achievable, were incapable of covering a whole, unfractionated proteome digest in a single run. [s:006] Epitope tagging, which had worked for yeast, is not generally portable to mammalian cells and perturbs the proteome by the presence of tagged proteins. [s:004] Previous MS-based quantification strategies had been established for low-to-medium complexity proteomes such as single-celled species and were not directly scalable to the more complex proteomes of multicellular species, particularly mammals. [s:005] Without fractionation, the enormous dynamic range of a human cell proteome—spanning seven orders of magnitude—would overwhelm any single chromatographic or spectral acquisition window. [s:013] Additionally, converting relative spectral counts into absolute copy numbers required a calibration strategy robust enough to survive the noise of highly fractionated, complex samples. [s:021]

## 3. What Solution Worked
The team deployed a three-pillar strategy. [s:005] **Pillar 1 — Extensive peptide fractionation:** Off-gel electrophoresis (OGE) at pH 3–10 separated tryptic peptides into 16 fractions of reduced complexity, each analyzed 3–4 times in shotgun mode and 2–5 times in directed (inclusion-list) mode. [s:006] [s:019] **Pillar 2 — Directed MS with rolling inclusion lists:** When the number of target masses exceeded 500, large feature lists were automatically split into smaller mass-and-charge windows to enable more specific directed MS analysis, maximizing proteome coverage. [s:019] **Pillar 3 — AQUA spike-in calibration:** 144 high-intensity proteotypic peptides covering 84 human proteins were synthesized as heavy isotope-labeled reference peptides and spiked at three concentration tiers (0.5, 5, or 50 pmol/μl) into trypsin-digested extracts from 1×10⁷ U2OS cells. [s:007] [s:021] Heavy-to-light ratios were computed via XPRESS, and three abundance indices (emPAI, normalized ProteinProphet PSI, Top3 XIC) were calibrated to absolute copy numbers by bootstrapping validation. [s:021]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Cell lysis and digestion:** U2OS cells were lysed in 10 M urea with 0.1 % Rapigest, reduced with 10 mM TCEP, alkylated with 10 mM iodoacetamide, and digested with trypsin at 1/100 w/w. [s:018] [s:019]
2. **Off-gel isoelectric focusing:** Peptides were separated on pH 3–10 IPG strips using a 3100 OFFGEL fractionator, yielding 16 fractions of manageable complexity. [s:019]
3. **Shotgun + directed MS mapping:** Each fraction was analyzed 3–4 times in shotgun mode and 2–5 times in directed mode with rolling inclusion lists, producing 174 066 peptide-spectrum matches at 1 % FDR. [s:006] [s:019]
4. **Protein FDR control:** The Mayu software tool determined protein FDR as a function of peptide FDR, avoiding error-propagation inflation; the number of true-positive protein IDs stagnated at 2 % protein FDR (∼0.2 % PSM FDR), confirming saturation. [s:006] [s:023]
5. **AQUA spike-in quantification:** Heavy-isotope reference peptides at three known concentrations were spiked post-digestion; heavy/light ratios were extracted via XPRESS and used to calibrate emPAI, normalized PSI, and Top3 indices to absolute copies per cell. [s:007] [s:021]
6. **Mitotic comparison:** Cells arrested in M phase with 330 nM nocodazole for 18 h were processed identically, yielding quantification of 6800 proteins and revealing mitosis-enriched copy-number changes. [s:008] [s:018]
7. **Functional stratification:** Proteins were grouped into four abundance tiers (>100 000, 5 000–100 000, 500–5 000, <500 copies) and tested for GO enrichment, revealing that translation, cytoskeleton, and metabolism dominate high-abundance classes while signaling and adhesion are underrepresented. [s:011] [s:010]

## 5. Concrete Walkthrough / Core Equation
The emPAI (exponentially modified Protein Abundance Index) converts spectral-count data into a molar proportion. [d:toy_check] The core formula is:

$$\text{emPAI} = 10^{\,\text{PAI}} - 1, \quad \text{where PAI} = \frac{n_{\text{obs}}}{n_{\text{visible}}}$$

Here $n_{\text{obs}}$ is the number of experimentally observed peptides for a protein and $n_{\text{visible}}$ is the total number of theoretically observable (proteotypic) peptides. [s:021] The AQUA spike-in ratios then calibrate this index to absolute copy numbers. Below is a deterministic `numpy` check verifying that the emPAI formula recovers the expected value for a toy protein with 5 observed peptides out of 20 visible peptides, and that the exponential relationship holds exactly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy protein: 5 observed peptides, 20 visible peptides
n_obs = 5
n_visible = 20

# Step 1: PAI = n_obs / n_visible
pai = n_obs / n_visible  # 0.25

# Step 2: emPAI = 10^PAI - 1
empai = 10**pai - 1  # 10^0.25 - 1 ≈ 0.7782...

# Verify the exponential identity: 10^PAI == emPAI + 1
assert np.isclose(10**pai, empai + 1), "Exponential identity failed"

# Verify monotonicity: more observed peptides → higher emPAI
empai_6 = 10**(6/20) - 1
assert empai_6 > empai, "Monotonicity check failed"

# Verify boundary: zero observed peptides → emPAI = 0
assert (10**0 - 1) == 0.0, "Zero-observation boundary failed"

# Verify boundary: all visible observed → emPAI = 9
assert np.isclose(10**1 - 1, 9.0), "Full-coverage boundary failed"

print(f"PAI={pai}, emPAI={empai:.4f} — all checks passed")
```

## 6. Verification & Where It Breaks
The proteome map reached effective saturation: the number of true-positive protein identifications stagnated at 2 % protein FDR, meaning further identical experiments would not yield additional proteins under the same conditions. [s:023] [s:013] Protein copy numbers were validated by bootstrapping analysis of the AQUA-calibrated indices. [s:021] However, GO analysis revealed a significant underrepresentation of transmembrane proteins, likely due to reduced accessibility for MS analysis even with an MS-compatible detergent; a significant fraction of high-abundance mRNAs encoding membrane proteins were not discovered at the protein level. [s:017] The method also carries a bias toward proteins that produce fewer well-ionizing peptides, and the availability of proteotypic peptides is limited for proteins with many isoforms within families. [s:017] The seven-order-of-magnitude dynamic range, while demonstrated, means that very-low-abundance proteins (<500 copies per cell) show no significant functional enrichment, suggesting the current detection floor may miss biologically important regulatory proteins. [s:011] Finally, the approach was validated on a single cell line (U2OS) in two states (interphase and mitosis); generalization to other cell types or disease states would require re-calibration of the AQUA reference set. [s:008] [s:002]
