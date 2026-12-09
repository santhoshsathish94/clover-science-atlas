---
schema_version: '2.1'
id: PMC-7387485
kind: solved_problem
title: 'Federated learning in medicine: facilitating multi-institutional collaborations without sharing
  patient data'
year: 2020
streams:
- ai-solved-science
solved_by: AI+Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 2270ec5a3f2a10daf0b03a9b18ff577538074f42630c74d37a5c0105cad93028
raw_observation:
  what_was_getting_in_the_way: Deep learning medical models need large, diverse datasets to generalize,
    but individual institutions lack sufficient data, and centralizing patient data across institutions
    faces privacy, ownership, and regulatory barriers that prevent collaboration [s:002][s:005].
  what_changed: The authors distributed model training to each data-owning institution and aggregated
    only model weight updates at a central server, never sharing raw patient data, using federated averaging
    where each institution trains locally in parallel and sends updates for aggregation into a consensus
    model [s:006].
  what_moved: Federated learning among 10 institutions reached models within 1% Dice of centralized data
    sharing (0.835 vs 0.840 LOO average), a 2.63% improvement over single-institution models on local
    validation, while serial methods (IIL/CIIL) suffered catastrophic forgetting and unstable learning
    curves [s:016][s:021][s:023][s:024].
one_sentence_insight: Parallel local training with weight aggregation achieves nearly centralized model
  quality without data sharing, because averaging updates mitigates institutional bias at every round.
the_trick: Define each federated round as one parallel training pass across all institutions followed
  by central aggregation, so that no institution's data ever leaves its premises yet the consensus model
  sees the union of all data distributions. Each institution trains locally, sends only weight updates
  to a central server, and receives back a consensus model averaged across all participants, making the
  aggregation step the mechanism that cancels any single institution's bias.
counterfactual: Without FL, serial methods (IIL/CIIL) still suffer catastrophic forgetting where the model
  favors the most recently seen institution's data, producing unstable quality fluctuations and worse
  final models [s:007][s:009][s:024].
enabling_conditions:
- All institutions must use the same model architecture (U-Net CNN topology) so that weight vectors are
  dimensionally compatible for averaging [s:042].
- Each institution must hold a local held-out validation set so that global model quality can be assessed
  without sharing raw data [s:039].
- Institutions must be able to perform local training passes independently and communicate weight updates
  to a central aggregation server [s:006].
problem_structure:
  objects: A shared deep learning model (U-Net CNN) whose parameters are weight vectors; N institutional
    datasets, each consisting of patient scans with labels, sharded across institutions with unequal sample
    counts; a central aggregation server that receives and combines weight updates.
  unknown: The consensus model parameters that maximize generalization performance (Dice coefficient)
    across all institutional distributions without any institution disclosing its raw patient data.
  constraints: No raw patient data may leave its originating institution (privacy, GDPR, HIPAA, ownership).
    Each institution can only train on its own local data. Weight updates must be compatible in dimensionality
    across all institutions. The aggregation function must be deterministic and computable at a central
    server.
  objective: Maximize the leave-one-out (LOO) average Dice coefficient of the consensus model across all
    institutional test sets, approaching the performance achievable by centralized data sharing (CDS).
  regime: Multi-institutional setting with 10 heterogeneous sites contributing unequal sample counts (4
    to 88 patients each), evaluated on brain MRI segmentation (BraTS 2017, 210 training scans), with external
    validation on two unseen datasets (WashU, MDACC).
  invariants: The total number of training samples across all institutions is conserved (union of all
    institutional data equals CDS data). The model architecture and parameter dimensionality remain fixed
    across all rounds and institutions. Each federated round processes exactly one epoch of local training
    per institution before aggregation.
failed_attempts:
- approach: Collaborative Data Sharing (CDS) — pooling all patient data at a central location for joint
    training
  operator_class: prior_heuristic
  failure_class: missing_observable
  why_it_failed: CDS requires all patient data to be physically pooled at a central location, which does
    not scale to large or international collaborations due to privacy regulations (GDPR, HIPAA), technical
    infrastructure gaps, and data ownership concerns that make the raw data unobservable to the central
    trainer [s:005].
  span: s:005
- approach: Institutional Incremental Learning (IIL) — institutions train serially and pass the model
    to the next
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: IIL suffers catastrophic forgetting where the model heavily favors the data it most recently
    saw, causing quality to fluctuate wildly during training and producing unstable, institution-biased
    final models [s:007][s:009].
  span: s:007
- approach: Cyclic IIL (CIIL) — cycling repeatedly through institutions with limited epochs per pass
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: CIIL mitigates but does not eliminate catastrophic forgetting, still exhibiting quasi-periodic
    quality oscillations and providing no mechanism for global validation during training, with the last
    institution's bias remaining unmitigated [s:009][s:027][s:028].
  span: s:009
operator_interface:
  requires:
  - A model parameterization whose weight vectors from different partitions can be meaningfully averaged
    (shared architecture, compatible parameter space)
  - Each partition holds a non-trivial local dataset sufficient for meaningful local gradient computation
  - A central aggregation server reachable by all partitions for weight exchange (but not raw data)
  produces:
  - A consensus model whose quality approximates centralized training on the union of all partition datasets,
    without any raw data leaving its source partition
  - '{''Per-round stability'': ''each aggregation step averages out partition-specific bias, preventing
    any single partition from dominating the model''}'
  conflicts_with:
  - Partitions with extremely high heterogeneity in data distribution where weight averaging produces
    destructive interference rather than useful consensus
  - Scenarios where model parameters themselves are sensitive (parameter leakage attacks) and encryption
    or differential privacy is insufficient
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'The global training dataset is partitioned across N independent sites
    by data ownership; each site trains locally on its shard, and a central server aggregates weight updates
    into a consensus model each round, creating a two-level hierarchy (local optimization → global aggregation).

    '
  abstract_form: 'Partition a global optimization problem across N data-owning sites, solve locally in
    parallel on each site''s private data, then aggregate local parameter updates at a central server
    into a consensus solution—iterating until convergence—so that the consensus approximates the quality
    of solving on the union of all data without any raw data leaving its source site.

    '
  before_state: 'N independent sites each hold a private local dataset drawn from a shared but institutionally
    heterogeneous distribution; a single-site model overfits to its local distribution and generalizes
    poorly to others; a central server that could pool all data is blocked by privacy, ownership, or regulatory
    constraints.

    '
  obstacle: 'The global objective (minimize loss over the union of all N datasets) cannot be directly
    optimized because the datasets are non-transferable—each site''s data is legally or technically siloed,
    preventing the construction of a single pooled training set.

    '
  transformation: 'Each round: (1) distribute current consensus parameters to all N sites; (2) each site
    performs local training on its private data, producing a local weight update; (3) the central server
    aggregates all local updates (e.g., weighted average by sample count) into a new consensus model;
    (4) redistribute. Repeat until convergence. Parallelism eliminates serial bias; per-round aggregation
    prevents any single site''s distribution from dominating.

    '
  invariant_exploited: 'The arithmetic mean of locally-computed parameter vectors is a consistent estimator
    of the globally-optimal parameters when local losses are convex or approximately convex around the
    consensus point—averaging cancels site-specific bias at every round, exploiting the linearity of the
    aggregation operator to approximate the union-distribution optimum without ever materializing the
    union dataset.

    '
  cost_paid: 'Convergence requires approximately 2.26× more epochs than centralized training on pooled
    data; the consensus model achieves ~99% of centralized quality (0.835 vs 0.840 Dice) but never fully
    matches it because weight averaging is less efficient than joint gradient computation on shuffled
    pooled data; communication bandwidth scales with model size × number of rounds.

    '
  preconditions:
  - All sites share a compatible model architecture so that local weight vectors are element-wise aggregable
  - Each site holds enough local data to produce a non-degenerate local update (not a single-sample shard)
  - The local loss landscape is sufficiently smooth around the consensus point that averaging local optima
    remains in a useful basin
  - A central aggregation point exists that can receive and redistribute weight vectors (but need not
    access raw data)
  failure_modes:
  - Extreme non-IID data distributions across sites cause weight averaging to produce destructive interference,
    degrading the consensus model below any single-site model
  - Model parameters can leak information about training data, enabling membership inference or reconstruction
    attacks despite raw data never being shared
  - Malicious participants can submit adversarial weight updates (model poisoning) that corrupt the consensus
  - Sites with very small datasets contribute noisy updates that dilute the consensus when weighted equally;
    sample-count weighting mitigates but does not eliminate this
sources:
- id: PMC-7387485
  title: 'Federated learning in medicine: facilitating multi-institutional collaborations without sharing
    patient data'
  url: https://doi.org/10.1038/s41598-020-69250-1
solves:
- P-federated-learning-in-medicine-facilitating-multi-instit
uses:
- federated-encrypted-parameter-aggregation
breaks_obstacle:
- data-privacy-barrier-to-collaborative-training
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 0092e4045e2e
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 58.29
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-01
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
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

- **What Was Getting In The Way:** Deep learning medical models need large, diverse datasets to generalize, but individual institutions lack sufficient data, and centralizing patient data across institutions faces privacy, ownership, and regulatory barriers that prevent collaboration [s:002][s:005].
- **What Changed:** The authors distributed model training to each data-owning institution and aggregated only model weight updates at a central server, never sharing raw patient data, using federated averaging where each institution trains locally in parallel and sends updates for aggregation into a consensus model [s:006].
- **What Moved:** Federated learning among 10 institutions reached models within 1% Dice of centralized data sharing (0.835 vs 0.840 LOO average), a 2.63% improvement over single-institution models on local validation, while serial methods (IIL/CIIL) suffered catastrophic forgetting and unstable learning curves [s:016][s:021][s:023][s:024].
- **One-Sentence Insight:** Parallel local training with weight aggregation achieves nearly centralized model quality without data sharing, because averaging updates mitigates institutional bias at every round [s:028].
- **The Trick:** Define each federated round as one parallel training pass across all institutions followed by central aggregation, so that no institution's data ever leaves its premises yet the consensus model sees the union of all data distributions [s:006].
- **Counterfactual:** Without FL, serial methods (IIL/CIIL) still suffer catastrophic forgetting where the model favors the most recently seen institution's data, producing unstable quality fluctuations and worse final models [s:007][s:009][s:024].

## 1. What Was the Problem?

Deep learning models in medicine require very large and diverse datasets to train effectively and generalize across populations [s:002][s:003]. Individual institutions rarely possess enough data, and models trained on single-institution data overfit to institutional biases such as scanner artifacts and demographic differences, performing poorly on data from other institutions [s:003][s:014]. The natural fix—multi-institutional collaboration—runs into privacy, technical, and data ownership barriers when patient data must be centrally shared [s:005]. The core problem is therefore: how can multiple institutions collaboratively train a high-quality medical deep learning model without any institution sharing its raw patient data with others or with a central server? [s:002][s:005]. The authors framed this as a data-private collaborative learning challenge and evaluated it on brain tumor segmentation using the BraTS 2017 dataset sharded across 10 institutions matching real-world contributing sites [s:010][s:035].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The dominant paradigm—collaborative data sharing (CDS)—requires all patient data to be pooled at a central location, which does not scale to large or international collaborations due to privacy regulations (GDPR, HIPAA), technical infrastructure, and data ownership concerns [s:005]. Two data-private alternatives existed before this work: Institutional Incremental Learning (IIL) and Cyclic IIL (CIIL), where institutions train serially and pass the model to the next [s:007]. Both serial methods suffer catastrophic forgetting: the model heavily favors the data it most recently saw, causing quality to fluctuate wildly during training [s:007][s:009]. CIIL mitigates this by cycling repeatedly with limited epochs per institution, but still exhibits quasi-periodic quality oscillations and provides no mechanism for global validation during training [s:009][s:027]. Furthermore, serial methods inherently bias toward institutions that train later in the cycle, with no mitigation for the last institution's bias [s:028]. The bottleneck was thus a method that could aggregate institutional knowledge without serial bias, forgetting, or data sharing.

## 3. What Solution Worked

Federated learning (FL) solved the problem by having all institutions train the model in parallel on their own data, then sending only model weight updates to a central aggregation server that computes a consensus model [s:006]. Each federated round consists of parallel local training, update aggregation, and distribution of new parameters back to all institutions [s:006]. The authors evaluated FL against CDS, IIL, CIIL, and single-institution baselines on BraTS 2017 data from 10 institutions, using a U-Net CNN topology [s:042]. FL achieved a LOO average Dice of 0.835 ± 0.006 compared to CDS at 0.840 ± 0.006, while single-institution models averaged only 0.732 ± 0.054 [s:017]. FL also showed the most stable learning curves among data-private methods, converging relatively quickly to CDS-level performance [s:023][s:024]. The key advantage is that FL aggregates at the end of each round, mitigating institutional bias that plagues serial methods [s:028].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Data sharding to match real institutions:** The BraTS 2017 training data (210 patient scans) was sharded across 10 institutions matching the real-world contributing sites, with patient counts ranging from 4 to 88 per institution [s:035].
2. **Parallel local training:** Each institution trains the U-Net model on its own data locally, never sharing raw patient images or labels with any other institution or central server [s:006].
3. **Weight aggregation per round:** After each federated round, institutions send their model weight updates to a central server that aggregates them into a consensus model, which is then redistributed to all institutions [s:006].
4. **Local validation for model selection:** Each institution validates the received consensus model on its own held-out local validation set, and these local validation scores are sent to the server, enabling global validation without sharing raw data [s:039].
5. **Bias mitigation through parallelism:** Because all institutions contribute updates simultaneously each round, no single institution's bias dominates—the aggregation averages out institutional-specific patterns, unlike serial IIL/CIIL where the last institution's bias is unmitigated [s:028].
6. **Convergence to CDS quality:** FL required on average 2.26× as many epochs as CDS to converge (with a stopping criterion of 10 epochs without improvement), but both approaches eventually reached the same performance level [s:023].
7. **Collaborative cross-validation:** To reduce validation bias, each institution's data was partitioned into ~5 folds, and experiments ran 5 times with different fold assignments, ensuring robust evaluation [s:037].

## 5. Concrete Walkthrough / Core Equation

The core operation in federated averaging is the weighted aggregation of model parameters from multiple institutions. Each institution computes a local update, and the central server forms a consensus by averaging these updates weighted by each institution's data contribution [s:006]. Below is a deterministic toy check verifying that federated averaging of two institutions' weight vectors produces the correct weighted mean, matching the aggregation formula used in FL [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Two institutions with different local weight vectors (3 parameters each)
w1 = np.array([0.9, 0.3, 0.7])  # Institution 1 weights
w2 = np.array([0.5, 0.8, 0.2])  # Institution 2 weights

# Data contributions (number of samples per institution)
n1, n2 = 88, 22  # matching BraTS institution sizes from [s:035]

# Federated averaging: weighted mean of local weights
w_fed = (n1 * w1 + n2 * w2) / (n1 + n2)

# Verify: weighted average equals manual computation
expected = (88 * np.array([0.9, 0.3, 0.7]) + 22 * np.array([0.5, 0.8, 0.2])) / 110
assert np.allclose(w_fed, expected), "Federated averaging mismatch"

# Verify: result is closer to the larger institution's weights
assert abs(w_fed[0] - 0.9) < abs(w_fed[0] - 0.5), "Should favor larger institution"

# Verify: simple average (equal weights) differs from weighted average
w_unweighted = (w1 + w2) / 2.0
assert not np.allclose(w_fed, w_unweighted), "Weighted != unweighted average"

print(f"Federated weights: {w_fed}")
print(f"Unweighted average: {w_unweighted}")
```

## 6. Verification & Where It Breaks

**Verification:** FL was validated on BraTS 2017 brain MRI data across 10 institutions using collaborative cross-validation with 5-fold partitions [s:037]. Generalization was tested on two external datasets (WashU: 18 patients, MDACC: 29 patients) not in the training federation [s:033][s:038]. FL achieved within 1% Dice of CDS on all test sets and LOO evaluations [s:021]. Learning curves showed FL converging to CDS-level performance, though requiring 2.26× more epochs [s:023].

**Where it breaks:** FL still underperforms CDS by a small margin (0.835 vs 0.840 LOO Dice) because averaging institution-specific updates is less efficient than shuffling all data together [s:023]. Privacy risks persist—model parameters can encode information about training data that attackers may extract, and malicious participants can tamper with training [s:032]. The synchronization rate (1 epoch per federated round) may be insufficient for domains with higher variance across institutions, such as electronic health records or genomics [s:031]. Additionally, CDS models themselves still scored 11% and 5% lower Dice on data from institutions outside the federation, indicating that even centralized training on 10 institutions lacks sufficient diversity for universal generalization [s:029].
