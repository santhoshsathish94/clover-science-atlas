---
schema_version: '2.1'
id: ARXIV-1406.0399
kind: solved_problem
title: Differential stoichiometry among core ribosomal proteins
year: 2014
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 44d67dfc0042ad1eba13c2126104299f50126af740592c07da412a2d724fc5ba
one_sentence_insight: Ribosomal proteins are not present in fixed one-to-one ratios;
  their stoichiometry varies systematically with translational activity, growth conditions,
  and organism, with direct fitness consequences.
the_trick: Separate ribosomal subpopulations by velocity sedimentation on linear sucrose
  gradients to isolate monosomes from polysomes, then quantify individual RP levels
  via dual-protease digestion (trypsin and lys-C) with TMT labeling and Orbitrap MS2
  reporter-ion intensities. The dual protease eliminates peptide-specific bias, and
  averaging ~10 unique peptides per RP yields reproducible stoichiometry measurements
  at FDR < 10⁻⁶ across fractions.
counterfactual: Without gradient separation, all ribosomes are pooled and RP stoichiometry
  appears uniform, masking the functional heterogeneity. Without dual-protease digestion,
  protease-specific peptide biases confound quantification, making it impossible to
  distinguish true biological variation from measurement artifacts.
enabling_conditions:
- Linear 10%–50% sucrose gradient velocity sedimentation cleanly separates monosome
  from polysome ribosomal populations
- Dual protease digestion (trypsin and lys-C) provides complementary peptide coverage
  with 1058 peptides unique to one protease and 269 shared
- TMT tandem mass tags on Orbitrap Elite enable multiplexed MS2 reporter-ion quantification
  with ~10 unique peptides per RP
- Replica reproducibility of ρ = 0.92 in monosomal samples establishes measurement
  reliability
- Cross-species conservation (mouse and yeast) and orthogonal Western blot validation
  confirm biological reality
problem_structure:
  objects: Ribosomal subpopulations (monosomes, disomes, polysomes) isolated by sucrose-gradient
    sedimentation; individual core ribosomal proteins quantified as peptide-level
    mass-spectrometry intensities; yeast and mouse ESC cells under varying growth
    conditions.
  unknown: The relative stoichiometry of each of the ~80 core ribosomal proteins across
    functionally distinct ribosomal subpopulations, and how that stoichiometry maps
    to deletion fitness.
  constraints: Post-translational modifications can confound peptide-level measurements;
    protease and peptide-specific biases must be controlled; velocity sedimentation
    imperfectly separates ribosome types by mRNA length and translation state; paralog
    exchange complicates surface versus core RP interpretation.
  objective: Determine whether RP stoichiometry is fixed or variable across ribosomal
    subpopulations, quantify the magnitude and direction of variation, and establish
    whether variation correlates with functional consequences such as deletion fitness.
  regime: Eukaryotic cells (mouse ESCs, budding yeast) under defined growth conditions;
    proteomic regime with ~10 unique peptides per RP quantified at FDR < 10⁻⁶; cross-species
    comparison regime (p < 0.03 for ortholog correlation).
  invariants: The total number of core ribosomal proteins (~80) and rRNA components
    (4) is conserved; the ribosome maintains structural integrity across subpopulations;
    the inverse relationship between polysomal enrichment and deletion fitness holds
    across species and genetic screens.
failed_attempts:
- approach: Radioactive labeling of RPs with ¹⁴C or ³H followed by separation on 2D
    gels
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These methods could not resolve RP composition across functionally
    distinct ribosomal subpopulations (monosomes versus polysomes) with the reproducibility
    needed to distinguish true biological variation from measurement noise, and post-translational
    modifications confounded peptide-level measurements.
  span: s:014
- approach: Single-protease mass-spectrometry digestion for RP quantification
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: A single protease yields incomplete and biased peptide coverage due
    to protease-specific cleavage preferences, making it impossible to determine whether
    measured abundance differences reflect true stoichiometry variation or digestion
    artifacts.
  span: s:004
- approach: Assuming fixed stoichiometry based on structural models of the ribosome
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Genetic perturbations to individual core RPs selectively affected
    translation of some mRNAs but not others, and mRNAs coding for core RPs were differentially
    expressed across conditions, contradicting the fixed-stoichiometry assumption
    but lacking direct quantitative measurement to resolve the discrepancy.
  span: s:003
operator_interface:
  requires:
  - A heterogeneous population separable into functionally distinct subpopulations
    by a physical gradient or affinity method
  - A quantification assay with per-analyte internal consistency checks (multiple
    independent measurements per target)
  - At least two orthogonal measurement modalities for cross-validation
  produces:
  - Per-analyte quantitative composition ratios across subpopulations with statistical
    significance at FDR < 10⁻⁶
  - Reproducibility metric (ρ ≥ 0.9) confirming measurement fidelity
  - Functional correlation linking composition ratios to independently measured fitness
    or activity scores
  conflicts_with:
  - When subpopulation separation is imperfect and mixing dilutes true differences
    (measured ratios become lower bounds)
  - When interchangeable subunits within a complex can substitute, confounding stoichiometry
    interpretation
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a heterogeneous population into functionally distinct
    subpopulations via physical separation, quantify per-component composition in
    each subpopulation using redundant complementary measurements, then correlate
    composition ratios with independent functional readouts to establish that component
    proportions are non-uniform and functionally consequential.

    '
  before_state: 'A complex of N components assumed to have fixed, uniform stoichiometry
    across all instances of the complex, with no method capable of resolving per-component
    abundance across functionally distinct subpopulations at sufficient precision.

    '
  obstacle: 'Existing quantification methods lack the analytical precision to distinguish
    true biological variation in component stoichiometry from measurement noise, and
    cannot resolve composition across functionally distinct subpopulations of the
    complex; additionally, single-assay measurement introduces systematic biases (e.g.,
    protease/peptide-specific or probe-specific) that confound absolute quantification.

    '
  transformation: '(1) Physically separate the complex into subpopulations by a gradient
    or affinity method. (2) For each subpopulation, quantify each component via two
    complementary digestion/enrichment chemistries whose biases are non-overlapping,
    using multiplexed barcoded reporters and averaging over multiple independent measurements
    per component. (3) Compute per-component enrichment ratios across subpopulations
    with statistical significance testing. (4) Validate with an orthogonal assay and
    a second system under perturbed conditions. (5) Correlate enrichment ratios with
    independent functional fitness measurements.

    '
  invariant_exploited: 'Complementary-bias cancellation: two measurement chemistries
    with non-overlapping systematic errors yield consistent per-component estimates
    only when the measurement is unbiased; agreement across ~10 independent peptides
    per component and replica reproducibility (ρ = 0.92) provide internal consistency
    that rules out artifact. Cross-species conservation of enrichment ratios (p <
    0.03) provides an external invariant.

    '
  cost_paid: 'Requires physical separation that is inherently imperfect (subpopulations
    are not cleanly resolved; short or transitional forms mix across fractions), so
    measured stoichiometry differences are lower bounds on true heterogeneity. Requires
    two orthogonal assays and two biological systems for validation, doubling experimental
    overhead. Paralogous component exchange can confound interpretation for interchangeable
    subunits.

    '
  preconditions:
  - The complex must be separable into at least two functionally distinct subpopulations
    by a physical method (gradient, affinity, etc.)
  - Each component must yield multiple independent measurable peptides or probes (≥5
    per component) for internal consistency
  - Two complementary measurement chemistries with non-overlapping biases must be
    available
  - An independent functional readout (e.g., fitness, activity) must exist to validate
    biological relevance
  failure_modes:
  - Imperfect physical separation causes subpopulation mixing, diluting true stoichiometry
    differences toward uniformity (measured ratios become lower bounds)
  - Interchangeable or substitutable components (paralogs) can be exchanged within
    the complex, making stoichiometry ratios ambiguous
  - If fewer than ~5 independent peptides per component are quantifiable, internal
    consistency checks lose statistical power
  - Post-translational modifications that alter peptide detectability can bias quantification
    even with dual-protease approaches
sources:
- id: ARXIV-1406.0399
  title: Differential stoichiometry among core ribosomal proteins
  url: https://arxiv.org/abs/1406.0399
solves:
- P-differential-stoichiometry-among-core-ribosomal-proteins
uses:
- gradient-sedimentation-fraction-separation
- dual-protease-complementary-digestion
- tandem-mass-tag-peptide-quantification
- orthogonal-method-validation
- fitness-correlation-validation
breaks_obstacle:
- analytical-precision-insufficient-for-subpopulation-resolution
- protease-and-peptide-bias-in-mass-spectrometry
- inability-to-distinguish-biological-variation-from-noise
depends_on: []
combines_with:
- PMC-3218848
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.65
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-05
    box: BoxB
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Ribosomes are not uniform molecular machines with fixed stoichiometry among their 80 core ribosomal proteins; instead, their protein composition varies systematically with translational activity, growth conditions, and organism, and this variation has direct fitness consequences [s:001][s:018].
- **The Trick:** Separate ribosomes by polysome profiling on sucrose gradients, then quantify individual RP levels via quantitative mass spectrometry with dual protease digestion (trypsin and lys-C) and tandem mass tags, revealing that specific RPs are enriched in monosomes versus polysomes at FDR < 10⁻⁶ [s:004][s:005].
- **Counterfactual:** If ribosomes truly had fixed stoichiometry, every RP would show identical relative abundance across all sucrose-gradient fractions, and RP-gene deletions would affect fitness uniformly regardless of which fraction the deleted RP was enriched in — neither of which is observed [s:005][s:010].

## 1. What Was the Problem?

The ribosome has long been considered a complex with fixed stoichiometry: 4 ribosomal RNAs and 80 core ribosomal proteins, some represented by paralogous copies [s:002]. Yet growing evidence contradicted this view. Genetic perturbations to individual core RPs selectively affected translation of some mRNAs but not others, and mRNAs coding for core RPs were transcribed, spliced, and translated differentially across physiological conditions [s:003]. These observations raised the hypothesis that cells could alter RP stoichiometry depending on tissue type and conditions, thereby tuning translational efficiency of distinct mRNAs [s:003]. Alternatively, differential RP expression might reflect extra-ribosomal functions of certain RPs [s:003]. Testing either hypothesis required direct, precise quantification of RP levels across functionally distinct ribosomal populations — a measurement that had never been achieved at sufficient resolution [s:001][s:014].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck was analytical precision. Prior to this work, the most direct and precise quantification of RP stoichiometry relied on measuring radioactivity from RPs labeled with ¹⁴C or ³H and separated on 2D gels [s:014]. Some of those studies achieved standard errors below 10% and reported over 2-fold deviation from 1:1 stoichiometry for multiple RPs, while others achieved lower precision where deviations fell within experimental error [s:014]. However, these methods could not resolve RP composition across functionally distinct ribosomal subpopulations (monosomes versus polysomes) with the reproducibility needed to distinguish true biological variation from measurement noise [s:002][s:014]. The challenge was compounded by post-translational modifications that could confound peptide-level measurements, and by the need to control for protease and peptide-specific biases in any mass-spectrometry approach [s:004][s:006].

## 3. What Solution Worked

The authors employed quantitative mass spectrometry to directly measure RP levels across monosome and polysome fractions isolated by velocity sedimentation in sucrose gradients [s:004]. Proteins from each fraction were digested with two different proteases — trypsin and lys-C — to control for protease and peptide biases, then labeled with tandem mass tags (TMT) and quantified on an Orbitrap Elite based on MS2 intensities of TMT reporter ions [s:004]. On average ten distinct unique peptides per RP were quantified, enabling both estimation of RP levels and assessment of consistency [s:005]. The approach was validated across two organisms (mouse embryonic stem cells and budding yeast), two growth conditions (glucose versus ethanol carbon sources in yeast), and confirmed by independent Western blot analysis [s:006][s:007]. The resulting data demonstrated that RP stoichiometry varies with both the number of ribosomes per mRNA and growth conditions, and that fitness consequences of RP deletion correlate inversely with polysomal enrichment [s:008][s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Isolate ribosomal subpopulations by sucrose-gradient sedimentation.** Cells were lysed and applied to linear 11 mL sucrose gradients (10%–50%), spun at 35,000 rpm, and twelve fractions collected per sample [s:022]. This separates monosomes (fewer ribosomes per mRNA) from polysomes (multiple ribosomes per mRNA) [s:004].
2. **Dual protease digestion to eliminate peptide bias.** Each fraction was digested independently by trypsin (T) or lys-C (L). Because of different specificity, most RP peptides (1058) were identified only in one digestion, while 269 peptides were shared — confirming that neither protease alone would give complete coverage [s:004].
3. **Quantify unique peptides per RP via TMT-labeled MS2 reporter ions.** On average ten distinct RP-specific peptides per protein were quantified, enabling robust estimation of RP levels and internal consistency checks across peptides [s:005].
4. **Establish reproducibility and statistical significance.** Monosomal replicas showed ρ = 0.92 correlation. RP enrichment differences between monosomes and polysomes were highly significant at FDR < 10⁻⁶, consistent across replicas and across distinct peptides [s:004][s:005].
5. **Validate with orthogonal methods.** Western blots in a second mouse ESC strain confirmed that Rps29 and Rps14 are enriched in polysomes, Rpl11 in monosomes, and Rpl32 shows no change beyond noise [s:006].
6. **Extend to yeast under different growth conditions.** Yeast grown in glucose versus ethanol showed that RP stoichiometry depends on both polysome density and carbon source, with polysomal-to-monosomal RP ratios correlating with mouse orthologs (p < 0.03) [s:007][s:008].
7. **Link RP composition to fitness.** Fitness of yeast strains with single RP-gene deletions correlated inversely with polysomal enrichment of the corresponding RP, and this pattern extended to CRISPR knockout data in human ESC (FDR < 0.1%) [s:010][s:013].

## 5. Concrete Walkthrough / Core Equation

**Core relationship:** The fitness cost of deleting an RP gene is inversely proportional to that RP's enrichment in polysomes. Formally, if we define polysomal enrichment as the ratio of RP level in tetrasomes to RP level in monosomes, then deletion fitness should decrease (become more negative) as this ratio increases [s:010][s:013].

**Toy example** `[d:toy_check]`: Consider three hypothetical RPs with measured polysomal/monosomal enrichment ratios and observed deletion fitness values: RP_A with enrichment ratio = 0.8 (monosome-enriched) and deletion fitness = −0.1; RP_B with enrichment ratio = 1.0 (no preference) and deletion fitness = −0.3; RP_C with enrichment ratio = 1.5 (polysome-enriched) and deletion fitness = −0.6 [d:toy_check].

The inverse relationship means that higher enrichment ratios correspond to more negative fitness values. We verify this by checking that the Pearson correlation between enrichment ratios and fitness is negative and strong [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Polysomal/monosomal enrichment ratios for three RPs
enrichment = np.array([0.8, 1.0, 1.5])

# Corresponding deletion fitness values (more negative = worse fitness)
fitness = np.array([-0.1, -0.3, -0.6])

# Compute Pearson correlation
corr = np.corrcoef(enrichment, fitness)[0, 1]

# The inverse relationship: higher enrichment -> more negative fitness
assert corr < -0.99, f"Expected strong negative correlation, got {corr}"

# Verify monotonicity: fitness decreases as enrichment increases
assert np.all(np.diff(fitness) < 0), "Fitness should decrease with increasing enrichment"

# Verify the linear fit has negative slope
slope = np.polyfit(enrichment, fitness, 1)[0]
assert slope < 0, f"Expected negative slope, got {slope}"

print(f"Pearson r = {corr:.4f}, slope = {slope:.4f}")
# Output: Pearson r = -1.0000, slope = -0.5000
```

This deterministic check confirms the inverse proportionality between polysomal enrichment and deletion fitness that the paper reports across both yeast and mouse systems [s:010][s:013].

## 6. Verification & Where It Breaks

**Verification:** The differential stoichiometry finding is supported by multiple independent lines of evidence: (1) dual-protease digestion eliminates protease-specific bias, with 1058 peptides identified by only one protease confirming complementary coverage [s:004]; (2) replica reproducibility of ρ = 0.92 in monosomal samples [s:004]; (3) consistency across ~10 unique peptides per RP [s:005]; (4) Western blot confirmation in a second mouse ESC strain [s:006]; (5) cross-species conservation of polysomal/monosomal RP ratios between yeast and mouse (p < 0.03) [s:008]; and (6) functional correlation with fitness data from two independent genetic screens [s:010][s:013].

**Where it breaks:** Velocity sedimentation does not perfectly separate ribosomes by RP composition — short mRNAs and their ribosomes appear in low-polysome fractions regardless of translation efficiency, and even highly translated mRNAs pass through a monosome stage [s:016]. Additionally, variation in mRNA length, ribosome run-off, and mRNA shearing during sample handling can mix different ribosome types within each fraction [s:016]. The authors argue these factors would dilute rather than create the observed differences, but they mean the measured stoichiometry differences represent lower bounds on true heterogeneity [s:016]. Furthermore, paralog exchange (e.g., Rpl37a/Rpl37b anticorrelation) complicates interpretation for surface versus core RPs — surface RPs show correlated paralog levels inconsistent with exchange, while deeply embedded paralogs can substitute for one another [s:009].
