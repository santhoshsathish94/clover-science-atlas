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
one_sentence_insight: AlphaFold2 applied to full-length human protein chains covers
  98.5% of proteins and doubles confident structural coverage to 58% of residues.
the_trick: Instead of predicting only pre-annotated structural domains, AlphaFold2
  processes entire protein chains end-to-end, preserving inter-domain context that
  domain-only pipelines discard. This enables accurate inter-domain packing geometry
  and captures structured regions that lack domain annotations entirely.
counterfactual: Without full-chain processing, structured regions lacking domain annotations
  would be missed entirely, and multi-domain packing geometry—critical for understanding
  how domains interact—would remain unexplored.
enabling_conditions:
- AlphaFold2 neural architecture with per-residue confidence metric (pLDDT) calibrated
  to experimental accuracy via lDDT-Cα
- Reduced BFD database with Jackhmmer from HMMER3 replacing metagenomics search to
  make proteome-scale MSA construction computationally feasible
- GPU inference scaling with adaptive worker allocation (two GPUs for 1,401–2,000
  residues, four GPUs for 2,001–2,700 residues)
- Constrained relaxation post-processing of predicted structures to relieve steric
  clashes
problem_structure:
  objects: Full-length amino acid sequences (16–2,700 residues) from the human reference
    proteome, each mapped to a three-dimensional atomic coordinate structure with
    per-residue confidence scores.
  unknown: The three-dimensional conformation (atomic coordinates) of each full-length
    protein chain, plus a per-residue confidence estimate indicating whether each
    region is structured or disordered.
  constraints: Sequences must exclude ambiguous residue codes (B, J, O, U, Z, X);
    length capped at 2,700 residues; predictions are single-chain only (no heterotypic
    cross-chain contacts); confidence calibration relies on linear relationship between
    pLDDT and lDDT-Cα.
  objective: Maximize fraction of human proteome residues covered by confident structural
    predictions (pLDDT > 70) while maintaining atomic-level accuracy (pLDDT > 90 for
    rotamer correctness).
  regime: Proteome-scale regime covering ~20,000 human genes simultaneously, where
    prior experimental coverage stood at only 17% of residues and computational resources
    are bounded (~930 GPU days total).
  invariants: The linear calibration between pLDDT and lDDT-Cα (slope ≈ 0.967, intercept
    ≈ 1.9) holds across accuracy bands; pLDDT < 50 reliably identifies disordered
    regions; pTM correlates with actual TM-score (Pearson's r = 0.84).
failed_attempts:
- approach: Domain-restricted structure prediction pipelines that predict only pre-identified
    structural domains rather than full-length chains
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Domain-restricted approaches miss structured regions that have not
    yet been annotated as domains and discard contextual information from the rest
    of the sequence, making inter-domain packing predictions impossible.
  span: s:014
- approach: Experimental structure determination via crystallography, cryo-EM, and
    NMR applied to individual protein targets
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Experimental methods require proteins to be produced in sufficient
    quantities and purified, with targets potentially proving intractable at any stage;
    membrane proteins, large proteins, and disordered regions remain systematically
    underrepresented, capping coverage at 17% of residues.
  span: s:004
- approach: Prior large-scale computational prediction methods whose accuracy, while
    improving through CASP, had not reached routinely high accuracy at proteome scale
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Earlier prediction methods had not achieved the routinely high accuracy
    needed for downstream applications like molecular replacement or druggable pocket
    detection across the full proteome.
  span: s:006
operator_interface:
  requires:
  - A sequence of length within the model's context window (≤2700 residues) with unambiguous
    residue codes
  - A sufficiently rich evolutionary database (reduced or full) to construct a multiple
    sequence alignment capturing co-evolutionary signal
  - A calibrated per-residue confidence metric whose output scale is linearly related
    to ground-truth local accuracy
  produces:
  - Full-chain 3D coordinate predictions with per-residue confidence scores calibrated
    to local distance difference test accuracy
  - A binary or graded confidence mask partitioning residues into structured (pLDDT
    > threshold) vs. disordered (pLDDT < threshold) regions
  - A global topology confidence score (pTM) weighting resolved regions by their probability
    of being experimentally observable
  conflicts_with:
  - Regions with high heterotypic cross-chain contact density where single-chain prediction
    lacks inter-chain context
  - Targets requiring explicit conformational ensembles rather than a single predicted
    structure
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A neural network trained on known input–output pairs amortizes the
    cost of iterative physical inference into a single forward pass, producing calibrated
    per-element confidence scores that partition the output into reliable and unreliable
    regions.

    '
  before_state: 'A large set of sequential inputs (length N) with sparse, fragmentary
    ground-truth structural annotations covering only a small fraction of elements;
    no direct computational path exists to map inputs to full-length outputs at scale.

    '
  obstacle: 'The input–output mapping is too expensive to compute per-instance via
    first-principles methods, and prior decomposition into independently solvable
    sub-problems discards inter-subproblem contextual information, leaving structured
    regions without local annotations unresolvable.

    '
  transformation: 'Train a neural architecture end-to-end on known input–output pairs
    with a learned confidence head; at inference, apply the amortized model to full-length
    inputs (not pre-segmented sub-problems), preserving inter-region context, then
    rank and relax outputs using the calibrated confidence metric to select the highest-quality
    prediction per input.

    '
  invariant_exploited: 'A linear calibration relationship between the model''s internal
    confidence score and an external ground-truth accuracy metric (Pearson r ≈ 0.73),
    enabling the confidence score to serve as a reliable proxy for actual structural
    correctness without access to ground truth at inference time.

    '
  cost_paid: 'Approximately 930 GPU-days of inference compute for five models per
    input; a reduced database (trading MSA depth for speed) and reduced ensembling
    (factor of 8) lower per-instance cost but may sacrifice accuracy on inputs with
    weak evolutionary signal; a hard length cutoff (2700 residues) excludes longer
    inputs entirely.

    '
  preconditions:
  - A training set of input–output pairs sufficient to learn the mapping with generalization
    to unseen inputs
  - An evolutionary database rich enough to produce informative alignment profiles
    for the target input
  - A confidence metric whose calibration to ground-truth accuracy is validated on
    held-out data
  failure_modes:
  - Regions with high inter-chain contact density where single-chain context is insufficient
    for accurate prediction
  - Inputs exceeding the model's length cutoff are silently excluded from coverage
  - Genuinely structured regions with weak evolutionary signal may receive low confidence
    scores, conflating prediction failure with intrinsic disorder
sources:
- id: PMC-8387240
  title: Highly accurate protein structure prediction for the human proteome
  url: https://doi.org/10.1038/s41586-021-03828-1
solves:
- P-highly-accurate-protein-structure-prediction-for-the-hum
uses:
- amortized-neural-structure-inference
- calibrated-per-residue-confidence-scoring
breaks_obstacle:
- domain-restricted-coverage-gap
depends_on: []
combines_with:
- PMC-10468394
provenance:
  memory_snapshot_sha: e71dd9a14667
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 60.21
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-12
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-05
    box: BoxB
    score: 5
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** AlphaFold2 applied at proteome scale covers 98.5% of human proteins with full-chain predictions, expanding confident structural coverage (pLDDT > 70) to 58.0% of all residues—double the prior experimental coverage of 17% [s:002].
- **The Trick:** Rather than restricting prediction to pre-identified domains, AlphaFold2 processes full-length chains, preserving inter-domain contextual information and enabling inter-domain packing predictions that domain-only pipelines discard [s:014].
- **Counterfactual:** Without full-chain processing, structured regions lacking domain annotations would be missed entirely, and multi-domain packing geometry—critical for understanding domain interactions—would remain unexplored [s:014].

## 1. What Was the Problem?

Despite decades of structural biology effort, only 17% of total residues in human protein sequences are covered by experimentally determined structures [s:002]. More than 50,000 human protein structures have been deposited in the PDB, yet only 35% of human proteins map to a PDB entry, and in many cases the structure covers only a fragment of the sequence [s:004]. Experimental structure determination requires overcoming time-consuming hurdles: proteins must be produced in sufficient quantities, purified, and high-quality datasets collected, with targets potentially proving intractable at any stage [s:004]. Properties such as protein size, transmembrane regions, disorder, or susceptibility to conformational change can hinder structure determination depending on the chosen method [s:004]. Full structural coverage of the proteome therefore remains out of reach through experimental methods alone [s:004].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Previous large-scale structure prediction efforts focused on domains—regions of the sequence that fold independently—rather than full-length chains [s:014]. This domain-restricted approach risks missing structured regions that have yet to be annotated and discards contextual information from the rest of the sequence, which might be useful when two or more domains interact substantially [s:014]. Experimental bottlenecks compounded the problem: membrane proteins, in particular, are generally underrepresented in the PDB because they have historically been challenging experimental targets [s:012]. The accuracy of prior prediction methods, while improving through CASP assessments, had not yet reached the routinely high accuracy needed for applications like molecular replacement or druggable pocket detection at proteome scale [s:006].

## 3. What Solution Worked

AlphaFold2 was applied to the UniProt human reference proteome (one representative sequence per gene) with an upper length limit of 2,700 residues, covering 98.5% of human proteins with full chain predictions [s:007]. The pipeline consisted of five steps: MSA construction, template search, inference with five models, model ranking based on mean pLDDT, and constrained relaxation of the predicted structures [s:034]. Key modifications for proteome-scale processing included replacing the metagenomics database BFD search with 'Reduced BFD' using Jackhmmer from HMMER3, and reducing ensembling by a factor of eight [s:034]. The resulting dataset covers 58.0% of residues with confident predictions (pLDDT > 70), of which 35.7% fall within the highest accuracy band (pLDDT > 90) [s:011].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Sequences obtained from UniProt release 2021_02** with 16–2,700 amino acids, excluding sequences with residue codes B, J, O, U, Z, or X [s:034].
2. **MSA construction** used Reduced BFD (first non-consensus sequence from each BFD a3m alignment) via Jackhmmer from HMMER3, reducing computational cost while maintaining search quality [s:034].
3. **Template search** against PDB SEQRES using Hmmsearch with default flags; prior template coverage estimated as maximum percentage sequence identity of all hits covering each residue [s:040].
4. **Inference with five models** run on V100 GPUs; sequences of 1,401–2,000 residues processed by workers with two GPUs, and 2,001–2,700 residues by workers with four GPUs to prevent out-of-memory errors [s:037].
5. **Model ranking** based on mean pLDDT, followed by constrained relaxation of predicted structures [s:034].
6. **Total inference resources** amounted to 930 GPU days for five models per protein; approximately 250 GPU days would suffice for five models of all proteins shorter than 1,400 residues [s:038].
7. **Per-residue confidence metric (pLDDT)** produced on a scale from 0 to 100, estimating agreement with experimental structure based on local distance difference test Cα (lDDT-Cα) [s:009].
8. **High accuracy threshold** set at pLDDT > 90, above which AlphaFold χ1 rotamers are 80% correct for a recent PDB test dataset [s:010].
9. **Predicted TM-score (pTM)** computed by weighting each residue's contribution by the probability of it being experimentally resolved, downweighting unstructured parts [s:017].
10. **Disorder prediction** validated using pLDDT as a competitive predictor with AUC of 0.897 on CAID benchmark, and experimentally resolved head achieving AUC of 0.921 [s:026].

## 5. Concrete Walkthrough / Core Equation

The pLDDT-to-lDDT-Cα calibration relationship from Fig. 1a provides a concrete algebraic identity: the least-squares linear fit is y = (0.967 ± 0.001) × x + (1.9 ± 0.1), where x is pLDDT and y is lDDT-Cα [s:008]. This linear relationship with Pearson's r = 0.73 demonstrates that pLDDT is well-calibrated to predict actual structural accuracy [s:008]. Below is a deterministic verification of this calibration formula using fixed test values [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Calibration formula from [s:008]: y = 0.967 * x + 1.9
# Test with pLDDT values at key thresholds
pLDDT_values = np.array([70.0, 90.0, 95.0, 50.0])

# Apply calibration formula
lDDT_predicted = 0.967 * pLDDT_values + 1.9

# Verify specific values
# At pLDDT = 70: lDDT = 0.967 * 70 + 1.9 = 69.59
assert abs(lDDT_predicted[0] - 69.59) < 0.01, f"Expected ~69.59, got {lDDT_predicted[0]}"

# At pLDDT = 90: lDDT = 0.967 * 90 + 1.9 = 88.93
assert abs(lDDT_predicted[1] - 88.93) < 0.01, f"Expected ~88.93, got {lDDT_predicted[1]}"

# At pLDDT = 95: lDDT = 0.967 * 95 + 1.9 = 93.765
assert abs(lDDT_predicted[2] - 93.765) < 0.01, f"Expected ~93.765, got {lDDT_predicted[2]}"

# Verify linear relationship holds (slope and intercept)
slope = 0.967
intercept = 1.9
for i, x in enumerate(pLDDT_values):
    expected_y = slope * x + intercept
    assert abs(lDDT_predicted[i] - expected_y) < 1e-10, "Linear formula verification failed"
```

## 6. Verification & Where It Breaks

AlphaFold's accuracy was validated in CASP14, which focuses on challenging proteins dissimilar to structures already available in the PDB [s:013]. For the human proteome, 70% of predictions on long multi-domain proteins (>800 resolved residues with template filter) achieved TM-score > 0.7 [s:016]. The pTM metric correlates well with actual TM-score (Pearson's r = 0.84) on recent PDB test datasets [s:017]. However, AlphaFold has much lower accuracy for regions where the chain has a high percentage of heterotypic, cross-chain contacts [s:027]. Regions with pLDDT < 50 adopt a readily identifiable ribbon-like appearance and should not be interpreted as structures but rather as a prediction of disorder [s:028]. Some proportion of residues without confident predictions will be genuine failures where a fixed structure exists but AlphaFold does not predict it, while others represent regions unstructured in isolation, falling outside the scope of single-chain structure prediction [s:031].
