---
schema_version: '2.1'
id: PMC-8382232
kind: solved_problem
title: Dermatologist-level classification of skin cancer with deep neural networks
year: 2017
streams:
- medicine
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: cac98f9cc0aac3b9686666c8027075f30b7cfa961af3d2499363b1caba71b7fa
one_sentence_insight: A deep CNN trained on 757 fine-grained skin-disease classes
  via a recursive taxonomy-partitioning algorithm matches board-certified dermatologists
  on three critical cancer classification tasks.
the_trick: The authors partition a 2,032-disease taxonomy into 757 fine-grained training
  classes using a recursive algorithm with a maxClassSize hyperparameter of 1,000,
  ensuring each training class has enough data while keeping clinically similar diseases
  grouped. At inference, coarse-class probabilities are recovered by summing descendant
  training-class probabilities according to the taxonomy tree, so the network learns
  rich fine-grained features but predicts at any granularity. This two-level design
  lets the CNN leverage far more discriminative signal than direct coarse-class training.
counterfactual: Without the fine-grained partitioning, a CNN trained directly on three
  or nine coarse classes achieves inferior accuracy (69.4 ± 0.8% vs. 72.1 ± 0.9% on
  three-way classification), because coarse labels waste the discriminative structure
  available in the taxonomy. The network cannot learn the nuanced inter-class boundaries
  that fine-grained supervision provides.
enabling_conditions:
- Large-scale dataset of 129,450 clinical images spanning 2,032 diseases organized
  in a tree-structured taxonomy by dermatologists
- Transfer learning from a CNN pretrained on 1.28 million ImageNet images (GoogLeNet
  Inception v3)
- Recursive disease-partitioning algorithm with maxClassSize hyperparameter to balance
  class granularity and data sufficiency
- Taxonomy summation rule to recover coarse inference-class probabilities from fine-grained
  training-class outputs
- Biopsy-proven independent test sets from three repositories with no overlap to training
  data
problem_structure:
  objects: A tree-structured taxonomy of 2,032 diseases with three root nodes (benign,
    malignant, non-neoplastic), a set of 129,450 clinical images (photographic and
    dermoscopic), and a deep convolutional neural network mapping raw pixels to a
    probability distribution over disease classes.
  unknown: A mapping from raw skin-lesion images to correct diagnostic class probabilities
    at multiple taxonomy levels, such that sensitivity-specificity performance matches
    or exceeds board-certified dermatologists on biopsy-proven test sets.
  constraints: Training classes must each contain sufficient images (maxClassSize
    = 1,000) to avoid data starvation; inference classes are recovered by summing
    descendant training-class probabilities; the network must handle photographic
    variability in zoom, angle, and lighting; test sets must have no overlap with
    training data.
  objective: Maximize sensitivity-specificity AUC on three binary classification tasks
    (keratinocyte carcinoma vs. benign, melanoma vs. benign nevus in standard and
    dermoscopic images) relative to dermatologist performance.
  regime: Large-sample regime with 129,450 training images across 757 fine-grained
    classes, evaluated on thousands of biopsy-proven test images; fine-grained supervision
    regime where taxonomy depth provides discriminative signal beyond coarse labels.
  invariants: The taxonomy tree structure is fixed and shared between training and
    inference; training-class probabilities sum to 1.0; inference-class probabilities
    are deterministic sums of descendant training-class probabilities; the network
    architecture and preprocessing pipeline are identical for photographic and dermoscopic
    inputs.
failed_attempts:
- approach: Hand-crafted feature extraction with lesion segmentation and domain-specific
    visual features fed to classical classifiers
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior systems relied on extensive preprocessing, lesion segmentation,
    and extraction of hand-crafted visual features, which limited robustness and could
    not handle the photographic variability in zoom, angle, and lighting inherent
    in real-world clinical images.
  span: s:004
- approach: CNNs trained on small datasets focused on standardized dermoscopy or histological
    images
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Previous datasets were two orders of magnitude smaller than 129,450
    images and focused on highly standardized imaging modalities, so models lacked
    the generalization capability needed for the photographic variability of real-world
    clinical skin-lesion images.
  span: s:002
- approach: CNN trained directly on coarse diagnostic categories without fine-grained
    taxonomy partitioning
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Training directly on three or nine coarse classes yields inferior
    accuracy (69.4 ± 0.8% vs. 72.1 ± 0.9% on three-way classification) because coarse
    labels discard the discriminative structure available in fine-grained disease
    subtypes within the taxonomy.
  span: s:008
operator_interface:
  requires:
  - A hierarchical taxonomy (tree-structured DAG) over the target label space with
    known parent-child relationships
  - A large-scale dataset whose per-class sample counts are highly imbalanced across
    the taxonomy
  - A pretrained deep network backbone whose learned feature hierarchy transfers to
    the target domain
  - A tunable maxClassSize hyperparameter bounding the maximum training-class cardinality
  produces:
  - A probability distribution over fine-grained training classes that can be losslessly
    aggregated to any coarser inference class via taxonomy-tree summation
  - A single end-to-end trainable model operating on raw pixels without hand-crafted
    feature extraction
  conflicts_with:
  - Taxonomy trees where descendant classes are not mutually exclusive (probabilities
    would double-count)
  - Domains where the pretrained backbone's feature hierarchy is orthogonal to the
    target domain's discriminative features
  - Tasks requiring contextual or multi-modal information beyond the single-image
    input
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Recursively partition a large, hierarchically structured label space
    into fine-grained training classes of bounded cardinality, train a single classifier
    end-to-end on the fine-grained partition, then recover coarse-grained predictions
    by summing descendant-class probabilities along the hierarchy tree.

    '
  before_state: 'A large label space organized as a tree with highly imbalanced per-class
    sample counts; a classifier must predict at multiple granularity levels (both
    fine and coarse) from raw inputs, but training directly on coarse classes yields
    insufficient discriminative resolution, while training on fine classes yields
    too few samples per class.

    '
  obstacle: 'The granularity of the training label space creates a bias-variance tradeoff:
    coarse classes aggregate too many heterogeneous sub-classes (data bias, poor discriminability),
    while maximally fine classes have too few samples for reliable learning (high
    variance). No single fixed granularity simultaneously satisfies both constraints.

    '
  transformation: 'Apply a recursive partitioning algorithm over the taxonomy tree:
    starting from the root, descend and create a training class at each node whose
    descendant sample count falls below a threshold maxClassSize, yielding 757 fine-grained
    training classes from 2,032 diseases. Train a single network end-to-end on these
    fine-grained classes. At inference, recover any coarser inference-class probability
    by summing the probabilities of all descendant training classes in the taxonomy
    tree (P(u) = Σ P(c) for all descendant training leaves c of u).

    '
  invariant_exploited: 'The additive probability identity over a partition tree: if
    the training classes form a disjoint partition of the inference-class label set,
    then the probability of any ancestor node equals the sum of probabilities of its
    descendant training leaves, preserving total probability mass (Σ P(all leaves)
    = 1).

    '
  cost_paid: 'Requires a carefully curated taxonomy tree with clinically meaningful
    parent-child relationships; introduces a hyperparameter (maxClassSize) whose tuning
    affects the granularity-resolution tradeoff; the fine-grained partition increases
    the output dimensionality of the classifier head (757 classes vs. 3–9 coarse classes),
    slightly increasing inference cost.

    '
  preconditions:
  - The label space admits a tree-structured taxonomy with mutually exclusive descendant
    classes at each level
  - Sufficient total training data exists so that even the finest partitioned classes
    have adequate sample counts
  - A pretrained backbone exists whose learned features transfer to the target domain
    (transfer learning prerequisite)
  - The maxClassSize threshold is chosen to balance per-class sample sufficiency against
    within-class heterogeneity
  failure_modes:
  - If the taxonomy tree is poorly constructed (e.g., clinically dissimilar diseases
    grouped as siblings), the descendant-probability summation aggregates semantically
    incoherent classes, degrading coarse-class accuracy
  - If descendant classes are not mutually exclusive (overlapping labels), probability
    mass is double-counted during aggregation, violating the additive identity
  - If maxClassSize is set too low, training classes become too fine-grained with
    insufficient samples per class, leading to overfitting; if set too high, classes
    become too coarse and the partitioning degenerates to direct coarse-class training
  - If the pretrained backbone's feature space is misaligned with the target domain,
    fine-grained partitioning cannot compensate for fundamental representational mismatch
sources:
- id: PMC-8382232
  title: Dermatologist-level classification of skin cancer with deep neural networks
  url: https://doi.org/10.1038/nature21056
solves:
- P-dermatologist-level-classification-of-skin-cancer-with-d
uses:
- transfer-learning-from-large-pretrained-backbone
- recursive-taxonomy-partitioning
- descendant-probability-aggregation
breaks_obstacle:
- insufficient-training-data-for-coarse-classes
- photographic-variability-in-clinical-images
- hand-crafted-feature-extraction-bottleneck
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-14
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 56.92
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-06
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
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single deep convolutional neural network, trained end-to-end on 129,450 clinical images spanning 2,032 diseases via a tree-structured taxonomy and a recursive disease-partitioning algorithm, matches the performance of at least 21 board-certified dermatologists on three critical skin-cancer classification tasks [s:002][s:012].
- **The Trick:** Instead of training the CNN on coarse diagnostic categories directly, the authors partition a 2,032-disease taxonomy into 757 fine-grained training classes using a recursive algorithm with a `maxClassSize` hyperparameter, then recover coarse inference-class probabilities by summing descendant training-class probabilities according to the taxonomy tree [s:007][s:017][s:020].
- **Counterfactual:** Without the fine-grained partitioning algorithm, a CNN trained directly on three or nine coarse classes achieves inferior accuracy (e.g., 69.4 ± 0.8% vs. 72.1 ± 0.9% on three-way classification), demonstrating that leveraging fine-grained taxonomy structure is essential for matching dermatologist-level performance [s:008][s:035].

## 1. What Was the Problem?
Skin cancer is the most common human malignancy, with 5.4 million new U.S. cases annually; melanomas account for approximately 75% of skin-cancer deaths and over 10,000 U.S. deaths per year [s:003]. Early detection is critical—five-year melanoma survival drops from over 99% at earliest stages to about 14% at latest stages [s:003]. The diagnostic bottleneck is that visual classification of skin lesions is inherently difficult due to fine-grained variability in lesion appearance, photographic variability in zoom/angle/lighting, and the challenge of distinguishing malignant from benign lesions that share many visual features [s:002][s:004][s:009]. The goal is to build an automated system that can classify skin lesions from raw photographic or dermoscopic images at a level matching board-certified dermatologists, on biopsy-proven test sets for medically critical binary tasks: keratinocyte carcinoma vs. benign seborrheic keratosis, and malignant melanoma vs. benign nevus [s:002][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Previous dermatological computer-aided classification systems lacked the generalization capability of medical practitioners because they suffered from insufficient training data and focused on standardized tasks like dermoscopy or histological image classification, which yield highly standardized images [s:004]. Photographic images (e.g., smartphone images) exhibit variability in zoom, angle, and lighting, making classification substantially more challenging than dermoscopic or histological images [s:004]. Many prior techniques required extensive preprocessing, lesion segmentation, and extraction of domain-specific hand-crafted visual features before classification, limiting their robustness [s:004]. The dataset sizes were also a bottleneck—previous datasets were two orders of magnitude smaller than the 129,450-image dataset used here [s:002]. Without sufficient data and a data-driven end-to-end approach, prior systems could not handle the photographic variability inherent in real-world clinical images [s:004].

## 3. What Solution Worked
The solution uses a GoogleNet Inception v3 CNN architecture pretrained on approximately 1.28 million ImageNet images (1,000 object categories), then fine-tuned via transfer learning on a dataset of 129,450 clinical images covering 2,032 diseases organized in a tree-structured taxonomy [s:006][s:018]. A novel disease-partitioning algorithm recursively splits the taxonomy into 757 fine-grained training classes (with `maxClassSize = 1,000`), balancing between overly fine-grained classes (insufficient data) and overly coarse classes (data bias) [s:017][s:033]. At inference, the CNN outputs a probability distribution over the 757 training classes; probabilities for coarser inference classes (e.g., "melanoma") are recovered by summing the probabilities of all descendant training classes in the taxonomy tree [s:007][s:020]. The system requires no hand-crafted features and is trained end-to-end directly from raw pixels and disease labels, using a single network for both photographic and dermoscopic images [s:004][s:012].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Build a tree-structured taxonomy** of 2,032 diseases organized by dermatologists using a bottom-up procedure based on clinical and visual similarity, with three root nodes (benign, malignant, non-neoplastic) [s:014].
2. **Partition diseases into 757 fine-grained training classes** using a recursive algorithm: starting from the root, recursively descend the taxonomy and create a training class when the number of images in a node's descendants falls below `maxClassSize` (1,000), ensuring clinically and visually similar diseases are grouped together [s:017][s:032][s:033].
3. **Pretrain on ImageNet** (1.28 million images, 1,000 categories) to 93.33% top-five accuracy, then remove the final classification layer and fine-tune all layers on the skin-lesion dataset using transfer learning [s:018].
4. **Train with backpropagation** using RMSProp (decay 0.9, momentum 0.9, epsilon 0.1), global learning rate 0.001 with decay factor 16 every 30 epochs, and data augmentation by a factor of 720 (random rotation 0°–359°, largest upright inscribed rectangle crop, random vertical flip) [s:019].
5. **At inference**, the CNN outputs a probability distribution over 757 training classes; to recover the probability of any inference class, sum the probabilities of its descendant training classes according to the taxonomy structure [s:020][s:026].
6. **Validate on biopsy-proven test sets** from independent repositories (Stanford Hospital, Edinburgh Dermofit Library, ISIC Archive) with no overlap to training/validation data, comparing sensitivity and specificity against at least 21 board-certified dermatologists on three tasks: keratinocyte carcinoma, melanoma (standard images), and melanoma (dermoscopy) [s:010][s:015][s:016].

## 5. Concrete Walkthrough / Core Equation
The core equation for recovering inference-class probabilities from training-class probabilities is the taxonomy summation rule: for any node *u* in the taxonomy tree, P(u) = Σ P(c) for all children c of u, which by recursive extension means P(u) equals the sum of probabilities of all descendant training nodes [s:020][s:026]. For example, if the "benign" inference class has descendant training classes with probabilities 0.1, 0.05, 0.05, 0.3, 0.02, 0.03, and 0.05, then P(benign) = 0.6 [s:026]. Below is a toy verification of this identity using a small taxonomy tree:

```python
# [d:toy_check]
import numpy as np

# Toy taxonomy: root -> benign (3 training leaves), malignant (2 training leaves)
# Training class probabilities output by CNN (sum to 1.0)
train_probs = {
    "nevus": 0.10,
    "seborrheic_keratosis": 0.05,
    "benign_dermal": 0.05,
    "melanoma": 0.30,
    "squamous_cell_carcinoma": 0.50,
}

# Inference class = sum of descendant training classes
P_benign = train_probs["nevus"] + train_probs["seborrheic_keratosis"] + train_probs["benign_dermal"]
P_malignant = train_probs["melanoma"] + train_probs["squamous_cell_carcinoma"]

# Verify: probabilities sum to 1.0 and match expected values
assert abs(P_benign - 0.20) < 1e-9, f"P_benign = {P_benign}"
assert abs(P_malignant - 0.80) < 1e-9, f"P_malignant = {P_malignant}"
assert abs(P_benign + P_malignant - 1.0) < 1e-9, "Total probability must be 1"

# Verify the paper's exact example: Pbenign = 0.6
paper_example = {"a": 0.1, "b": 0.05, "c": 0.05, "d": 0.3, "e": 0.02, "f": 0.03, "g": 0.05}
assert abs(sum(paper_example.values()) - 0.6) < 1e-9, "Paper example Pbenign=0.6"
```
[d:toy_check]

## 6. Verification & Where It Breaks
The CNN was validated on biopsy-proven test sets from three independent repositories with no overlap to training data, ensuring rigorous evaluation [s:015]. On the full test sets (707 epidermal, 225 melanocytic, 1,010 melanocytic dermoscopy images), the CNN's sensitivity-specificity AUC exceeded 91% across all three tasks, and it outperformed the average of at least 21 board-certified dermatologists [s:010][s:042]. Nine-fold cross-validation on 127,463 dermatologist-labeled images confirmed the partitioning algorithm's effectiveness: the CNN-PA achieved 72.1 ± 0.9% on three-way and 55.4 ± 1.7% on nine-way classification, outperforming both a CNN trained directly on coarse classes and two dermatologists [s:008][s:035][s:036]. However, the validation set labels were assigned by dermatologists, not necessarily confirmed by biopsy, making the cross-validation metric less rigorous than the biopsy-proven test [s:008][s:036]. The authors acknowledge that further research is necessary to evaluate performance in real-world clinical settings across the full distribution and spectrum of lesions encountered in typical practice [s:012]. Additionally, a dermatologist's clinical impression incorporates contextual factors beyond visual inspection of a lesion in isolation, which the CNN does not capture [s:012]. Both the CNN and dermatologists notably confuse benign and malignant melanocytic lesions with each other, and malignant dermal tumours are difficult to classify for both, appearing as cutaneous nodules under the skin [s:021][s:028].
