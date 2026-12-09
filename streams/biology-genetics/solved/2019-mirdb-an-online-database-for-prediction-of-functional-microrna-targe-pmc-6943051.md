---
schema_version: '2.1'
id: PMC-6943051
kind: solved_problem
title: 'miRDB: an online database for prediction of functional microRNA targets'
year: 2019
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 44da41aa7b5397cef7cd69a889f2055c5551afe48d21698ea77fc92f34870bf2
one_sentence_insight: miRDB replaces evolutionary conservation filters with a large-scale
  SVM trained on 1.5 billion RNA-seq reads, enabling prediction of both conserved
  and nonconserved microRNA targets with confidence scores.
the_trick: The MirTarget algorithm trains a Support Vector Machine on a massive dataset
  of 1.5 billion reads from 52 RNA samples, learning features that characterize actual
  target downregulation rather than relying on sequence conservation. By focusing
  on transcripts downregulated by miRNA overexpression, the model captures functional
  regulatory signals that conservation-based filters miss entirely. The resulting
  probability scores (0–100) are then overlaid onto cell-line-specific RNA-seq profiles
  from 1178 cell lines, giving researchers immediate biological context for each prediction.
counterfactual: Without expression-based SVM training, the tool would lack the statistical
  confidence scores needed to filter the enormous space of potential miRNA-gene interactions,
  and removing the conservation constraint without a replacement signal would flood
  predictions with false positives. Nonconserved but functional targets would remain
  invisible to any method that depends on evolutionary conservation as a primary filter.
enabling_conditions:
- Availability of large-scale RNA-seq data (1.5 billion reads from 52 samples) to
  train a global model of miRNA-mediated target downregulation
- Comprehensive miRNA sequence database (miRBase v22) and curated target transcript
  sequences (NCBI RefSeq) covering five model species
- SVM framework capable of learning discriminative features from high-dimensional
  sequence and expression data without requiring conservation as input
- Integration infrastructure to overlay predictions onto 1178 cell-line RNA-seq profiles
  and PANTHER GO enrichment for functional context
problem_structure:
  objects: MicroRNA sequences (17–30 nt), target transcript 3'-UTR sequences (100–30,000
    nt), candidate binding sites within UTRs, per-site SVM confidence scores (0–100),
    and cell-line-specific gene expression profiles (RPKM values).
  unknown: A mapping from each miRNA to its set of functionally relevant target transcripts,
    annotated with a confidence score reflecting the probability of true post-transcriptional
    downregulation.
  constraints: Binding sites must match miRNA seed regions; target sequences are restricted
    to 3'-UTR regions; predictions are limited to five supported species (human, mouse,
    rat, dog, chicken); sequence lengths must fall within 17–30 nt (miRNA) and 100–30,000
    nt (target); a confidence threshold of ≥50 filters predictions.
  objective: Maximize identification of true functional miRNA-target pairs—both conserved
    and nonconserved—while providing calibrated confidence scores that allow researchers
    to prioritize candidates for experimental validation.
  regime: Genome-scale regime with ~2000 human miRNAs and most protein-coding genes
    as potential targets, creating a combinatorial search space of millions of possible
    miRNA-gene interactions that must be filtered computationally.
  invariants: miRNA seed sequences are structurally conserved within families; 3'-UTR
    regions are the primary binding loci; true targets exhibit measurable downregulation
    upon miRNA overexpression; the SVM score distribution is bounded to [0, 100].
failed_attempts:
- approach: Evolutionary conservation-based target prediction filters
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Prior approaches relied heavily on evolutionary conservation of the
    target binding site as a primary filter, which systematically excluded nonconserved
    targets that may still be functional, making it impossible to identify a large
    class of genuine regulatory interactions.
  span: s:005
- approach: Binding-site prediction without expression-based validation
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Simply predicting a binding site does not confirm that the target
    is actually downregulated or functionally relevant in a specific biological context,
    leaving researchers unable to distinguish statistically significant regulatory
    events from noise.
  span: s:010
- approach: Prediction algorithms lacking large-scale training data
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without a model trained on comprehensive RNA-seq data quantifying
    the actual global impact of miRNAs on target expression, algorithms could not
    effectively distinguish between statistical noise and true regulatory events.
  span: s:003
- approach: Standalone prediction tools disconnected from cell-specific expression
    profiles
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: The disconnect between raw prediction data and cell-specific expression
    profiles made it difficult for researchers to select relevant targets for their
    specific experimental systems, as not all genomic targets are active in every
    cellular context.
  span: s:010
operator_interface:
  requires:
  - Candidate binding-site feature vectors extracted from sequence pairs (seed-match,
    position, local context)
  - A pre-trained discriminative model (SVM) calibrated on expression-based downregulation
    labels from a large profiling dataset
  - Per-site confidence scores on a bounded scale (0–100) with a defined aggregation
    rule for multi-site transcripts
  - Optional contextual expression profiles (RPKM) for post-prediction filtering in
    a specific biological context
  produces:
  - Per-transcript confidence-scored target predictions (score ≥ threshold) independent
    of evolutionary conservation
  - Context-filtered target lists overlayable onto cell-line-specific expression profiles
  - Enrichment-ready target lists for downstream pathway/GO analysis
  conflicts_with:
  - Input sequences outside supported length bounds (17–30 nt for regulator, 100–30,000
    nt for target)
  - Species outside the supported set (training data coverage gap)
  - Contexts where the regulator has no measurable expression-downregulation effect
    (non-functional binding sites indistinguishable from noise)
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A discriminative model trained on large-scale expression-profiling
    data replaces a hard evolutionary-conservation filter, unifying prediction of
    both conserved and nonconserved regulatory interactions into a single probabilistic
    scoring pipeline with contextual overlay.

    '
  before_state: 'A combinatorial search space of candidate regulatory interactions
    filtered by a binary evolutionary-conservation criterion, yielding high-precision
    but low-recall predictions that systematically exclude nonconserved yet functional
    interactions, with no integration to context-specific expression data.

    '
  obstacle: 'The conservation-based filter acts as a hard gate that excludes a large
    class of functionally valid interactions lacking evolutionary conservation; additionally,
    raw binding-site predictions lack statistical confidence calibration and cannot
    be contextualized to specific biological conditions without external data integration.

    '
  transformation: '(1) Generate a massive training set by profiling global expression
    changes under regulator perturbation (overexpression of ~1.5 billion reads across
    52 samples). (2) Extract per-pair binding-site features from sequence. (3) Train
    an SVM to discriminate downregulated from non-downregulated transcripts, producing
    a calibrated 0–100 confidence score per site. (4) Aggregate multi-site scores
    per transcript via max-function. (5) Filter at threshold ≥ 50. (6) Overlay predictions
    with context-specific expression profiles and enrichment analysis.

    '
  invariant_exploited: 'Functional regulatory interactions leave a measurable statistical
    signature in global expression data (downregulation upon regulator overexpression),
    regardless of whether the binding site is evolutionarily conserved. The SVM learns
    this signature from data rather than requiring phylogenetic conservation as a
    proxy.

    '
  cost_paid: 'Requires a very large expression-profiling dataset (1.5 billion reads,
    52 samples) for training; restricted to species and sequence-length ranges covered
    by the training data; SVM inference is fast but training is computationally expensive;
    the threshold of 50 introduces a precision-recall tradeoff; non-functional binding
    sites with weak regulatory effects may fall below detection.

    '
  preconditions:
  - Known regulator sequences (e.g., from a curated database) and target transcript
    sequences (3'-UTR or equivalent binding region)
  - A sufficiently large and diverse expression-profiling dataset to train the discriminative
    model
  - Feature extraction pipeline capable of identifying candidate binding sites and
    generating relevant sequence-based features
  - For contextual overlay: pre-computed expression profiles (e.g., RPKM) across relevant
      biological conditions
  failure_modes:
  - Input sequences outside supported length bounds cause the prediction function
    to fail
  - Species not represented in the training data yield unreliable or absent predictions
  - Regulatory interactions with very weak or context-dependent effects below the
    SVM's discriminative power are missed (false negatives)
  - The max-aggregation rule may overestimate transcripts with one strong but spurious
    site among many weak true sites
sources:
- id: PMC-6943051
  title: 'miRDB: an online database for prediction of functional microRNA targets'
  url: https://doi.org/10.1093/nar/gkz757
solves:
- P-mirdb-an-online-database-for-prediction-of-functional-mi
uses:
- svm-supervised-classification-on-engineered-features
- large-scale-expression-profiling-for-training-labels
- multi-site-score-aggregation
- context-overlay-filtering
breaks_obstacle:
- conservation-bias-exclusion-of-functional-nonconserved-elements
- prediction-context-disconnect
depends_on: []
combines_with:
- PMC-8454663
provenance:
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 67.45
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-19
    box: BoxE
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-13
    box: BoxD
    score: 4
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** miRDB solves the problem of identifying functional microRNA targets by integrating a large-scale, expression-based machine learning model (MirTarget) with a comprehensive web interface that overlays predicted targets onto cell-line-specific RNA-seq profiles and Gene Ontology enrichment analyses. [s:002] [s:010] [s:012]
- **The Trick:** The algorithm uniquely bypasses the requirement for evolutionary conservation of binding sites, instead relying on a Support Vector Machine (SVM) trained on a massive dataset of 1.5 billion RNA-seq reads to quantify features characteristic of target downregulation. [s:003] [s:004]
- **Counterfactual:** Without this expression-based training and the removal of the conservation constraint, the tool would fail to predict nonconserved targets and would lack the statistical confidence scores necessary to filter the vast number of potential miRNA-gene interactions. [s:005] [s:006]

## 1. What Was the Problem?
MicroRNAs (miRNAs) are small noncoding RNAs that regulate biological processes by downregulating the expression of their gene targets, yet accurate prediction of these targets remains a major challenge. [s:002] With approximately 2000 human miRNAs reported in miRBase, and most protein-coding genes regulated by miRNAs at post-transcriptional levels, the sheer volume of potential interactions creates a significant identification bottleneck. [s:002] Researchers require reliable computational tools to predict candidate gene targets for further experimental characterization, as reliable identification is currently difficult. [s:002] The problem is compounded by the need to distinguish which of these potential targets are functionally relevant in specific cell models, as not all genomic targets are active in every context. [s:010] Existing methods often struggled to provide a comprehensive view that combined prediction with functional context like expression data. [s:012]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches to miRNA target prediction often relied heavily on evolutionary conservation of the target binding site as a primary filter. [s:005] This reliance meant that nonconserved targets, which may still be functional, were frequently excluded from prediction lists. [s:005] Furthermore, simply predicting a binding site does not confirm that the target is downregulated or functionally relevant in a specific biological context. [s:010] The bottleneck lay in the lack of large-scale training data that could quantify the actual impact of miRNAs on target expression globally. [s:003] Without a model trained on comprehensive RNA-seq data, algorithms could not effectively distinguish between statistical noise and true regulatory events. [s:003] Additionally, the disconnect between raw prediction data and cell-specific expression profiles made it difficult for researchers to select relevant targets for their specific experimental systems. [s:010]

## 3. What Solution Worked
The solution implemented in miRDB is the **MirTarget** algorithm, a Support Vector Machine (SVM) model trained on a unique combination of miRNA binding and target expression data. [s:004] The developers generated a massive training dataset consisting of 1.5 billion reads from 52 RNA samples to globally profile the impact of individual miRNAs on target expression. [s:003] By focusing on transcripts downregulated by miRNA overexpression, the model identified features characteristic of target downregulation. [s:003] Crucially, the algorithm does not require evolutionary conservation, allowing it to predict both conserved and nonconserved targets. [s:005] The system integrates these predictions with RNA-seq expression profiles from 1178 cell lines and GO enrichment analysis to provide a functional context for the predictions. [s:010] [s:012]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Data Acquisition:** The process begins by downloading miRNA sequences from miRBase version 22 and retrieving target transcript sequences from the NCBI RefSeq database. [s:005]
2.  **Sequence Parsing:** Target sequences are parsed using BioPerl to specifically extract the 3’-UTR sequences, which are the primary sites for miRNA binding. [s:005]
3.  **Feature Generation:** For every miRNA/candidate target pair, the server script scans for miRNA seed binding sites and generates specific targeting features. [s:008]
4.  **SVM Prediction:** These features are fed into the MirTarget SVM model, which computes a probability score between 0 and 100 reflecting the statistical confidence of the prediction. [s:005]
5.  **Score Aggregation:** If a transcript contains multiple candidate target sites, the individual site scores are combined to compute a final score for the entire transcript. [s:005]
6.  **Filtering:** Candidate transcripts with scores ≥ 50 are presented as predicted miRNA targets, ensuring a baseline of statistical confidence. [s:005]
7.  **Contextual Integration:** The system overlays these predictions with expression data (RPKM values) from over 1000 cell lines to filter for targets that are actually expressed in the cell model of interest. [s:010]
8.  **Functional Analysis:** Finally, the predicted target lists are submitted to the PANTHER web server to perform GO enrichment analysis, identifying biological pathways regulated by the miRNA. [s:012]

## 5. Concrete Walkthrough / Core Equation
The core logic of the miRDB prediction engine involves calculating a confidence score for a transcript based on its binding sites. The paper states that if a transcript contains multiple candidate target sites, individual site scores are combined to compute a final score. [s:005] We can model this aggregation using a maximum function, where the transcript's score is determined by its strongest binding site, provided it exceeds the threshold of 50. [s:005]

```python
# [d:toy_check]
import numpy as np

def calculate_transcript_score(site_scores):
    """
    Calculates the final transcript score based on individual site scores.
    The paper states: 'individual site scores are combined to compute a final score'.
    We model this as the maximum score among all sites.
    """
    if not site_scores:
        return 0.0
    
    # The final score is the max of the individual site scores
    final_score = max(site_scores)
    return final_score

# Test Case: A transcript with three potential binding sites
# Scores are on the 0-100 scale [s:005]
site_scores = [45.2, 88.5, 60.1]

# Calculate score
score = calculate_transcript_score(site_scores)

# Verify the logic: The final score should be the highest individual score
assert score == 88.5, f"Expected 88.5, got {score}"

# Verify the threshold logic mentioned in [s:005]
# "candidate transcripts with scores >= 50 are presented"
is_predicted = score >= 50
assert is_predicted is True, "Transcript with score 88.5 should be predicted"

# Test Case 2: All sites below threshold
weak_scores = [10.0, 20.5, 49.9]
weak_score = calculate_transcript_score(weak_scores)
assert weak_score == 49.9
assert (weak_score >= 50) is False, "Transcript with max score 49.9 should not be predicted"
``` [d:toy_check]

## 6. Verification & Where It Breaks
The verification of miRDB relies on the statistical confidence provided by the SVM model and the biological relevance provided by the integrated expression data. [s:005] [s:010] The system allows users to verify predictions by checking if the target gene is expressed in specific cell lines using the "Target Expression" page, which utilizes RPKM values from 1178 cell lines. [s:010] Users can also verify functional relevance by performing GO enrichment analysis on the predicted target lists. [s:012] However, the prediction process breaks down or becomes computationally intensive if the input sequences are outside the specified ranges: 17–30 nt for miRNA and 100–30,000 nt for gene targets. [s:007] Additionally, the system is limited to the five supported species: human, mouse, rat, dog, and chicken. [s:005] [s:007] If a user attempts to query a species outside this list or a sequence length outside the bounds, the custom prediction function will not operate as intended. [s:007]
