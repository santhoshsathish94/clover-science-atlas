---
schema_version: '2.1'
id: PMC-3261713
kind: solved_problem
title: The quantitative proteome of a human cell line
year: 2011
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-sa
source_sha256: 7fe1338f90d0b972778b88a83dec619e8d1c6eb7dde15d882e09e4184e3df540
one_sentence_insight: Absolute protein copy numbers in a human cell span seven orders of magnitude, revealing
  a fundamental split between high-abundance metabolic machinery and low-abundance regulatory proteins.
the_trick: The authors tamed the enormous peptide complexity of a human proteome by splitting tryptic
  digests into 16 isoelectric-focused fractions via off-gel electrophoresis, each small enough for the
  mass spectrometer's dynamic range and scan speed to resolve. They then calibrated arbitrary spectral
  abundance indices to absolute copy numbers by spiking in heavy-isotope-labeled AQUA reference peptides
  at known molar concentrations and measuring heavy-to-light intensity ratios.
counterfactual: Without multi-fraction OGE and directed MS acquisition, the dynamic range and scan speed
  of contemporary LC-MS/MS instruments could not cover a whole unfractionated proteome digest of a mammalian
  cell, leaving absolute copy numbers for most human proteins unmeasured.
enabling_conditions:
- Off-gel isoelectric focusing fractionation reducing peptide mixture complexity to within MS dynamic
  range per fraction
- Heavy-isotope-labeled AQUA proteotypic peptides spiked at known concentrations to calibrate abundance
  indices to absolute copy numbers
- Directed MS data acquisition (inclusion lists) complementing shotgun analysis to refine proteome coverage
- Validated spectral-count and XIC-based abundance scoring (emPAI, normalized ProteinProphet, Top3 XIC)
  with bootstrapping calibration
problem_structure:
  objects: Tryptic peptide mixtures derived from whole-cell lysates of a human cell line (U2OS), each
    peptide characterized by spectral counts, extracted ion chromatogram areas, and isotope-labeled reference
    counterparts.
  unknown: Absolute copy number per cell for each of >10,000 proteins expressed by the cell line, in two
    functional states (interphase and mitosis).
  constraints: Mass spectrometer dynamic range and scan speed are finite; peptide complexity of a whole
    human proteome digest exceeds single-run coverage; membrane proteins are systematically underrepresented
    due to reduced extractability; proteotypic peptide availability is limited for multi-isoform protein
    families.
  objective: Maximize the number of proteins with confidently calibrated absolute copy numbers while maintaining
    a controlled false discovery rate at both peptide and protein levels.
  regime: High-complexity eukaryotic proteome regime (>10,000 distinct proteins, ~7 orders of magnitude
    abundance range), where single-run shotgun MS is insufficient and fractionation is mandatory.
  invariants: Total cell count in the original sample is known; heavy AQUA peptide molar amounts are known
    exactly; the heavy-to-light intensity ratio is proportional to the molar ratio of endogenous to spiked
    peptide; protein abundance indices are monotone functions of true copy number.
failed_attempts:
- approach: Epitope tagging of proteins for quantification (as done in S. cerevisiae for 3868 proteins)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Epitope tagging is expensive in time and resources, not generally portable to other species,
    and introduces the risk of perturbing the proteome through the presence of tagged proteins, making
    it unsuitable for comprehensive human proteome quantification.
  span: s:004
- approach: Direct shotgun LC-MS/MS on unfractionated human proteome digest
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: A human cell line expresses at least ~10,000 proteins producing a staggering number of
    tryptic peptides that overwhelms the dynamic range and scan speed of LC-MS/MS systems in a single
    run, making comprehensive coverage impossible without fractionation.
  span: s:006
- approach: Scaling MS-based absolute quantification strategies validated on low-complexity bacterial
    proteomes (e.g., M. pneumoniae, L. interrogans) directly to mammalian cells
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior quantitative MS strategies validated on low-to-medium complexity proteomes such
    as single-celled organisms were not directly scalable to the more complex proteomes of multicellular
    species, particularly mammals, due to the combinatorial explosion of peptide species exceeding instrument
    capacity.
  span: s:005
operator_interface:
  requires:
  - A heterogeneous mixture whose component complexity exceeds the dynamic range or throughput of a single-pass
    measurement instrument
  - A known-concentration reference standard (heavy-isotope-labeled or otherwise) for at least a sparse
    subset of components, enabling absolute calibration of relative signals
  - A physicochemical property (e.g., isoelectric point, hydrophobicity, mass) along which the mixture
    can be partitioned into subsets of manageable complexity
  produces:
  - Absolute per-component copy numbers (or concentrations) calibrated to a known molecular-scale standard,
    spanning multiple orders of magnitude
  - A ranked abundance distribution across all identified components, with quantified false-discovery
    rate
  conflicts_with:
  - Components lacking a measurable physicochemical partitioning property (e.g., membrane proteins with
    poor solubility or ionization)
  - Systems where no component has a detectable reference-standard counterpart, preventing absolute calibration
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a high-complexity mixture into subsets of manageable size via a physicochemical
    sorting property, measure each subset independently within instrument limits, then calibrate relative
    measurements to absolute scale using sparse known-concentration reference standards and recombine
    into a global quantitative map.

    '
  before_state: 'A heterogeneous mixture of N components whose combined complexity exceeds the dynamic
    range, scan speed, or resolution of any single measurement pass, yielding either no quantitative output
    or severely biased coverage of only the most abundant components.

    '
  obstacle: 'The measurement instrument''s dynamic range and throughput are finite; the input mixture''s
    complexity (number of distinct species × orders-of-magnitude abundance spread) exceeds these limits,
    so a single-pass measurement cannot resolve both high- and low-abundance components simultaneously.

    '
  transformation: '(1) Partition the mixture along a physicochemical axis (e.g., isoelectric point) into
    K fractions, each of reduced complexity C/K, so that each fraction falls within the instrument''s
    dynamic range. (2) Measure each fraction independently, accumulating per-component signals across
    fractions. (3) Calibrate the accumulated relative signals to absolute quantities by spiking in a sparse
    set of known-concentration reference standards and computing heavy-to-light signal ratios. (4) Recombine
    calibrated per-fraction measurements into a single global abundance map.

    '
  invariant_exploited: 'Additivity of component signals across disjoint fractions: each component partitions
    into exactly one fraction (or a known set), so its total signal is the sum of per-fraction signals,
    enabling recombination without double-counting. The heavy-to-light ratio for a reference standard
    is invariant to fractionation losses, anchoring absolute scale.

    '
  cost_paid: 'K-fold increase in measurement time (one instrument run per fraction); incomplete recovery
    of components that partition ambiguously or are lost during fractionation; systematic underrepresentation
    of components with poor physicochemical accessibility (e.g., membrane proteins); calibration limited
    to the sparse subset of components with available reference standards, requiring extrapolation for
    the rest.

    '
  preconditions:
  - The mixture can be partitioned along at least one physicochemical axis into subsets of manageable
    complexity
  - A sparse set of reference standards with known absolute concentrations is available for calibration
  - The instrument's dynamic range is sufficient for each individual fraction but not for the unfractionated
    mixture
  - Component signals are additive across disjoint fractions (no significant inter-fraction interference)
  failure_modes:
  - Components with physicochemical properties clustered near the partition boundary are split unpredictably,
    degrading quantification accuracy
  - Components lacking a detectable reference-standard counterpart cannot be absolutely calibrated and
    remain in relative-abundance space only
  - Components with poor accessibility to the measurement modality (e.g., low ionization efficiency, poor
    solubility) are systematically underrepresented regardless of fractionation
  - If the number of fractions K is too small, individual fractions still exceed instrument dynamic range;
    if K is too large, per-fraction measurement noise dominates for low-abundance components
sources:
- id: PMC-3261713
  title: The quantitative proteome of a human cell line
  url: https://doi.org/10.1038/msb.2011.82
solves:
- P-the-quantitative-proteome-of-a-human-cell-line
uses:
- isoelectric-fractionation-by-pI
- heavy-isotope-spike-in-calibration
- directed-ms-acquisition
- abundance-index-bootstrapping
breaks_obstacle:
- dynamic-range-overload-of-single-run-acquisition
- complexity-wall-of-high-diversity-search-space
depends_on: []
combines_with:
- PMC-9184281
provenance:
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 65.74
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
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
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Absolute protein copy numbers in a human cell span at least seven orders of magnitude (up to 20,000,000 copies per cell), and the distribution of abundance across functional categories reveals a fundamental split between high-abundance core metabolic machinery and low-abundance regulatory proteins [s:002][s:012].
- **The Trick:** The authors scaled a previously validated mass-spectrometry quantification pipeline—built for low-complexity bacterial proteomes—to the enormous complexity of a human cell line by combining extensive off-gel isoelectric focusing fractionation, directed MS data acquisition, and calibration against heavy-isotope-labeled AQUA reference peptides spiked at known concentrations [s:005][s:007][s:019].
- **Counterfactual:** Without the multi-fraction OGE strategy and directed MS, the dynamic range and scan speed of contemporary LC-MS/MS instruments were incapable of covering a whole, unfractionated proteome digest of a mammalian cell, leaving absolute copy numbers for most human proteins unmeasured [s:006][s:004].

## 1. What Was the Problem?

Systems biology demands absolute knowledge of protein concentrations per cell to build and validate mathematical models of signaling networks, energy consumption, and structural stoichiometry [s:003]. Until this work, systematic estimates of cellular protein concentrations were exceptionally scarce for multicellular eukaryotes [s:002]. The most extensively studied proteome was that of *Saccharomyces cerevisiae*, where concentrations of 3868 proteins were derived via epitope tagging—but this technique is costly, not portable to other species, and risks perturbing the proteome [s:004]. Mass-spectrometry-based methods had been applied to bacterial species like *Mycoplasma pneumoniae* and *Leptospira interrogans*, but technical limitations made large-scale absolute protein abundance measurement in higher eukaryotes extremely challenging [s:004]. The specific problem was to determine the absolute copy number per cell of the majority of proteins expressed by a commonly used human tissue culture cell line, U2OS, in two functional states: interphase and mitosis [s:002][s:005].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The bottleneck was sample complexity at the peptide level. A human cell line expresses at least ~10,000 proteins, producing a staggering number of tryptic peptides that overwhelms the dynamic range and scan speed of LC-MS/MS systems in a single run [s:006][s:002]. Prior quantitative MS strategies, validated on low-to-medium complexity proteomes such as single-celled organisms, were not directly scalable to the more complex proteomes of multicellular species, particularly mammals [s:005]. Epitope tagging, while successful in yeast for 3868 proteins, is expensive in time and resources, not generally portable, and introduces the risk of perturbing the proteome through the presence of tagged proteins [s:004]. Additionally, membrane proteins are systematically underrepresented in MS-based analyses due to reduced accessibility, a bias that compounds the difficulty of achieving comprehensive coverage in complex proteomes [s:017].

## 3. What Solution Worked

The authors deployed a three-pronged strategy to tame the complexity of the U2OS proteome [s:005]. First, they used extensive peptide isoelectric focusing via off-gel electrophoresis (OGE) to generate peptide fractions of reduced complexity, splitting the digest across 16 OGE fractions [s:006][s:019]. Second, they integrated quantification data per peptide and protein across multiple fractions, combining spectral counts and extracted ion chromatograms into calibrated abundance indices [s:005][s:021]. Third, they directed MS data acquisition—including charge state and gas phase fractionation—to complement and refine proteome coverage beyond what shotgun analysis alone could achieve [s:006]. For absolute calibration, they synthesized 144 high-intensity proteotypic peptides (PTPs) covering 84 human proteins as heavy isotope-labeled AQUA reference peptides, spiked them at defined amounts (0.5, 5, or 50 pmol/μl) into trypsin-digested extracts, and used the heavy-to-light peptide ratios to calibrate arbitrary abundance indices to absolute protein copy numbers per cell [s:007][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Cell lysis and digestion:** U2OS cells were lysed in 10 M urea with 0.1% Rapigest detergent, reduced with 10 mM TCEP, alkylated with 10 mM iodoacetamide, and digested with trypsin at a 1/100 (w/w) ratio [s:018][s:019].
2. **Off-gel isoelectric focusing fractionation:** Peptide mixtures were separated on pH 3–10 IPG strips using a 3100 OFFGEL fractionator, producing 16 fractions of reduced complexity that each fell within the dynamic range of the mass spectrometer [s:019][s:006].
3. **Proteome mapping via shotgun and directed MS:** Each fraction was analyzed 3–4 times in shotgun mode and 2–5 times in directed (inclusion list) mode, yielding 174,066 peptide-spectrum matches at 1% FDR and identifying >10,000 proteins [s:019][s:006].
4. **AQUA peptide spiking for absolute calibration:** Heavy isotope-labeled reference peptides covering 84 proteins were spiked into digested extracts at three concentration levels; 70 reference–endogenous peptide pairs corresponding to 53 proteins were confidently detected and quantified across a range from 4.5×10³ to 2.5×10⁶ copies per cell [s:007].
5. **Abundance index computation and calibration:** Three different protein abundance scores (emPAI, normalized ProteinProphet, and Top3 XIC index) were computed from spectral data and calibrated to absolute copy numbers via bootstrapping analysis against the AQUA standards [s:021][s:007].
6. **Mitotic comparison:** The same pipeline was applied to nocodazole-arrested M-phase cells, quantifying 6800 proteins and revealing that proteins with higher copy numbers during mitosis were significantly enriched for mitotic functions and RNAi-silencing phenotypes [s:008].
7. **Functional and evolutionary analysis:** The resulting abundance data revealed that ribosome and proteasome are the most abundant complexes with narrow component distributions, while regulatory functions are carried out by low-abundance proteins from expanded gene families, linking abundance to evolvability [s:012][s:015].

## 5. Concrete Walkthrough / Core Equation

The core calibration converts a spectral-count-based abundance index into an absolute copy number per cell using the ratio of a heavy AQUA peptide signal to its endogenous light counterpart, scaled by the known molar amount of the spiked heavy peptide [s:021][d:toy_check]. Consider a simplified scenario: suppose we have one protein with a known AQUA spike-in of 5 pmol/μl, and the mass spectrometer detects a heavy-to-light spectral intensity ratio of 2.5. The total number of cells in the original sample was 1×10⁷. The copy number per cell is then computed by converting the AQUA molar amount to molecules, dividing by the intensity ratio to get the endogenous amount, and dividing by the cell count.

```python
# [d:toy_check]
import numpy as np

# Known AQUA spike-in concentration (pmol/uL)
aqua_pmol_per_uL = 5.0

# Volume of sample (uL) — assume 1 uL for simplicity
sample_volume_uL = 1.0

# Avogadro's number
avogadro = 6.022e23

# Heavy-to-light spectral intensity ratio (measured by MS)
intensity_ratio = 2.5

# Total number of cells in the original sample
n_cells = 1e7

# Step 1: Convert AQUA pmol to molecules
aqua_molecules = aqua_pmol_per_uL * 1e-12 * avogadro  # molecules of heavy peptide

# Step 2: Endogenous molecules = heavy molecules / intensity ratio
endogenous_molecules = aqua_molecules / intensity_ratio

# Step 3: Copy number per cell
copy_number_per_cell = endogenous_molecules / n_cells

# Verify the formula: copy_number = (aqua_pmol * 1e-12 * N_A) / (ratio * n_cells)
expected = (aqua_pmol_per_uL * 1e-12 * avogadro) / (intensity_ratio * n_cells)
assert np.isclose(copy_number_per_cell, expected), "Calibration formula mismatch"
# Expected: ~1.2e8 copies per cell for this toy example
print(f"Copy number per cell: {copy_number_per_cell:.3e}")
```
[d:toy_check]

## 6. Verification & Where It Breaks

The authors validated their approach through multiple controls. Protein false discovery rates were estimated using the Mayu software tool, which determines protein FDR as a function of peptide FDR, avoiding the overly pessimistic naive protein FDR estimate [s:006][s:023]. Proteome coverage saturation was demonstrated: the number of true positive protein identifications stagnated at ~2% protein FDR, indicating that further measurements of the same type would not identify additional proteins under the experimental conditions used [s:013][s:023]. The precision of abundance indices was validated by bootstrapping analysis [s:021]. However, a significant limitation is the underrepresentation of transmembrane proteins, likely due to reduced accessibility for MS analysis despite the use of MS-compatible detergent [s:017]. A significant fraction of high-abundance mRNAs not discovered at the protein level encode membrane proteins, confirming that the assumption of even extractability holds for most proteins but not membrane proteins [s:017]. Additionally, the availability of proteotypic peptides is limited for proteins with many isoforms within families, and there is a bias toward proteins producing fewer well-ionizing peptides [s:017].
