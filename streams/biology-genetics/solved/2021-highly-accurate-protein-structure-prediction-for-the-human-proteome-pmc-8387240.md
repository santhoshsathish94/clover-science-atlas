---
schema_version: '2.1'
id: PMC-8387240
kind: solved_problem
title: Highly accurate protein structure prediction for the human proteome
year: 2021
streams:
- biology-genetics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 32121ec70b66baf7273b94d47c791ab042e2af1262057e53c9cb349ecc855046
one_sentence_insight: AlphaFold2 at proteome scale covers 98.5% of human proteins with full-chain predictions,
  doubling confident structural coverage to 58% of all residues.
the_trick: A per-residue confidence metric (pLDDT) calibrated against experimental lDDT-Cα scores enables
  reliable filtering of accurate predictions from unreliable ones across the entire proteome. A predicted
  TM-score (pTM) weighted by an experimentally resolved head identifies confident multi-domain packings
  even without templates, solving the inter-domain accuracy problem.
counterfactual: Without the pLDDT confidence metric, the 42% of residues predicted below pLDDT 70—largely
  intrinsically disordered regions—would be indistinguishable from accurate predictions, making the dataset
  practically unusable for downstream tasks like molecular replacement or drug design.
enabling_conditions:
- AlphaFold2 achieves sub-Ångström backbone accuracy routinely even for proteins without templates (CASP14)
- Per-residue pLDDT confidence metric is well-calibrated against experimental lDDT-Cα (Pearson r = 0.73)
- Five-model inference per protein with mean-pLDDT ranking and constrained relaxation
- Multi-GPU inference pipeline handles sequences up to 2,700 residues
- UniProt human reference proteome provides one representative sequence per gene as input
problem_structure:
  objects: Full-length amino acid sequences (16–2,700 residues) from the human proteome, multiple sequence
    alignments from homology search, template structures from PDB, and per-residue 3D coordinate predictions.
  unknown: Full-chain 3D backbone and side-chain coordinates for each human protein, plus a per-residue
    confidence score (pLDDT) and a per-model global accuracy estimate (pTM) that together partition residues
    into reliable and unreliable predictions.
  constraints: Predictions must cover full-length chains (not just domains), handle intrinsically disordered
    regions without forcing false structure, account for multi-domain packing without templates, and operate
    within GPU memory limits for sequences up to 2,700 residues.
  objective: Maximize the fraction of human proteome residues with confident structural predictions (pLDDT
    > 70) while ensuring calibrated reliability so that high-confidence predictions are genuinely accurate
    for downstream structural biology tasks.
  regime: Full proteome scale (~20,000 human proteins), where many proteins lack close homologs in the
    PDB, many contain long disordered regions, and multi-domain architectures require inter-domain packing
    accuracy beyond single-domain prediction.
  invariants: The linear calibration relationship between pLDDT and experimental lDDT-Cα (slope ≈ 0.967,
    intercept ≈ 1.9) holds across diverse protein families; pLDDT > 90 corresponds to χ1 rotamer accuracy
    of ~80%; regions with pLDDT < 50 consistently indicate disorder rather than structured regions.
failed_attempts:
- approach: Domain-level prediction instead of full-length chain prediction
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Previous large-scale efforts focused on independently folding domains rather than full-length
    chains, risking missed structured regions outside domains and discarding contextual information about
    inter-domain packing.
  span: s:014
- approach: Traditional homology modeling requiring template structures with sufficient sequence identity
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Homology modeling required template structures with sufficient sequence identity, failing
    entirely for proteins without close homologs in the PDB, leaving a large fraction of the proteome
    unpredicted.
  span: s:006
- approach: CASP14-scale AlphaFold2 prediction without proteome-scale application or calibrated confidence
    filtering
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Although CASP14 demonstrated AlphaFold2 achieved sub-Ångström accuracy, no prior study
    applied it at full proteome scale, and the lack of a well-calibrated sequence-resolved confidence
    measure meant reliable predictions could not be distinguished from unreliable ones across an entire
    proteome.
  span: s:009
operator_interface:
  requires:
  - A sequence-level input with sufficient evolutionary profile (MSA) or template coverage to seed the
    inference
  - A calibrated per-residue confidence metric whose scale is validated against ground-truth accuracy
    on held-out data
  - Multiple independent inference runs per input to enable ranking and variance reduction
  produces:
  - Per-residue confidence scores calibrated to a known accuracy scale, enabling threshold-based filtering
    of reliable vs unreliable predictions
  - Full-chain structural predictions with quantified domain-level packing confidence via a head-weighted
    aggregate score
  - A binary or graded partition of input residues into confident and unconfident sets without requiring
    experimental validation
  conflicts_with:
  - Inputs where inter-chain (heterotypic) contacts dominate the structural interface, as the operator
    predicts isolated-chain geometry only
  - Regions that are structured only in complex with a binding partner, where the confidence metric correctly
    flags low accuracy but cannot recover the bound conformation
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A learned inference operator maps high-dimensional sequential inputs to structured geometric
    outputs, accompanied by a calibrated per-element confidence metric that partitions outputs into reliable
    and unreliable regions without ground-truth access.

    '
  before_state: 'A set of sequential inputs (each of variable length) with associated evolutionary or
    similarity profiles, but no reliable geometric or structural realization for the majority of elements;
    confidence in any prediction is uncalibrated and indistinguishable from noise.

    '
  obstacle: 'The mapping from sequential input to geometric output is underdetermined for elements lacking
    sufficient similarity to known solutions, and no intrinsic signal distinguishes accurate predictions
    from inaccurate ones, making bulk deployment impossible without a calibrated filter.

    '
  transformation: 'Apply a learned amortized inference function (trained end-to-end on known input-output
    pairs) to each input, producing multiple candidate outputs; rank candidates by a learned per-element
    confidence score; apply a monotone calibration mapping (validated on held-out ground truth) to convert
    raw confidence into an interpretable accuracy scale; threshold to partition elements into confident
    and unconfident sets.

    '
  invariant_exploited: 'The learned confidence metric is approximately linearly related to a known accuracy
    measure (validated via Pearson correlation on held-out data), enabling a single scalar threshold to
    reliably separate accurate from inaccurate predictions across a heterogeneous input distribution.

    '
  cost_paid: 'Multiple inference passes per input (5× in the source) to enable ranking; GPU-hours scaling
    superlinearly with input length (multi-GPU for long sequences); residual inaccuracy in low-confidence
    regions that are flagged but not resolved; systematic degradation when inter-element dependencies
    (cross-chain contacts) are present but not modeled.

    '
  preconditions:
  - A training distribution of input-output pairs sufficient for the learned model to generalize to unseen
    inputs
  - A held-out validation set with ground-truth outputs to calibrate the confidence metric to an interpretable
    scale
  - Inputs must be decomposable into per-element predictions (i.e., the output is a per-element geometric
    realization, not a single global scalar)
  failure_modes:
  - When the true output depends on interactions with external elements not present in the input (e.g.,
    inter-chain contacts), the operator produces systematically low-confidence but potentially misleading
    predictions
  - When the confidence calibration is extrapolated beyond the distribution of the validation set, the
    linear mapping may break down and thresholds lose reliability
  - For inputs with very high intrinsic variability (conformational ensembles), a single-point prediction
    with a confidence score cannot represent the multimodal output distribution
sources:
- id: PMC-8387240
  title: Highly accurate protein structure prediction for the human proteome
  url: https://doi.org/10.1038/s41586-021-03828-1
solves:
- P-highly-accurate-protein-structure-prediction-for-the-hum
uses:
- calibrated-per-residue-confidence-filtering
- multi-model-ranking-and-relaxation
- template-weighted-head-scoring
breaks_obstacle:
- full-chain-structural-coverage-gap
- uncalibrated-confidence-indistinguishability
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: c04c8c9022c3
  domain_engineer:
    role: eng-13
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 58.74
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
    exec_on: eng-04
    box: BoxB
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
- **One-Sentence Insight:** AlphaFold2 applied at proteome scale covers 98.5% of human proteins with full-chain predictions, expanding confident structural coverage (pLDDT > 70) to 58.0% of all residues—double the coverage provided by experimental structures alone [s:002][s:011].
- **The Trick:** A per-residue confidence metric (pLDDT) calibrated against experimental lDDT-Cα scores enables reliable filtering of accurate predictions from unreliable ones, while a predicted TM-score (pTM) weighted by an "experimentally resolved head" identifies confident multi-domain packings even without templates [s:009][s:017].
- **Counterfactual:** Without the pLDDT confidence metric, the 42% of residues predicted below pLDDT 70—which largely correspond to intrinsically disordered regions—would be indistinguishable from accurate predictions, making the dataset practically unusable for downstream tasks like molecular replacement or drug design [s:011][s:028].

## 1. What Was the Problem?
Despite decades of structural biology effort, only 17% of total residues in human protein sequences are covered by experimentally determined structures, and only 35% of human proteins map to any PDB entry [s:002][s:004]. Experimental structure determination requires overcoming time-consuming hurdles: proteins must be produced in sufficient quantities, purified, and crystallized or prepared for cryo-EM, with targets often proving intractable due to size, transmembrane regions, disorder, or conformational flexibility [s:004]. Many structures cover only fragments of sequences, leaving full-length structural coverage of the proteome largely unachieved [s:004]. This gap limits structure-based drug development, targeted mutagenesis, and mechanistic understanding of biological processes [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous large-scale structure prediction efforts focused on domains—regions that fold independently—rather than full-length chains, risking missed structured regions and discarding contextual information about inter-domain packing [s:014]. Traditional homology modeling required template structures with sufficient sequence identity, failing for proteins without close homologs in the PDB [s:006]. CASP14 demonstrated that AlphaFold2 achieved sub-Ångström backbone accuracy routinely, even for challenging proteins without templates or with few related sequences, but no prior study had applied such accuracy at full proteome scale [s:006]. The bottleneck was not just prediction accuracy but also the lack of a well-calibrated, sequence-resolved confidence measure to distinguish reliable predictions from unreliable ones across an entire proteome [s:009].

## 3. What Solution Worked
The team applied AlphaFold2 to the UniProt human reference proteome (one representative sequence per gene, 16–2,700 residues), producing full-chain predictions for 98.5% of human proteins [s:007]. The pipeline used five models per protein, ranked by mean pLDDT, followed by constrained relaxation [s:0034]. Total inference consumed 930 GPU days on V100 GPUs, with long sequences (>1,400 residues) assigned to multi-GPU workers [s:037][s:038]. The resulting dataset covers 58.0% of residues with confident predictions (pLDDT > 70), of which 35.7% fall in the highest accuracy band (pLDDT > 90) where χ1 rotamers are 80% correct [s:010][s:011]. Predictions are freely available at https://alphafold.ebi.ac.uk/ [s:030].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **MSA construction and template search:** Sequences were searched against Reduced BFD using Jackhmmer from HMMER3, with template coverage estimated via Hmmsearch against PDB SEQRES [s:034][s:040].
2. **Five-model inference:** Each sequence was inferenced five times on V100 GPUs; sequences of 1,401–2,000 residues used two GPUs, and 2,001–2,700 residues used four GPUs to prevent out-of-memory errors [s:037].
3. **Model ranking and relaxation:** Models were ranked by mean pLDDT, and at least four relaxed full-chain models were successfully produced per protein [s:034].
4. **Confidence calibration:** pLDDT was validated against experimental lDDT-Cα on 10,215 held-out PDB chains (2,756,569 residues), showing Pearson's r = 0.73 with linear fit y = (0.967 ± 0.001) × x + (1.9 ± 0.1) [s:008].
5. **Multi-domain assessment:** pTM scores, weighted by an experimentally resolved head, correlated with actual TM-score at Pearson's r = 0.84 on 151 long chains (>800 residues, <30% template identity), with 70% of predictions achieving TM-score > 0.7 [s:016][s:017].
6. **Disorder identification:** pLDDT achieved AUC 0.897 as a disorder predictor on the CAID benchmark (178,124 residues), with the experimentally resolved head reaching AUC 0.921 [s:026].

## 5. Concrete Walkthrough / Core Equation
Consider a toy example where we verify the linear calibration relationship between pLDDT and lDDT-Cα reported in the paper: y = (0.967 ± 0.001) × x + (1.9 ± 0.1) [s:008]. We construct a small fixed array of pLDDT values and compute the predicted lDDT-Cα using the central slope and intercept, then verify the algebraic identity holds exactly. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Fixed pLDDT values (x-axis)
pLDDT_values = np.array([70.0, 80.0, 90.0, 95.0, 100.0])

# Linear fit parameters from [s:008]: y = 0.967 * x + 1.9
slope = 0.967
intercept = 1.9

# Compute predicted lDDT-Cα values
predicted_lDDT = slope * pLDDT_values + intercept

# Verify the linear relationship holds exactly for these points
# For pLDDT = 90, predicted lDDT should be 0.967 * 90 + 1.9 = 88.93
assert np.isclose(predicted_lDDT[2], 88.93, rtol=1e-10), "Linear fit verification failed"

# Verify monotonicity: higher pLDDT should always give higher predicted lDDT
assert np.all(np.diff(predicted_lDDT) > 0), "Monotonicity check failed"

# Verify slope is positive (correlation direction)
assert slope > 0, "Slope should be positive"

print("Linear calibration identity verified successfully")
```

## 6. Verification & Where It Breaks
AlphaFold's accuracy was validated in CASP14, which focuses on challenging proteins dissimilar to existing PDB structures [s:013]. For the human proteome, where many proteins have high-identity templates, evaluation on CAMEO benchmark targets showed AlphaFold adds substantial accuracy over the BestSingleStructuralTemplate baseline across a wide range of template identities [s:013]. However, accuracy degrades for regions with high heterotypic (cross-chain) contacts: a systematic analysis of 3,007 recent PDB chains showed much lower AlphaFold accuracy for chains with high ratios of heterotypic contacts [s:025][s:027]. Regions with pLDDT < 50 adopt a ribbon-like appearance and should be interpreted as predictions of disorder rather than structures [s:028]. The dataset includes 1,290 proteins with substantial regions (>200 residues, pLDDT ≥ 70) lacking good templates, representing genuine novel predictions [s:011]. For multi-domain proteins, inter-domain accuracy is lower than within-domain accuracy, though 187 proteins achieve pTM > 0.8 [s:018]. The authors caution that low-confidence regions may encompass both intrinsically disordered regions and regions structured only in complex, requiring future methods to predict structure in complex or distributions over possible states [s:027][s:031].
