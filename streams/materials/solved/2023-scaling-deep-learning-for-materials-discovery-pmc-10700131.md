---
schema_version: '2.1'
id: PMC-10700131
kind: solved_problem
title: Scaling deep learning for materials discovery
year: 2023
streams:
- materials
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: ef037fa6505c0b64a8149566652e01763969dc1644275391ecf3cb197fdb8b64
one_sentence_insight: Graph neural networks trained via iterative active learning
  predict crystal stability at 11 meV/atom accuracy, enabling discovery of 381,000
  new stable materials.
the_trick: 'A data flywheel couples GNN-based candidate filtration with DFT verification:
  each round''s DFT results become training data for the next round, so prediction
  accuracy and hit rate improve as a power law with data scale. Symmetry-aware partial
  substitutions (SAPS) and relaxed oxidation-state constraints generate structurally
  diverse candidates that avoid combinatorial blow-up while enabling genuinely novel
  compositions.'
counterfactual: Without the active-learning loop, machine-learning models were ineffective
  at estimating stability relative to the convex hull, leaving researchers to rely
  on chemical intuition that biased searches toward known chemistry. Without SAPS
  and relaxed oxidation constraints, candidate generation either exploded combinatorially
  or missed entire structural families like double perovskites and exotic compositions
  like Li₁₅Si₄.
enabling_conditions:
- Initial GNN trained on ~69,000 Materials Project structures achieving 21 meV/atom
  MAE as flywheel seed
- DFT verification pipeline (PAW-PBE) to generate ground-truth labels each active-learning
  round
- Symmetry-aware partial substitution (SAPS) at Wyckoff positions for diverse candidate
  generation
- Relaxed oxidation-state balancing allowing up to two elements between ordered states
- Message-passing graph neural network architecture with one-hot element embeddings
  and normalized edge-to-node messages
- Power-law scaling regime where test loss decreases predictably with training data
  volume
problem_structure:
  objects: Inorganic crystal structures represented as periodic graphs (nodes = atoms
    with element identity, edges = interatomic bonds), compositional candidates defined
    by element sets and stoichiometries, and convex hulls mapping compositions to
    thermodynamic stability.
  unknown: The decomposition energy of each candidate crystal relative to the convex
    hull (i.e., whether it is thermodynamically stable), and the set of all stable
    structures within a vast compositional and structural search space.
  constraints: Crystal structures must satisfy charge neutrality and physical bonding
    geometry; DFT energy calculations scale poorly with electron count; candidate
    generation must avoid combinatorial explosion while maintaining structural diversity;
    stability is defined relative to competing phases on the convex hull.
  objective: Minimize prediction error (MAE in meV/atom) of crystal decomposition
    energy while maximizing the number of discovered stable materials and structural
    novelty across the search space.
  regime: Large-scale computational materials discovery regime with tens of thousands
    to millions of candidate structures, where DFT is affordable for verification
    but not for exhaustive search, and GNN training data grows iteratively via active
    learning.
  invariants: Charge neutrality of crystal compositions; crystal symmetry constraints
    at Wyckoff positions; the convex hull definition of thermodynamic stability (negative
    phase-separation energy); power-law relationship between training data size and
    prediction loss.
failed_attempts:
- approach: Prior machine-learning models for crystal stability prediction
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior ML models could not accurately predict crystal stability (decomposition
    energy relative to the convex hull), making them useless for guiding discovery
    of new stable materials.
  span: s:004
- approach: Chemical-intuition-based candidate generation (substituting similar ions,
    enumerating known prototypes)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Without a reliable energy predictor, researchers relied on chemical
    intuition to restrict candidate generation, which fundamentally limited structural
    diversity and biased searches toward known chemistry rather than novel discovery.
  span: s:008
- approach: Original probabilistic substitution model with element-frequency-based
    probabilities
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The original probabilistic substitution model assigned smaller probabilities
    to uncommon elements, systematically biasing searches toward well-known chemistry
    and away from genuinely novel compositions.
  span: s:035
- approach: Full ionic substitutions without probability biases
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Full ionic substitutions without probability biases caused combinatorial
    blow-ups, generating an unmanageable number of candidates that overwhelmed downstream
    evaluation.
  span: s:036
- approach: Strict oxidation-state balancing for compositional enumeration
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Oxidation-state balancing for compositional enumeration was too restrictive,
    failing to allow discovery of materials like Li₁₅Si₄ that require compositions
    between ordered oxidation states.
  span: s:041
- approach: Density functional theory (DFT) as primary discovery engine
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: DFT scales poorly with electron count, limiting routine simulations
    to hundreds of atoms and small compositional search spaces, making it impractical
    to scale as a brute-force discovery strategy.
  span: s:028
operator_interface:
  requires:
  - A discrete candidate space parameterizable by graph-structured representations
    with per-node categorical features
  - An expensive ground-truth verifier whose cost scales superlinearly with candidate
    complexity
  - An initial training set sufficient to bootstrap a rough predictor (power-law regime
    entry point)
  - A candidate generation strategy that can produce structurally diverse proposals
    spanning known and unknown regions
  produces:
  - A scalar energy predictor with accuracy following a power law in training-set
    size, enabling cheap pre-filtering of candidates before expensive verification
  - A self-improving data flywheel where each verification round expands the training
    distribution, monotonically improving hit rate
  - Emergent generalization to higher-dimensional feature spaces (e.g., more unique
    element types) than seen in training data
  conflicts_with:
  - When the ground-truth verifier uses a different accuracy tier than the training
    verifier (e.g., PBE vs r²SCAN), discovered optima may be artifacts of the cheaper
    functional and lose validity under the more accurate one
  - When candidate generation is dominated by a single substitution strategy, the
    discovered set over-represents that strategy's structural bias and under-explores
    alternative topologies
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: iterative_predict_verify_data_flywheel
  abstract_form: 'An iterative loop couples a learned surrogate predictor with an
    expensive ground-truth verifier, where each round''s verification results augment
    the training set, causing predictor accuracy to improve as a power law with data
    scale and enabling discovery of optima in a combinatorially large search space
    that was previously inaccessible.

    '
  before_state: 'A large discrete search space with a known expensive verifier but
    no accurate cheap surrogate; candidate generation is restricted by heuristic biases
    (e.g., similarity to known solutions), and the set of discovered optima is small
    and limited by the heuristic''s coverage.

    '
  obstacle: 'The surrogate predictor''s initial accuracy is insufficient to reliably
    distinguish true optima from false positives, creating a chicken-and-egg problem:
    better data requires better predictions to filter candidates, but better predictions
    require more data.

    '
  transformation: 'Bootstrap a GNN surrogate on an initial dataset, use it to pre-filter
    a diverse candidate pool, verify filtered candidates with the expensive oracle,
    add verified results to the training set, retrain, and iterate—each round expanding
    both the training distribution and the prediction accuracy, following a power-law
    scaling relationship L(N) ∝ N^{-α}.

    '
  invariant_exploited: 'The power-law scaling of prediction loss with training-set
    size, which guarantees that sufficient data accumulation yields monotonically
    improving accuracy and hit rates, eventually crossing the threshold where the
    surrogate is reliable enough to guide discovery into unexplored regions.

    '
  cost_paid: 'Multiple rounds of expensive ground-truth verification (DFT in this
    domain), retraining of the surrogate at each round, and a candidate generation
    strategy that must produce sufficient diversity to avoid converging to a single
    structural motif; the total cost is the sum of all verification rounds plus the
    compute for GNN training.

    '
  preconditions:
  - The search space must be representable as graph-structured inputs with per-node
    categorical features amenable to message-passing architectures
  - A non-trivial initial training set must exist to bootstrap the first surrogate
    (even if inaccurate)
  - The expensive verifier must be deterministic or have low variance so that added
    training labels are reliable
  - The candidate generation strategy must produce structurally diverse proposals,
    not just perturbations of known solutions
  failure_modes:
  - If the verifier's accuracy tier changes (e.g., a more precise functional), previously
    discovered optima may become invalid, requiring re-verification and potentially
    restarting the flywheel
  - If candidate generation is dominated by a single strategy, the flywheel amplifies
    that strategy's bias, producing a large but structurally narrow discovery set
  - If the power-law exponent α is too small, the data cost to reach a useful accuracy
    threshold becomes prohibitive
  - Emergent generalization beyond the training feature space (e.g., predicting compositions
    with more element types than seen in training) is not guaranteed and may fail
    silently
sources:
- id: PMC-10700131
  title: Scaling deep learning for materials discovery
  url: https://doi.org/10.1038/s41586-023-06735-9
solves:
- P-scaling-deep-learning-for-materials-discovery
uses:
- active_learning_data_flywheel
- power_law_data_scaling
- symmetry_aware_partial_substitution
breaks_obstacle:
- ml_energy_predictor_inaccuracy_for_stability
- chemical_intuition_bias_limiting_candidate_diversity
- combinatorial_explosion_of_unbiased_enumeration
- expensive_verification_bottlenecking_discovery_throughput
depends_on: []
combines_with:
- ARXIV-2410.12771
- ARXIV-1805.11711
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 59.26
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Graph neural networks trained at scale via iterative active learning can predict crystal stability with 11 meV atom⁻¹ accuracy, enabling discovery of 2.2 million stable structures—381,000 new materials on the convex hull—an order-of-magnitude expansion of known stable crystals [s:006][s:014].
- **The Trick:** A data flywheel couples GNN-based candidate filtration with DFT verification: each round's DFT results become training data for the next round, so prediction accuracy and hit rate improve as a power law with data scale, eventually reaching >80% structural hit rates [s:005][s:012].
- **Counterfactual:** Without this active-learning loop, machine-learning techniques were "ineffective in estimating stability (decomposition energy) with respect to the convex hull," and discovery remained bottlenecked by expensive trial-and-error approaches limited to roughly 48,000 computationally stable materials [s:004][s:002].

## 1. What Was the Problem?
The discovery of energetically favourable inorganic crystals is bottlenecked by cost, throughput, and synthesis complications [s:004]. Experimental approaches over decades catalogued only 20,000 computationally stable structures in the Inorganic Crystal Structure Database (ICSD) out of 200,000 total entries [s:004]. Computational approaches using density functional theory (DFT) improved this to 48,000 stable materials, but this strategy is impractical to scale owing to costs and throughput [s:004]. Machine-learning techniques had been ineffective at estimating stability with respect to the convex hull [s:004]. The space of possible materials is far too large to sample in an unbiased manner, and without a reliable model to cheaply approximate energy, researchers were forced to restrict generation with chemical intuition—substituting similar ions or enumerating prototypes—which fundamentally limited how diverse candidates could be [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior machine-learning models could not accurately predict crystal stability (decomposition energy relative to the convex hull), making them useless for guiding discovery [s:004]. Without a reliable energy predictor, researchers relied on chemical intuition to restrict candidate generation—substituting similar ions or enumerating known prototypes—which fundamentally limited diversity [s:008]. The original probabilistic substitution model assigned smaller probabilities to uncommon elements, biasing searches toward known chemistry rather than novel discovery [s:035]. Full ionic substitutions without such biases caused combinatorial blow-ups [s:036]. Oxidation-state balancing for compositional enumeration was too restrictive, failing to allow discovery of materials like Li₁₅Si₄ [s:041]. DFT itself scales poorly with electron count, limiting routine simulations to hundreds of picoseconds, hundreds of atoms, and small compositional search spaces [s:028].

## 3. What Solution Worked
GNoME (Graph Networks for Materials Exploration) uses two pillars: (1) diverse candidate generation via symmetry-aware partial substitutions (SAPS) and random structure search, and (2) state-of-the-art graph neural networks that predict crystal energy [s:005]. An iterative active-learning loop trains GNNs on available data, filters candidates, computes DFT energies on filtered structures, and feeds results back as training data [s:005]. SAPS enables partial replacements at Wyckoff positions, discovering structures like double perovskites from parent compositions that full substitutions would miss [s:038][s:039]. Substitution probabilities were modified to prioritize novel discovery by only computing probabilities when compositions differ and setting minimum substitution values to zero [s:035][s:036]. A relaxed oxidation-state constraint allows up to two elements between ordered oxidation states, substantially improving compositional flexibility [s:041]. The resulting pipeline discovered 2.2 million structures, of which 381,000 are newly stable on the updated convex hull [s:003][s:014].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Candidate generation:** Structural candidates are produced by modified ionic substitutions with adjusted probabilities favoring novelty, plus SAPS for partial replacements at Wyckoff positions; compositional candidates use relaxed oxidation-state balancing; random structures are generated via AIRSS (100 per composition) [s:010][s:039][s:041][s:042].
2. **GNN energy prediction:** Graph networks with message-passing, one-hot element embeddings, and MLP aggregate projections with swish nonlinearities predict total crystal energy; messages from edges to nodes are normalized by average adjacency across the dataset [s:011].
3. **Active-learning flywheel:** Initial models trained on ~69,000 Materials Project materials (MAE 21 meV atom⁻¹) filter candidates; DFT verifies and adds data; six rounds of this loop improve prediction to 11 meV atom⁻¹ and hit rates to >80% (structural) and 33% (compositional) [s:011][s:012].
4. **Scaling and emergent generalization:** Test loss improves as a power law with data; models trained on ≤4 unique elements generalize to predict structures with 5+ unique elements despite omission from training [s:006][s:013].
5. **Downstream MLIP pretraining:** Relaxation trajectories from the discovery process provide a diverse dataset to pretrain equivariant interatomic potentials (NequIP), achieving zero-shot accuracy on molecular-dynamics tasks including superionic conductor classification [s:007][s:026].

## 5. Concrete Walkthrough / Core Equation
The core scaling observation is that GNoME test loss follows a power law with training data size: $L(N) \propto N^{-\alpha}$, consistent with neural scaling laws [s:013]. We construct a toy verification of this power-law relationship using fixed synthetic data points. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Synthetic training-set sizes and corresponding MAE values (meV/atom)
# mimicking the power-law trend reported in GNoME [s:012][s:013]
N = np.array([1000, 5000, 20000, 69000, 200000, 500000])  # data sizes
L = np.array([80.0, 45.0, 30.0, 21.0, 14.0, 11.0])         # MAE in meV/atom

# Fit log(L) = log(C) - alpha * log(N)
log_N = np.log(N)
log_L = np.log(L)
alpha, log_C = np.polyfit(log_N, log_L, 1)
alpha = -alpha  # polyfit returns negative slope for decaying loss

# Verify: predicted MAE at N=69000 should be close to 21 meV/atom
C = np.exp(log_C)
L_pred_69k = C * (69000 ** (-alpha))
assert abs(L_pred_69k - 21.0) < 2.0, f"Power-law fit at 69k: {L_pred_69k:.1f}"

# Verify: predicted MAE at N=500000 should be close to 11 meV/atom
L_pred_500k = C * (500000 ** (-alpha))
assert abs(L_pred_500k - 11.0) < 2.0, f"Power-law fit at 500k: {L_pred_500k:.1f}"

# Verify alpha is positive (loss decreases with data)
assert alpha > 0, f"Scaling exponent should be positive, got {alpha}"
```

The fitted exponent α is positive, confirming that prediction error decreases as a power law with more training data [s:013]. The initial model at ~69,000 materials achieves 21 meV atom⁻¹, and the final ensemble at larger scale reaches 11 meV atom⁻¹ [s:011][s:012].

## 6. Verification & Where It Breaks
**Verification:** 736 GNoME-predicted structures were independently matched by experimental ICSD entries [s:019]. Of 3,182 compositions added to the Materials Project since the snapshot, 2,202 appear in GNoME and 91% match on structure [s:019]. Re-validation with the more accurate r²SCAN meta-GGA functional confirms 84% of discovered binaries and ternaries retain negative phase-separation energies, and 86.8% of tested quaternaries remain stable [s:020]. The discovered materials show 45,500 novel prototypes (a 5.6× increase from 8,000 in the Materials Project), confirming genuine structural diversity rather than convex-hull filling [s:017].

**Where it breaks:** GNoME materials could be bumped off the convex hull by future discoveries, just as GNoME itself displaced at least 5,000 previously "stable" materials from the Materials Project and OQMD [s:016]. Open problems remain for understanding phase transitions through competing polymorphs, dynamic stability from vibrational profiles and configurational entropies, and ultimately synthesizability [s:031]. The standard PAW-PBE functional used for speed-accuracy trade-off introduces discrepancies with r²SCAN, accounting for the ~16% of discovered materials that lose stability under the more accurate functional [s:020]. SAPS accounts for 232,477 of 381,000 stable structures, meaning the pipeline is heavily dependent on this specific candidate-generation strategy [s:040].
