---
schema_version: '2.1'
id: ARXIV-2410.12771
kind: solved_problem
title: The Open Materials 2024 (OMat24) inorganic materials dataset and models
year: 2026
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 2d013eeeddda290a3bc3c41372798b3fb111721b1c2417ae08d17943345d8223
one_sentence_insight: Training machine-learning interatomic potentials on 118 million
  far-from-equilibrium DFT structures eliminates the systematic softening bias that
  degrades predictions for defects, surfaces, and thermal transport.
the_trick: Deliberately sample far-from-equilibrium atomic configurations using three
  complementary strategies—Boltzmann-rattled structures, ab initio molecular dynamics
  trajectories, and rattled relaxations—across most of the periodic table, so the
  training distribution covers the full potential energy surface rather than clustering
  around relaxed minima. This broad coverage corrects the compressed label distributions
  that cause models to underpredict energies, forces, and phonon frequencies at all
  derivative orders.
counterfactual: Without non-equilibrium diversity, models trained only on relaxation
  trajectories exhibit systematic underprediction of energies, forces, and phonon
  frequencies at zeroth, first, and second derivative orders, degrading predictions
  for defects, surfaces, and thermal transport. The softening bias propagates through
  all orders, making models unreliable for any configuration far from equilibrium.
enabling_conditions:
- Massive scale of 118 million single-point DFT calculations spanning diverse chemistries
  across most of the periodic table
- Three complementary non-equilibrium sampling strategies (Boltzmann-rattled, AIMD,
  rattled relaxations) producing notably wider force and stress distributions
- DFT labeling with PBE and PBE+U functionals aligned with Materials Project convergence
  criteria
- Pretraining on diverse OMat24 followed by fine-tuning on MPtrj/sAlex to align DFT
  settings
- EquiformerV2 and eSEN architectures capable of learning from the broad potential
  energy surface
problem_structure:
  objects: Atomic configurations (positions, lattice vectors, species) mapped to DFT-computed
    energy, forces, and cell stress tensors; machine-learning interatomic potentials
    parameterized as equivariant neural networks operating on graph representations
    of crystal structures.
  unknown: A mapping from atomic configuration to potential energy surface (energy,
    forces, stress) that generalizes across the full range of atomic displacements,
    not just near-equilibrium geometries.
  constraints: Training data must cover the full potential energy surface including
    far-from-equilibrium configurations; DFT labels use PBE/PBE+U functionals with
    specific convergence criteria; magnetic ordering initialized as ferromagnetic;
    only periodic bulk structures included (no defects, surfaces, or lower-dimensional
    structures).
  objective: Minimize systematic softening bias across zeroth-order (energy), first-order
    (force slope), and second-order (phonon frequency) derivative orders while maximizing
    stability prediction accuracy (F1 score, energy-above-hull MAE) on Matbench Discovery.
  regime: Large-scale regime with 118 million training structures spanning most of
    the periodic table; evaluation on high-energy non-equilibrium states (WBM dataset)
    and phonon calculations (MDR dataset); Matbench Discovery leaderboard for stability
    prediction.
  invariants: Crystal symmetry and periodicity of bulk structures; conservation of
    energy and forces under atomic displacement; consistency of DFT functional settings
    (PBE/PBE+U) across the dataset; equivariance of model architecture under rotation
    and translation.
failed_attempts:
- approach: Training MLIPs on Materials Project Trajectory (MPtrj) dataset alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: MPtrj is built from relaxed or near-equilibrium structures, so its
    label distributions for energy, forces, and stress are compressed toward low-energy
    basins, causing models to systematically underpredict the magnitude of forces
    and energies when atoms are displaced far from minima.
  span: s:009
- approach: Training MLIPs on Alexandria dataset alone
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Alexandria contains predominantly near-equilibrium structures, limiting
    the compositional and local-environment diversity that models could learn, and
    causing poor extrapolation to configurations far from equilibrium.
  span: s:004
- approach: Training MLIPs on smaller open datasets (Materials Project, OQMD, AFLOW)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior open datasets were orders of magnitude smaller in single-point
    calculation count, limiting the compositional and local-environment diversity
    that models could learn, and models could not generalize to defect, surface, and
    interface environments that matter most for practical materials design.
  span: s:006
- approach: Fine-tuning pretrained models on relaxation-only data (MPtrj) without
    OMat24 pretraining
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Fine-tuning on relaxation-only data reintroduces some second-order
    softening, as seen in the eSEN OAM model's phonon regression, because the relaxation
    trajectories do not cover the full potential energy surface.
  span: s:035
operator_interface:
  requires:
  - A broad-composition input structure set spanning most of the periodic table
  - A differentiable equivariant model architecture capable of learning scalar and
    tensor interatomic interactions
  - A ground-truth labeling oracle (e.g., first-principles energy/force/stress computation)
  - A secondary fine-tuning dataset aligned to the target DFT functional setting
  produces:
  - A calibrated interatomic potential with near-zero softening across zeroth-, first-,
    and second-order derivative parity plots
  - State-of-the-art stability-prediction F1 and energy-above-hull MAE on held-out
    benchmarks
  - A training distribution covering the full potential energy surface rather than
    a narrow equilibrium basin
  conflicts_with:
  - Strongly correlated electron systems (d/f-orbital magnetism) where the underlying
    labeling functional (PBE/PBE+U) itself carries large systematic errors
  - Lower-dimensional or defect-containing structures absent from the bulk-only training
    distribution
  - Fine-tuning stages that revert to near-equilibrium-only data, reintroducing second-order
    softening
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: distribution_broadening_for_bias_elimination
  abstract_form: 'Deliberately expanding a training distribution to include far-from-equilibrium
    samples across a broad input domain eliminates a systematic underprediction bias
    that arises when a learned function is calibrated only on a narrow, low-energy
    submanifold.

    '
  before_state: 'A learned function (regressor) calibrated on a narrow distribution
    concentrated near equilibrium minima, producing systematically compressed predictions
    (slope < 1) when evaluated on configurations far from those minima.

    '
  obstacle: 'The training distribution''s support is too narrow to cover the full
    input domain, causing the learned function to regress toward the mean of the low-energy
    basin and underpredict magnitudes at higher energies, forces, and curvatures—a
    bias that propagates and amplifies across derivative orders.

    '
  transformation: 'Augment the training set with configurations sampled far from equilibrium
    (via stochastic perturbation, dynamical trajectories, and perturbed relaxations)
    across a broad compositional domain, then pretrain the model on this enriched
    distribution and fine-tune on the original narrower distribution to align with
    target functional settings.

    '
  invariant_exploited: 'The parity-plot slope (least-squares fit through the origin)
    serves as a diagnostic invariant: a well-calibrated model yields slope = 1 at
    all derivative orders, while a distributionally narrow model yields slope < 1;
    broadening the training support drives this slope toward unity.

    '
  cost_paid: 'Computational cost of generating and labeling ~118 million additional
    first-principles calculations spanning most of the periodic table, plus the cost
    of a two-stage pretrain-then-finetune training pipeline rather than single-stage
    training.

    '
  preconditions:
  - A labeling oracle exists that can produce ground-truth labels for arbitrary (non-equilibrium)
    configurations at acceptable cost
  - The input domain is broad enough that equilibrium-only sampling leaves large regions
    of configuration space uncovered
  - A model architecture exists that can exploit the broader distribution without
    catastrophic capacity dilution
  failure_modes:
  - If the labeling oracle itself has systematic errors (e.g., approximate exchange-correlation
    functionals for correlated systems), the broadened distribution propagates those
    errors rather than eliminating them
  - If the fine-tuning stage reverts to a narrow distribution, second-order softening
    can re-emerge despite broad pretraining
  - If the input domain includes structural motifs (surfaces, defects, low-dimensional
    geometries) entirely absent from the training set, the model still extrapolates
    poorly outside the covered domain
sources:
- id: ARXIV-2410.12771
  title: The Open Materials 2024 (OMat24) inorganic materials dataset and models
  url: https://doi.org/10.1038/s43588-026-00996-w
solves:
- P-the-open-materials-2024-omat24-inorganic-materials-datas
uses:
- non-equilibrium-configuration-sampling
- equivariant-graph-neural-potential
- pretrain-then-finetune-transfer
breaks_obstacle:
- systematic-softening-from-narrow-training-distribution
- extrapolation-failure-outside-equilibrium-basin
depends_on: []
combines_with:
- ARXIV-2204.06400
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-14
    box: BoxD
    port: '19014'
    tok_s: 56.28
  clarity_editor:
    role: eng-08
    exec_on: eng-15
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-15
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-06
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Training machine-learning interatomic potentials on OMat24, a dataset of over 110 million DFT calculations spanning diverse chemistries and non-equilibrium configurations, eliminates the pervasive systematic softening bias and achieves leading performance on the Matbench Discovery leaderboard with F1 scores above 0.9 for stability and 20 meV/atom accuracy for formation energy [s:002][s:024].
- **The Trick:** Deliberately sample far-from-equilibrium atomic configurations via Boltzmann-rattled structures, AIMD trajectories, and rattled relaxations across most of the periodic table, so the training distribution covers a broad potential energy surface rather than clustering around relaxed minima [s:042][s:009].
- **Counterfactual:** Without this non-equilibrium diversity, models trained only on relaxation trajectories such as MPtrj exhibit systematic underprediction of energies, forces, and phonon frequencies at all three derivative orders, degrading predictions for non-equilibrium regimes [s:029][s:030][s:031].

## 1. What Was the Problem?

The discovery and simulation of inorganic materials is central to applications from climate change to semiconductor manufacturing, yet the search space is enormous and traditional DFT is computationally prohibitive for high-throughput screening [s:003]. Machine-learning interatomic potentials (MLIPs) offer a dramatic speedup, but their accuracy is bottlenecked by training data quality and diversity [s:004]. Existing open datasets like the Materials Project, Alexandria, OQMD, and AFLOW contain predominantly near-equilibrium structures, causing MLIPs to extrapolate poorly to configurations far from equilibrium [s:004]. This limitation manifests as a systematic softening bias: models underpredict energies, forces, and phonon frequencies for non-equilibrium geometries, undermining their reliability for real-world simulations [s:024][s:029]. Furthermore, openly available datasets and models lagged behind proprietary alternatives, restricting reproducibility and community progress [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was **distributional narrowness** of existing training data. Datasets like MPtrj and Alexandria are built from relaxed or near-equilibrium structures, so their label distributions for energy, forces, and stress are compressed toward low-energy basins [s:009]. MLIPs trained on such data systematically underpredict the magnitude of forces and energies when atoms are displaced far from minima—a phenomenon termed systematic softening [s:029][s:030]. This softening propagates through derivative orders: zeroth-order (energy underprediction), first-order (force slope < 1 in parity plots), and second-order (phonon frequency ratios < 1) [s:030][s:031]. Additionally, prior open datasets were orders of magnitude smaller in single-point calculation count, limiting the compositional and local-environment diversity that models could learn [s:006][s:010]. Without broad coverage of non-equilibrium configurations, models could not generalize to the defect, surface, and interface environments that matter most for practical materials design [s:004][s:036].

## 3. What Solution Worked

OMat24 addresses the bottleneck by assembling 118 million single-point DFT calculations spanning diverse chemistries, most of the periodic table, and a large fraction of far-from-equilibrium structures [s:008][s:007]. Three complementary sampling strategies generate the non-equilibrium configurations: Boltzmann-rattled structures (random Gaussian perturbations), AIMD trajectories, and relaxations of rattled structures [s:042]. Models pretrained on OMat24—specifically EquiformerV2 and eSEN architectures—then achieve state-of-the-art results on the Matbench Discovery leaderboard, with eSEN achieving an F1 score of 0.925 and an energy-above-hull MAE of 18 meV/atom [s:026]. Crucially, models trained on OMat24 show dramatically reduced or entirely eliminated systematic softening across all three derivative orders, with the eSEN and EquiformerV2 architectures nearly eliminating it when pretrained on OMat24 and fine-tuned on MPtrj and sAlex [s:033][s:035].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Input structure sourcing:** Starting structures are drawn from the Alexandria dataset and community-cataloged hypothetical materials, providing broad compositional coverage across most of the periodic table [s:008][s:010].
2. **Non-equilibrium sampling:** Three strategies—Boltzmann-rattled, AIMD, and rattled relaxations—generate configurations far from equilibrium, producing notably wider force and stress distributions than MPtrj or Alexandria alone [s:042][s:009].
3. **DFT labeling:** All 118 million structures are labeled with energy, forces, and cell stress using PBE and PBE+U functionals aligned with Materials Project convergence criteria [s:008][s:022].
4. **Pretraining on diversity:** EquiformerV2 and eSEN models are pretrained on the full OMat24 set (100 million training structures), learning a broad potential energy surface rather than a narrow equilibrium basin [s:015][s:005].
5. **Fine-tuning for DFT-setting alignment:** Pretrained models are fine-tuned on MPtrj or jointly on sAlex + MPtrj to account for small DFT setting differences such as pseudopotential versions, yielding the OAM models [s:026].
6. **Softening elimination:** The non-equilibrium training distribution corrects the systematic softening bias: OAM models show near-zero zeroth- and first-order softening, and models trained on OMat24 alone show reduced softening at all orders [s:033][s:035].
7. **Benchmark validation:** All five top Matbench Discovery models are trained on OMat24, confirming that dataset diversity—not just architecture—drives the performance leap [s:023][s:027].

## 5. Concrete Walkthrough / Core Equation

The paper defines **first-order softening** as the slope of a least-squares fit to a parity plot of target forces versus predicted forces, where a slope < 1 indicates systematic underprediction [s:031]. Let's construct a toy example: suppose we have three non-equilibrium configurations where the true force magnitudes are `[1.0, 2.0, 3.0]` eV/Å and a softening model predicts `[0.8, 1.5, 2.1]` eV/Å (underpredicting), while a well-calibrated model predicts `[1.0, 2.0, 3.0]` exactly. The softening scale (slope) for the biased model should be < 1, and for the unbiased model should equal 1 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Target force magnitudes (eV/Ang)
target = np.array([1.0, 2.0, 3.0])

# Biased (softened) predictions: underpredict
pred_biased = np.array([0.8, 1.5, 2.1])

# Unbiased predictions
pred_unbiased = np.array([1.0, 2.0, 3.0])

# Softening scale = slope of least-squares fit through origin: pred = slope * target
def softening_scale(t, p):
    # slope = sum(t*p) / sum(t*t)
    return np.dot(t, p) / np.dot(t, t)

slope_biased = softening_scale(target, pred_biased)
slope_unbiased = softening_scale(target, pred_unbiased)

# Biased model: slope < 1 (softening present)
assert slope_biased < 1.0, f"Biased slope should be < 1, got {slope_biased}"
# Unbiased model: slope == 1 (no softening)
assert np.isclose(slope_unbiased, 1.0), f"Unbiased slope should be 1, got {slope_unbiased}"
# Verify exact value for unbiased case
assert np.isclose(slope_unbiased, np.dot(target, target) / np.dot(target, target))
```

The softening scale for the biased predictions is below 1, confirming systematic underprediction as described in the paper's first-order softening metric. The unbiased model yields exactly 1.0, confirming no softening [s:031][d:toy_check].

## 6. Verification & Where It Breaks

**Verification:** The OMat24 dataset's effectiveness is validated through multiple independent benchmarks. On Matbench Discovery, eSEN achieves an F1 score of 0.925 and 18 meV/atom energy-above-hull MAE, with all five top leaderboard models trained on OMat24 [s:026][s:023]. Systematic softening is quantified at three derivative orders using the WBM high-energy states dataset and the MDR phonon dataset, showing near-elimination of zeroth- and first-order softening for OAM models [s:032][s:033]. Models trained solely on OMat24 (without fine-tuning) show the least softening of all orders, confirming the dataset's intrinsic diversity is the key driver [s:035].

**Where it breaks:** OMat24 uses PBE and PBE+U functionals, which have inherent errors for strong on-site Coulomb interactions in d and f orbitals, limiting accuracy for magnetic materials and correlated systems [s:017][s:037]. The dataset covers only periodic bulk structures, excluding point defects, surfaces, non-stoichiometry, and lower-dimensional structures [s:017]. Magnetic ordering is initialized as ferromagnetic, which can produce incorrect ground states for antiferromagnetic compounds, leading to formation energy deviations above 50 meV/atom in some GGA+U cases [s:020][s:021]. Additionally, fine-tuning on relaxation-only data (MPtrj) reintroduces some second-order softening, as seen in the eSEN OAM model's phonon regression [s:035].
