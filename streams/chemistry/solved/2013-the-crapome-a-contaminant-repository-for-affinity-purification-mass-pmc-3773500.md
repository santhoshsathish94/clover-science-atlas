---
schema_version: '2.1'
id: PMC-3773500
kind: solved_problem
title: 'The CRAPome: a contaminant repository for affinity purification–mass spectrometry data'
year: 2013
streams:
- chemistry
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 7b60003dfbe92221e58d75b9d8c379407dbc53abab8952ef3be8dcbb985e4e31
one_sentence_insight: Pooling hundreds of negative-control AP-MS experiments across laboratories into
  a shared repository creates a comprehensive contaminant profile that single-study controls cannot match.
the_trick: The authors recognized that nonspecific binding to resin, tags, and abundant cellular proteins
  is largely bait-independent—reproducible across experiments regardless of which protein is studied—so
  aggregating 360 negative controls from 12 laboratories into a uniformly processed, controlled-vocabulary-annotated
  database dramatically increases contaminant coverage. Users can then select condition-matched controls
  and apply statistical scoring (SAINT or Fold Change) to separate true interactors from background.
counterfactual: Without a shared repository, each small-scale study relies on one or a few negative controls
  that miss many contaminants due to undetected experimental variations and low-abundance peptides escaping
  detection, leaving true interactors buried under incompletely characterized background noise.
enabling_conditions:
- Negative controls are largely bait-independent, so contaminant profiles transfer across different bait
  proteins and laboratories.
- Uniform data processing pipeline (X!Tandem, Trans-Proteomic Pipeline, fixed search parameters) ensures
  cross-laboratory comparability.
- Controlled vocabulary annotation across 14 experimental categories enables users to select condition-matched
  controls from the repository.
- Web-accessible database with standardized mzXML format allows community contribution and programmatic
  querying.
problem_structure:
  objects: Sets of protein identifications (spectral counts per protein per experiment) from affinity
    purifications, each experiment tagged with bait identity, cell line, epitope tag, purification scheme,
    and other controlled-vocabulary annotations. Negative-control experiments lacking bait protein.
  unknown: A probabilistic or ratio-based score for each protein-bait pair indicating whether it is a
    true interactor versus a background contaminant, computed by comparing bait-purification spectral
    counts against a background contaminant profile.
  constraints: Spectral counts are discrete, non-negative integers subject to Poisson-like sampling noise.
    Low-abundance proteins may escape detection entirely in any single run. Contaminants can spike to
    high abundance in individual controls due to batch effects. Normalization must account for varying
    total spectral counts across experiments.
  objective: Maximize the separation between true protein-protein interactions and nonspecific background
    contaminants, quantified by ROC enrichment against known interaction databases (iRefIndex).
  regime: Small-scale AP-MS studies with limited negative controls (typically 1–3 per study), moderate
    protein identification counts (tens to hundreds of gene symbols per experiment), and reliance on spectral
    counting rather than high-resolution MS1 quantification.
  invariants: The contaminant profile is largely invariant across different bait proteins—the same set
    of proteins binds nonspecifically to resin, tags, and abundant cellular components regardless of the
    specific bait being studied. This bait-independence is the structural property that makes cross-experiment
    pooling valid.
failed_attempts:
- approach: Reliance on one or a few negative-control experiments per individual AP-MS study to characterize
    background contaminants.
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: Individual negative control experiments fail to capture all contaminants because small
    variations in sample preparation influence protein recovery, and low-abundance peptides may not be
    reliably detected in any single MS analysis, leaving the background profile incompletely characterized.
  span: s:004
- approach: Reporting contaminant lists in individual studies without a central repository or shared software
    tools.
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior to the CRAPome, contaminant lists existed only as scattered per-study reports with
    no central repository and no freely available software tools for their utilization, preventing systematic
    cross-study aggregation and standardized scoring.
  span: s:019
- approach: Using average spectral counts across controls (FC-A) without guarding against contaminants
    that spike to high abundance in individual controls.
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Contaminants like myosin and its co-purifying proteins can spike to high abundance in
    some controls or across batches, making the average-based Fold Change score unreliable and requiring
    a secondary conservative score (FC-B) that uses the highest normalized spectral counts to dilute out
    these rare contaminants.
  span: s:018
operator_interface:
  requires:
  - A signal channel and a nuisance channel measured under the same observation pipeline
  - A pool of nuisance-only observations that are statistically independent of the signal of interest
  - A shared normalization or controlled-vocabulary schema enabling cross-pool comparability
  - Sufficient pool size so that the union of nuisance observations covers the nuisance support more completely
    than any single observation
  produces:
  - A background nuisance profile whose coverage exceeds any single nuisance observation
  - A scored signal-to-background ratio or posterior probability for each candidate signal
  - A conservative background estimate robust to nuisance spiking in individual observations
  conflicts_with:
  - When nuisance observations are strongly correlated with the signal (bait-dependent contamination),
    the independence assumption fails
  - When the nuisance pool is too small or too heterogeneous, the background estimate degrades toward
    single-observation quality
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: pooled_nuisance_repository_scoring
  abstract_form: 'Aggregate nuisance-only observations from many independent sources into a shared reference
    pool, then score each candidate signal by its deviation from the pooled nuisance distribution, exploiting
    the invariance of nuisance structure across sources to achieve coverage unattainable from any single
    source.

    '
  before_state: 'A signal detection task where each observation is contaminated by a nuisance component
    whose full support is unknown and only partially observable from any single nuisance-only measurement;
    individual nuisance measurements are noisy, incomplete, and variable in which nuisance elements they
    capture.

    '
  obstacle: 'The nuisance support is a union of many low-probability elements, each detectable only stochastically;
    any single nuisance-only measurement captures only a subset, so the residual nuisance in the signal
    channel after subtracting one nuisance measurement is large and unpredictable, burying true signals
    under incompletely characterized background.

    '
  transformation: '(1) Collect nuisance-only observations from many independent sources into a unified
    repository under a shared annotation schema. (2) For each candidate signal, select or weight nuisance
    observations by condition-matching metadata. (3) Compute a normalized deviation score (e.g., ratio
    of normalized signal intensity to pooled nuisance intensity, or a probabilistic model of the nuisance
    distribution) to discriminate true signals from background.

    '
  invariant_exploited: 'The nuisance component is approximately invariant across independent sources—its
    structural identity (which elements appear) does not depend on the signal being investigated—so pooling
    across sources increases coverage of the nuisance support without introducing signal-dependent bias.

    '
  cost_paid: 'Requires assembling and uniformly processing a large external repository (infrastructure
    cost); condition-matching via metadata annotation may exclude otherwise useful nuisance observations;
    spectral-count-based scoring discards quantitative intensity information available in higher-resolution
    measurements; the pooled background is an approximation that may miss rare or source-specific nuisance
    elements not represented in the repository.

    '
  preconditions:
  - Nuisance observations must be approximately independent of the signal of interest (bait-independence
    or equivalent)
  - A shared measurement or normalization schema must exist so that observations from different sources
    are comparable
  - The nuisance pool must be large enough that the union of nuisance observations provides substantially
    better coverage than any single observation
  - Metadata annotations must be sufficient to select condition-matched nuisance observations
  failure_modes:
  - When nuisance is strongly correlated with the signal (e.g., signal-specific co-purification), the
    independence assumption breaks and the pooled background misclassifies true signals as contaminants
  - When the nuisance pool is too small or too heterogeneous in experimental conditions, the background
    estimate is noisy and scoring performance degrades toward single-observation quality
  - When nuisance elements spike to high abundance in a subset of nuisance observations, the mean-based
    background estimate is inflated, suppressing true signals; a conservative quantile-based fallback
    is needed
  - When the measurement pipeline changes (e.g., new instrument, new protocol), previously pooled nuisance
    observations may no longer be comparable, requiring repository refresh
sources:
- id: PMC-3773500
  title: 'The CRAPome: a contaminant repository for affinity purification–mass spectrometry data'
  url: https://doi.org/10.1038/nmeth.2557
solves:
- P-the-crapome-a-contaminant-repository-for-affinity-purifi
uses:
- unclassified_novel
breaks_obstacle:
- single-data-type-coverage-limitation
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-12
    exec_on: eng-12
    box: BoxD
    port: '19012'
    tok_s: 61.71
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-12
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
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Negative controls in AP-MS experiments are largely bait-independent, so aggregating them across many laboratories into a shared repository (the CRAPome) creates a comprehensive background contaminant profile that far exceeds what any single study's controls can capture, enabling robust statistical scoring of true protein-protein interactions. [s:002]
- **The Trick:** The authors recognized that nonspecific binding to resin, tags, and abundant cellular proteins is reproducible across experiments regardless of which bait is used, then built a centralized database of 360 negative-control experiments processed through a uniform pipeline with controlled vocabularies, allowing users to select condition-matched controls and apply SAINT or Fold Change scoring to discriminate true interactors from contaminants. [s:006] [s:014]
- **Counterfactual:** Without a shared repository, each small-scale AP-MS study must rely on one or a few negative controls that fail to capture the full contaminant set due to undetected experimental variations and low-abundance peptides escaping detection, leaving many true interactors buried under background noise. [s:004]

## 1. What Was the Problem?
Affinity purification coupled with mass spectrometry (AP-MS) is a widely used approach for identifying protein-protein interactions, but a large number of nonspecific interactors—termed "background contaminants"—are co-purified with bait proteins and identified by MS alongside true interactors. [s:003] These contaminants include proteins that interact with the solid-phase support, affinity reagent, or epitope tag, making it challenging to determine which identified polypeptides represent bona fide interactors. [s:002] The standard approach uses one or more negative controls (mock purifications without the bait protein), but most small-scale AP-MS studies do not capture a complete, accurate background protein set because small variations in sample preparation influence protein recovery, and low-abundance peptides may not be reliably detected in a given MS analysis. [s:004] Analyzing one or a few negative control samples generally does not allow comprehensive characterization of background contaminants for a given purification regime. [s:004]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The bottleneck was not the mass spectrometry technology itself but the inability to build a sufficiently comprehensive background contaminant profile from the limited negative controls available in any single study. [s:004] Individual negative control experiments fail to capture all contaminants due to undetected variations at one or more experimental steps, and low-abundance proteins may escape detection entirely in any single run. [s:004] While some contaminants like myosin and its co-purifying proteins are usually present in small amounts across most controls, they can spike to high abundance in some controls or across batches of purifications, making detection of true interactors much more difficult. [s:018] Prior to the CRAPome, lists of contaminating proteins had been reported in individual studies, but there was no central repository for this type of data, nor freely available software tools for their utilization. [s:019] The key insight that unblocked progress was recognizing that negative controls are largely bait-independent—meaning the same contaminant profile applies regardless of which protein is being studied—so pooling controls across many experiments and laboratories dramatically increases coverage. [s:002]

## 3. What Solution Worked
The CRAPome (Contaminant Repository for Affinity Purification) is a web-accessible database storing and annotating negative control AP-MS experiments contributed by the proteomics research community. [s:005] Version 1.0 (March 2013) contained 360 experiments contributed by 12 laboratories, with 343 generated using human cell lines, covering many commonly used AP-MS protocols. [s:006] Raw MS files are converted to mzXML, processed uniformly using X!Tandem and the Trans-Proteomic Pipeline, and annotated with 14 categories of controlled vocabularies describing experimental conditions. [s:006] [s:024] Users can query the database in three workflows: (1) retrieve contaminant profiles for specific proteins, (2) download background lists filtered by experimental conditions, or (3) upload their own data and score interactions using selected CRAPome controls and/or their own controls. [s:007] [s:008] [s:009] The system implements two complementary scoring strategies: SAINT (Significance Analysis of INTeractome), which provides a posterior probability of true interaction via statistical modeling, and a simpler Fold Change calculation comparing bait versus control spectral counts. [s:014]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Uniform data processing:** All 360 contributed experiments were processed through a standardized pipeline—raw files converted to mzXML, searched against RefSeq (human) or SGD (yeast) databases using X!Tandem with fixed parameters (cysteine carbamylation and methionine oxidation as variable modifications), ensuring consistency across laboratories. [s:025]
2. **Quality control filtering:** Experiments with fewer than 10 gene symbols were automatically removed; those with fewer than 50 were inspected in detail; biological replicates were checked for consistency; carry-over issues were flagged. Of 402 submitted experiments, 42 were excluded. [s:027]
3. **Controlled vocabulary annotation:** Each experiment was annotated with 14 categories of CVs (cell line, epitope tag, purification scheme, etc.) enabling users to select controls most similar to their own experimental conditions. [s:011]
4. **Scoring via SAINT or Fold Change:** SAINT models spectral count distributions to compute posterior interaction probabilities; the primary FC score (FC-A) computes the ratio of normalized spectral counts in bait versus average of controls; a secondary conservative score (FC-B) uses the highest 3 normalized spectral counts across controls to handle spiking contaminants. [s:014] [s:038] [s:039]
5. **Validation on test dataset:** Four baits (RAF1, EIF4A2, WASL, MEPCE) with two biological replicates each and six user controls were scored; ROC analysis against iRefIndex showed both SAINT and FC efficiently recapitulated known interactions, with high-scoring interactions (SAINT probability >0.9, FC >4) clearly enriched for previously reported interactions. [s:015] [s:016]
6. **Repository controls substitute for user controls:** When tested without user controls, CRAPome controls selected by CV matching (HEK293, FLAG tag, M2 agarose) performed very similarly to user controls in both SAINT and FC calculations. [s:017]

## 5. Concrete Walkthrough / Core Equation
The primary Fold Change score (FC-A) is defined as: FC_{i,j} = (T_{i,j} + α) / (C_i + α), where T_{i,j} is the normalized spectral count of protein i in purification with bait j, C_i is the average normalized spectral count across n negative controls, and α = β/ave(N_x) prevents division by zero (β = 1 by default). [s:038] Normalized spectral counts are computed as T_{i,j} = SC_{i,j} / N_j where N_j = Σ SC_{i,j} is the total spectral count in that experiment. [s:038] Below is a deterministic verification of this formula with fixed toy values. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy data: one bait purification, three negative controls
# Spectral counts for protein i in bait purification
SC_bait = np.array([50, 30, 20, 10, 90])  # 5 proteins identified
N_bait = SC_bait.sum()  # normalization factor = 200
T_i = SC_bait[0] / N_bait  # normalized count for protein i in bait = 50/200 = 0.25

# Spectral counts for protein i across 3 negative controls
SC_ctrl1 = np.array([5, 10, 15, 20, 50])  # N_ctrl1 = 100
SC_ctrl2 = np.array([8, 12, 20, 10, 50])  # N_ctrl2 = 100
SC_ctrl3 = np.array([3, 7, 20, 20, 50])   # N_ctrl3 = 100

N_ctrls = np.array([SC_ctrl1.sum(), SC_ctrl2.sum(), SC_ctrl3.sum()])
C_i_x = np.array([SC_ctrl1[0]/N_ctrls[0], SC_ctrl2[0]/N_ctrls[1], SC_ctrl3[0]/N_ctrls[2]])
C_i = C_i_x.mean()  # average normalized count across controls

# Compute alpha
beta = 1
ave_Nx = N_ctrls.mean()
alpha = beta / ave_Nx

# FC-A score
FC = (T_i + alpha) / (C_i + alpha)

# Verify: T_i = 0.25, C_i = (0.05+0.08+0.03)/3 = 0.05333..., alpha = 1/100 = 0.01
assert abs(T_i - 0.25) < 1e-10
assert abs(C_i - (0.05 + 0.08 + 0.03)/3) < 1e-10
assert abs(alpha - 0.01) < 1e-10
assert abs(FC - (0.25 + 0.01)/(C_i + 0.01)) < 1e-10
```
[d:toy_check]

## 6. Verification & Where It Breaks
The CRAPome was validated by benchmarking against known interactions from iRefIndex (version 9.0), showing that high-scoring interactions (SAINT probability above 0.9, FC score above 4) are clearly enriched for previously reported interactions. [s:016] Ribosomal proteins (RPL and RPS) were excluded from ROC computation due to uncertain quality of previously reported interactions involving these among the most common contaminating proteins. [s:040] SAINT performs well when using a sufficient number of matching negative controls (ideally at least 3–5 controls) showing high reproducibility, but its performance may degrade if bait sample quality is poor or negative controls are heterogeneous. [s:037] The secondary FC-B score addresses the problem of contaminants that spike to high abundance in some controls—by using the highest 3 normalized spectral counts across controls rather than the average, it provides a more conservative threshold that "dilutes out" these rare contaminants. [s:018] [s:039] The system currently covers only H. sapiens and S. cerevisiae data, and relies solely on spectral counts for quantification, though extension to MS1-based quantification is anticipated as high mass resolution instruments become more common. [s:020] [s:005]
