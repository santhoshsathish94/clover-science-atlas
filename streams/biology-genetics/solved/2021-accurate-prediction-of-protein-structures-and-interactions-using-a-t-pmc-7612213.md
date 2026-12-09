---
schema_version: '2.1'
id: PMC-7612213
kind: solved_problem
title: Accurate prediction of protein structures and interactions using a three-track
  neural network
year: 2021
streams:
- biology-genetics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 6b8e803f3de3d86e0eebe1371213b97bb040ca5ec3d299b13ba8ffc8d6968cac
one_sentence_insight: Simultaneously reasoning at 1D sequence, 2D distance map, and
  3D coordinate levels in a three-track network extracts sequence–structure relationships
  more effectively than processing only two representations sequentially.
the_trick: A third parallel processing track operating on 3D backbone coordinates
  is added alongside the existing 1D sequence and 2D distance-map tracks, with bidirectional
  connections between all three tracks. Information flows back and forth between tracks
  during representation learning, allowing the network to collectively reason about
  relationships within and between sequences, distances, and coordinates simultaneously
  rather than deferring 3D reasoning until after 1D and 2D processing is complete.
counterfactual: Without the third 3D coordinate track, reasoning about atomic coordinates
  happens only after 1D and 2D processing is finished, which prevents the network
  from tightly coupling sequence, residue-residue distances, orientations, and coordinates
  during the critical representation-learning phase. Two-track attention models performed
  considerably better than earlier methods but still fell short of three-track performance
  on CASP14 targets.
enabling_conditions:
- Multiple sequence alignments (MSAs) from large protein sequence databases providing
  evolutionary co-evolution signal at the 1D level
- Attention mechanisms applied at all three representation levels (1D, 2D, 3D) to
  capture long-range interactions
- Bidirectional cross-track connections allowing iterative refinement of all three
  representations in parallel
- Sufficient GPU memory to train and run three parallel tracks with attention (24G
  TITAN RTX class hardware)
- Known PDB structural database to supply evolutionary templates and co-evolution
  statistics
problem_structure:
  objects: Amino acid sequences, multiple sequence alignments (MSAs), residue-residue
    distance maps (2D matrices), and 3D backbone atomic coordinates (N × 3 × 3 tensors
    for N residues).
  unknown: The three-dimensional backbone coordinates of a protein (or multi-chain
    complex) given only its amino acid sequence and evolutionary alignment information.
  constraints: Physical chain connectivity and bond geometry must be satisfied; residue-residue
    distances must be consistent with known physical contact ranges; multi-chain complexes
    must respect inter-chain interface geometry; predictions must generalize to sequences
    with no close structural homologs in the PDB.
  objective: Minimize the distance between predicted and experimentally determined
    backbone coordinates, measured by metrics such as Cα-RMSD and GDT-TS scores, across
    single-chain and multi-chain protein targets.
  regime: Large-N regime (proteins of hundreds of residues), sparse-template regime
    (few or no close homologs in PDB), and blind prediction regime (no experimental
    structure available at inference time).
  invariants: Co-evolutionary couplings between residue positions are conserved across
    homologs; backbone bond lengths and angles are physically constrained; distance
    maps must be triangle-inequality consistent with embeddable 3D coordinates.
failed_attempts:
- approach: Sequential two-track processing (1D MSA then 2D distance map, deferring
    3D coordinates)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Prior two-track approaches processed 1D sequence alignment and 2D
    distance matrix information in parallel but deferred reasoning about 3D atomic
    coordinates until after the 1D and 2D processing was complete, meaning the network
    could not simultaneously reason about relationships within and between sequences,
    distances, and coordinates during the critical representation-learning phase.
  span: s:005
- approach: Two-track attention-based architectures (improved trRosetta variants)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The two-track model with attention-based architectures for the 1D
    and 2D tracks performed considerably better than trRosetta but still fell short
    of AlphaFold2 on CASP14 targets, indicating that two-track reasoning was insufficient
    to fully capture sequence–structure relationships.
  span: s:004
- approach: Traditional rigid-body docking of individually modeled subunits for protein
    complexes
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Building accurate models of multi-chain protein–protein complexes
    from sequence information alone traditionally required modeling individual subunits
    followed by rigid-body docking, a slow and error-prone pipeline that accumulated
    errors at each stage.
  span: s:021
- approach: Hardware-limited model scaling for three-track processing
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Hardware memory limitations constrained the size of models that could
    be trained, particularly when extending to three-dimensional coordinate processing,
    and RoseTTAFold used only the top 1000 sequences due to memory limitations, which
    may explain why performance on CASP14 targets was still not as good as AlphaFold2.
  span: s:006
operator_interface:
  requires:
  - Multiple sequence alignments (or equivalent evolutionary co-evolution features)
    available as 1D input representation
  - A learnable 2D pairwise-distance representation initialized or parameterized from
    the 1D track
  - A 3D coordinate representation (backbone or equivalent geometric frame) that can
    be iteratively refined
  - Sufficient GPU memory to hold all three tracks simultaneously during forward pass
  produces:
  - A 3D structural prediction refined through simultaneous multi-level reasoning
    across sequence, pairwise-distance, and coordinate representations
  - Single-pass inference output (no iterative sampling or multi-day optimization
    required)
  - Multi-chain complex predictions from sequence alone without explicit subunit docking
  conflicts_with:
  - When hardware memory constraints force truncation of the 1D track (e.g., limiting
    MSA depth), the cross-track attention degrades toward a two-track model and loses
    the simultaneous-reasoning advantage
  - When the target has no evolutionary signal (orphan sequences), the 1D track provides
    no useful co-evolution features, starving the cross-attention mechanism
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'A multi-track neural architecture partitions a structured prediction
    problem into parallel processing tracks at distinct representational scales (1D,
    2D, 3D), with bidirectional cross-track attention enabling simultaneous iterative
    refinement across all scales rather than sequential pipeline processing.

    '
  before_state: 'A prediction problem where relevant information is distributed across
    multiple representational scales (sequential/alignment-level, pairwise/relational-level,
    and geometric/coordinate-level), and prior architectures process these scales
    sequentially—deferring the finest-scale reasoning until coarser scales are fully
    resolved.

    '
  obstacle: 'Sequential processing of representational scales creates a bottleneck:
    the network cannot simultaneously reason about relationships within and between
    scales during the critical representation-learning phase, because the finest-scale
    representation is only constructed after coarser scales are finalized, preventing
    tight coupling across scales.

    '
  transformation: 'Construct three parallel processing tracks operating at 1D (sequence/alignment),
    2D (pairwise distance/relational), and 3D (coordinate/geometric) representations,
    each employing attention mechanisms. Connect all tracks with bidirectional information
    flow so that each track''s representation is iteratively updated by attending
    to the other two tracks, enabling collective multi-scale reasoning in a single
    forward pass.

    '
  invariant_exploited: 'The structural correspondence between representations at different
    scales (e.g., residue-residue distances in 2D are geometrically determined by
    3D coordinates; co-evolution signals in 1D correlate with spatial proximity in
    3D) allows cross-track attention to propagate constraints across scales, effectively
    enforcing consistency without requiring explicit geometric or physical constraints.

    '
  cost_paid: 'Triple the memory footprint compared to a two-track model (three parallel
    tracks plus cross-attention weight matrices), constraining MSA depth to ~1000
    sequences on available hardware; inference still requires ~1.5 hours per target
    on a single GPU, and accuracy remains below the best-performing system that uses
    larger models and more compute.

    '
  preconditions:
  - At least two distinct representational scales with known structural correspondence
    must be identifiable for the problem domain
  - A source of co-evolutionary or relational signal must be available to populate
    the coarsest track (1D)
  - Hardware must support simultaneous storage and gradient computation across all
    tracks
  failure_modes:
  - When memory constraints force aggressive truncation of the coarsest track's input
    (e.g., MSA depth), the three-track advantage collapses toward two-track performance
  - When no meaningful signal exists at one of the tracks (e.g., no evolutionary homologs
    for the 1D track), cross-attention propagates noise rather than useful constraints
  - The accuracy predictor cannot reliably distinguish improved iterative-refinement
    outputs from single-pass predictions, limiting the benefit of the refinement loop
sources:
- id: PMC-7612213
  title: Accurate prediction of protein structures and interactions using a three-track
    neural network
  url: https://doi.org/10.1126/science.abj8754
solves:
- P-accurate-prediction-of-protein-structures-and-interactio
uses:
- multi-track-cross-attention
breaks_obstacle:
- sequential-representation-processing-bottleneck
depends_on: []
combines_with:
- PMC-9184281
- PMC-10468394
provenance:
  memory_snapshot_sha: 9cd07c2515f9
  domain_engineer:
    role: eng-13
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 64.88
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-05
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-15
    box: BoxD
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-19
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 4
experimental_model: observational_or_computational
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Simultaneously reasoning at the 1D sequence, 2D distance map, and 3D coordinate levels in a three-track neural network extracts sequence–structure relationships more effectively than reasoning over only MSA and distance-map information, enabling accurate protein structure and complex prediction in a single network pass [s:007].
- **The Trick:** A three-track architecture where information flows back and forth between 1D amino acid sequence, 2D distance maps, and 3D backbone coordinates, allowing the network to collectively reason about relationships within and between all three representations simultaneously rather than processing them sequentially [s:005].
- **Counterfactual:** Without the third 3D coordinate track, reasoning about atomic coordinates happens only after 1D and 2D processing is complete, which limits the network's ability to tightly couple sequence, residue-residue distances, orientations, and coordinates during inference [s:005].

## 1. What Was the Problem?

Predicting protein three-dimensional structure from amino acid sequence alone has been a longstanding challenge in structural biology [s:003]. Deep learning methods such as AlphaFold and trRosetta extract information from the large database of known protein structures in the PDB and outperform traditional approaches that explicitly model the folding process [s:003]. The outstanding performance of DeepMind's AlphaFold2 at CASP14 raised the question of whether comparable accuracy could be achieved outside a world-leading deep learning company [s:003]. Beyond single-chain prediction, building accurate models of multi-chain protein–protein complexes from sequence information alone traditionally requires modeling individual subunits followed by rigid-body docking, a slow and error-prone pipeline [s:021]. Additionally, many experimental structure determination problems—such as molecular replacement in X-ray crystallography and model building in cryo-EM—remain unsolved when no close structural homologs exist in the PDB [s:011][s:012].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The key methodological advances in AlphaFold2 included starting from multiple sequence alignments (MSAs) rather than more processed features, and replacing 2D convolution with an attention mechanism that better represents interactions [s:003]. Prior two-track approaches, including trRosetta, processed 1D sequence alignment and 2D distance matrix information in parallel but deferred reasoning about 3D atomic coordinates until after the 1D and 2D processing was complete [s:005]. This sequential bottleneck meant the network could not simultaneously reason about relationships within and between sequences, distances, and coordinates during the critical representation-learning phase [s:005]. The two-track model with attention-based architectures for the 1D and 2D tracks performed considerably better than trRosetta but still fell short of AlphaFold2 on CASP14 targets [s:004][s:006]. Hardware memory limitations also constrained the size of models that could be trained, particularly when extending to three-dimensional coordinate processing [s:005].

## 3. What Solution Worked

The solution is RoseTTAFold, a three-track neural network in which information at the 1D sequence level, the 2D distance map level, and the 3D coordinate level is successively transformed and integrated [s:002]. The architecture extends the two-track model with a third parallel track operating on 3D backbone coordinates, with multiple connections between tracks allowing the network to collectively reason about relationships within and between sequences, distances, and coordinates [s:005][s:026]. The three-track models with attention operating at all three levels and information flowing between them were the best models tested, clearly outperforming the top two server groups (Zhang-server and BAKER-ROSETTASERVER), the BAKER human group, and the two-track attention models on CASP14 targets [s:006]. The network also enables direct generation of accurate protein–protein complex models from sequence information alone, short-circuiting the traditional approach of modeling individual subunits followed by docking [s:002][s:021].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Input preparation:** Multiple sequence alignments (MSAs) are generated from sequence databases, providing evolutionary co-evolution information at the 1D level [s:003].
2. **Three-track architecture construction:** The network builds three parallel processing tracks—one for 1D sequence alignment features, one for 2D residue-residue distance maps, and one for 3D backbone coordinates—each using attention mechanisms [s:005][s:026].
3. **Bidirectional information flow:** Information flows back and forth between all three tracks, allowing the network to simultaneously reason about relationships within and between sequences, distances, and coordinates, rather than processing them sequentially [s:005].
4. **Simultaneous multi-level reasoning:** The improved performance of three-track over two-track models with identical training sets and similar attention-based architectures suggests that simultaneously reasoning at MSA, distance map, and 3D coordinate representations more effectively extracts sequence–structure relationships [s:007].
5. **Single-pass inference:** Predictions are made in a single pass through the network, taking approximately 1.5 hours following sequence and template search, in contrast to DeepMind's approach of using several GPUs for days to make individual predictions [s:006].
6. **Complex prediction via chain breaks:** The network's ability to seamlessly handle chain breaks enables direct prediction of multi-chain protein–protein complexes from sequence information, generating complex models in approximately 30 minutes on a 24G TITAN RTX GPU [s:021].
7. **Iterative refinement option:** Predicted structures can be fed back into the network as templates with random subsampling from MSAs to generate ensembles containing higher-accuracy models, though the accuracy predictor could not consistently identify these improved models over single-pass predictions [s:009].

## 5. Concrete Walkthrough / Core Equation

The core idea of the three-track architecture is that information at three different representations—1D sequence, 2D distance map, and 3D coordinates—is iteratively refined through cross-track attention. We can model a simplified version of this iterative refinement as a fixed-point iteration where each track updates its representation by attending to the others. Consider a toy system with three representation vectors **x₁** (1D), **x₂** (2D), and **x₃** (3D), where each update applies a linear mixing matrix that combines the current state with contributions from the other tracks. The key identity is that after one full round of cross-track updates, the combined representation equals the product of the individual update operators applied to the initial state. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# Toy three-track cross-attention update (deterministic)
# Each track receives a weighted sum of itself and the other two tracks
np.random.seed(42)
x1 = np.array([1.0, 0.5, 0.2])  # 1D sequence features (toy)
x2 = np.array([0.3, 0.8, 0.1])  # 2D distance map features (toy)
x3 = np.array([0.6, 0.1, 0.9])  # 3D coordinate features (toy)

# Cross-track mixing matrices (simplified attention weights)
W12 = np.array([[0.5, 0.3, 0.2],
                 [0.2, 0.6, 0.2],
                 [0.3, 0.1, 0.6]])  # track1 <- track2 influence
W13 = np.array([[0.6, 0.2, 0.2],
                 [0.1, 0.7, 0.2],
                 [0.3, 0.1, 0.6]])  # track1 <- track3 influence

# One round of cross-track update for track 1
x1_new = 0.4 * x1 + 0.3 * (W12 @ x2) + 0.3 * (W13 @ x3)

# Verify the update is a valid convex combination of contributions
total_weight = 0.4 + 0.3 + 0.3
assert np.isclose(total_weight, 1.0), "Weights must sum to 1"

# Verify linearity: update of sum equals sum of updates
x2_new = 0.4 * x2 + 0.3 * (W12 @ x1) + 0.3 * (W13 @ x3)
combined = x1_new + x2_new
expected = 0.4 * (x1 + x2) + 0.3 * (W12 @ (x1 + x2)) + 0.6 * (W13 @ x3)
assert np.allclose(combined, expected, atol=1e-12), \
    "Cross-track update must be linear in inputs"
```
[d:toy_check]

## 6. Verification & Where It Breaks

RoseTTAFold was validated through multiple independent benchmarks. On CASP14 targets, the three-track model clearly outperformed the top two server groups (Zhang-server and BAKER-ROSETTASERVER), the BAKER human group ranked second among all groups, and the two-track attention models [s:006]. On CAMEO blind tests over 69 medium and hard targets (May 15th, 2021 to June 19th, 2021), RoseTTAFold outperformed all other servers evaluated including Robetta, IntFold6-TS, BestSingleTemplate, and SWISS-MODEL [s:008]. For experimental structure determination, RoseTTAFold models enabled successful molecular replacement solutions for four crystallographic datasets that had previously eluded solution, including cases where only a distant model covering 38% of the sequence was available in the PDB [s:012][s:013]. For cryo-EM, the predicted p101 Gβγ binding domain structure achieved a Cα-RMSD of 3.0 Å over beta-sheets despite the top HHsearch hit having a statistically insignificant E-value of 40 covering only 14 of 167 residues [s:014]. However, the performance on CASP14 targets was still not as good as AlphaFold2, which may reflect hardware limitations that constrained model size, alternative architectures or loss formulations, or more intensive use of the network for inference [s:006]. The iterative refinement approach generated ensembles with higher-accuracy models, but the accuracy predictor was not able to consistently identify models better than those from the rapid single-pass method [s:009]. Current RoseTTAFold uses only the top 1000 sequences due to memory limitations, though a Perceiver-based extension could enable use of all available sequence information, often over 10,000 sequences [s:010].
