---
schema_version: '2.1'
id: ARXIV-2505.15111
kind: solved_problem
title: 'iPad: Iterative Proposal-Centric End-to-End Autonomous Driving'
year: 2026
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: eacefbe5e84a834e40ba93bcf793cb9c2ca367de4432cc3a8a2f7dfe8b5a7afd
raw_observation:
  what_was_getting_in_the_way: Dense bird's-eye-view grid features compute representations for every cell
    regardless of planning relevance, incurring quadratic computational cost and capturing spurious correlations
    with irrelevant scene elements that degrade planning performance and cause causal confusion [s:004].
  what_changed: The authors replaced the fixed dense BEV grid with a small set of sparse, learnable candidate
    future trajectories (proposals) and used the corner points of those proposals as the only anchor points
    for multi-view image feature sampling, making feature extraction planning-aware from the start [s:006][s:019].
  what_moved: iPad achieves state-of-the-art results on both NAVSIM and CARLA Bench2Drive benchmarks while
    being over 10× more computationally efficient than UniAD [s:010].
one_sentence_insight: Making planning the central organizing principle of the entire architecture—rather
  than a final-stage task on fixed features—simultaneously improves efficiency, planning quality, and
  multi-modal expressiveness [s:006].
the_trick: An iterative predict–anchor–refine cycle where a BEV encoder (ProFormer) predicts candidate
  trajectories, uses their corner points as spatial anchors to sample image features, refines the queries,
  and repeats, converging on accurate plans with linear scaling in proposal count [s:006][s:019]. At each
  iteration, proposal-anchored deformable self-attention captures interactions among proposals, then proposal-anchored
  deformable spatial cross-attention lifts each proposal's four corner points into 3D pillars, projects
  them onto image planes, and samples only the relevant visual features [s:019][s:020][s:021]. Weight
  sharing across iterations with a Minimum-over-N loss ensures at least one proposal converges toward
  the expert trajectory while allowing diversity among the others [s:022].
counterfactual: Without proposal-anchored attention, replacing ProFormer with standard BEVFormer that
  also predicts proposals at each iteration yields only limited gains because the image feature extraction
  process does not incorporate the predicted proposals [s:037]. The dense grid bottleneck persists—computing
  features for every cell regardless of planning relevance—so computational cost and causal confusion
  remain unresolved.
enabling_conditions:
- Multi-view camera images with known intrinsic and extrinsic calibration to project proposal corner points
  onto image planes for spatial cross-attention sampling [s:020][s:021]
- A learnable scorer (MLP on max-pooled BEV proposal features) trained with ground-truth scores from safety,
  efficiency, and comfort sub-metrics to select the best proposal [s:023]
- Weight sharing across K ProFormer iterations with a Minimum-over-N loss and discount factor λ that relaxes
  constraints for earlier iterations, enabling iterative refinement without parameter explosion [s:022]
- Proposal-centric auxiliary tasks (mapping and prediction) that focus on collision-relevant agents per
  proposal rather than all objects, adding minimal overhead while improving planning alignment [s:008][s:026][s:027]
problem_structure:
  objects: Multi-view camera images, ego status vector (velocity, acceleration, commands), N candidate
    future trajectories (proposals) each of shape T×3 (x, y, heading), and BEV proposal queries of shape
    N×T×C [s:017][s:019].
  unknown: The optimal future trajectory (plan) for the ego vehicle, selected from N candidate proposals
    scored by a learned scorer, along with intermediate BEV proposal queries refined through iterative
    ProFormer cycles [s:019][s:023].
  constraints: Feature extraction must be planning-aware (proposal-anchored), computational cost must
    scale linearly with proposal count rather than quadratically with grid resolution, and the system
    must handle multi-modal driving scenarios where multiple valid actions exist [s:004][s:007][s:014].
  objective: Minimize planning error (distance to expert trajectory via Minimum-over-N loss) while maximizing
    driving score (safety, efficiency, comfort) and computational efficiency, with a clear power-law scaling
    trend for PDM score with respect to proposal number, iteration count, and training data size [s:022][s:023][s:039].
  regime: Real-world autonomous driving with multi-view camera input (no lidar), evaluated on open-loop
    NAVSIM (103k train / 12k test) and closed-loop CARLA Bench2Drive (220 routes with safety-critical
    scenarios), operating in real-time latency constraints [s:030][s:032][s:036].
  invariants: The ego vehicle's current state (position, velocity, heading) is fixed at initialization;
    proposal corner points are the sole spatial anchors for image feature sampling throughout all iterations;
    weight sharing across ProFormer iterations preserves parameter count regardless of iteration depth
    [s:019][s:022].
failed_attempts:
- approach: Dense BEV grid methods (UniAD, VAD, ST-P3)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Dense BEV grid methods generate high-resolution grid features from images and sequentially
    perform perception, prediction, and planning, but the high resolution required for accurate perception
    makes these methods computationally expensive, and the dense grid captures information for every cell
    regardless of whether it matters for the current planning decision, creating an information bottleneck
    where task-relevant signals compete with irrelevant scene content [s:012][s:007].
  span: s:012
- approach: Sparse query-centric methods (SparseDrive, DriveTransformer)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Sparse query-centric methods avoid costly view transformations but still treat planning
    as a final-stage task built on fixed intermediate features rather than making planning the organizing
    principle, so feature extraction remains misaligned with the planning objective [s:012][s:006].
  span: s:012
- approach: Fixed anchor trajectory vocabularies (VADv2, Hydra-MDP)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Fixed anchor trajectory vocabularies constrain expressiveness and adaptability because
    the anchor set cannot dynamically adjust to scene complexity, limiting the system's ability to represent
    diverse valid driving actions [s:014].
  span: s:014
- approach: Auxiliary tasks requiring dense features (object detection, occupancy prediction)
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Auxiliary tasks requiring dense features add computational overhead without improving
    planning alignment, since they model all objects rather than focusing on elements relevant to the
    current driving decision, diverging from human driving intuition that prioritizes context directly
    relevant to the current decision [s:013][s:008].
  span: s:013
operator_interface:
  requires:
  - A multi-view or multi-source observation space where a small set of candidate solution hypotheses
    can be parameterized as spatial anchor points
  - A differentiable projection or mapping from hypothesis-space anchor points back into the observation
    space (enabling gradient flow from hypothesis to sensor features)
  - A scoring or selection mechanism over the hypothesis set to identify the best candidate at convergence
  produces:
  - A set of refined hypotheses whose feature representations are grounded exclusively in observation-space
    regions relevant to those hypotheses, with computational cost scaling linearly in hypothesis count
  - Planning-aware (or decision-aware) feature maps without any dense intermediate representation
  conflicts_with:
  - Tasks requiring dense per-cell or per-pixel output (e.g., full semantic segmentation or occupancy
    grids) where every spatial location must carry a representation regardless of decision relevance
  - Hypothesis spaces where the geometric extent of a single hypothesis is too large or too curved for
    a small fixed set of corner-point anchors to capture relevant observation regions
operator_card:
  operator_class: sparse_or_low_rank_projection
  abstract_form: 'Replace a dense, exhaustive representation grid with a small set of learnable hypothesis
    queries whose spatial footprints serve as the sole anchor points for observation sampling, making
    feature extraction intrinsically decision-aware and scaling linearly in hypothesis count.

    '
  before_state: 'A dense grid of feature cells, each computed over the full observation space regardless
    of whether that cell is relevant to the downstream decision, creating quadratic cost and admitting
    spurious correlations between irrelevant scene content and the decision output.

    '
  obstacle: 'Dense representations compute and retain information for every spatial location, so task-relevant
    signals compete with irrelevant content (causal confusion), and computational cost scales quadratically
    with grid resolution, making real-time or high-resolution operation infeasible.

    '
  transformation: '(1) Initialize N learnable hypothesis queries, each encoding a candidate solution trajectory
    in a low-dimensional state space. (2) At each of K iterations, project each hypothesis query''s spatial
    footprint (e.g., corner points of its predicted trajectory) into the observation space via a differentiable
    projection. (3) Sample observation features only at those projected anchor points via deformable attention,
    refining the queries. (4) Share weights across iterations and supervise with a minimum-over-N loss
    (discounted by iteration index) so that at least one hypothesis converges toward the target while
    others maintain diversity. (5) Score and select the best refined hypothesis.

    '
  invariant_exploited: 'Decision-relevant observation content is spatially localized around the hypothesis
    footprint; by restricting sampling to hypothesis-anchored points, irrelevant observation regions are
    excluded by construction, eliminating the spurious-correlation pathway without requiring an explicit
    orthogonalization or nuisance-cancellation step.

    '
  cost_paid: 'Linear (not quadratic) scaling in hypothesis count N, but a practical ceiling on N imposed
    by real-time latency; fixed small anchor-point sets per hypothesis may under-sample observation regions
    for hypotheses with large or highly curved spatial extent; the iterative refinement requires K forward
    passes through the shared-weight encoder, trading depth for sparsity.

    '
  preconditions:
  - A differentiable mapping exists from hypothesis-space coordinates to observation-space coordinates
    (e.g., a camera projection or spatial transform)
  - The solution space admits a compact parameterization where a small number of hypotheses can cover
    the dominant modes of valid solutions
  - A ground-truth or reward signal is available to supervise hypothesis scoring and selection
  failure_modes:
  - If the true solution lies outside the span of the N initial hypotheses (coverage failure), no iteration
    can recover it, and the minimum-over-N loss provides no gradient toward the missing mode
  - If hypotheses are geometrically elongated or highly curved, a small fixed set of corner-point anchors
    may fail to sample the observation regions that disambiguate those hypotheses, degrading refinement
    accuracy
  - If the observation-to-hypothesis projection is non-differentiable or poorly calibrated, gradient flow
    from hypothesis refinement to observation sampling is broken, collapsing the architecture to a fixed-anchor
    method with no planning-awareness gain
sources:
- id: ARXIV-2505.15111
  title: 'iPad: Iterative Proposal-Centric End-to-End Autonomous Driving'
  url: https://doi.org/10.1109/lra.2026.3723334
solves:
- P-ipad-iterative-proposal-centric-end-to-end-autonomous-dr
uses:
- deformable-attention-sparse-sampling
- iterative-query-refinement
- minimum-over-n-loss
breaks_obstacle:
- dense-grid-quadratic-cost
- spurious-correlation-causal-confusion
- fixed-anchor-vocabulary-rigidity
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 6d2568f28720
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 63.81
  clarity_editor:
    role: eng-08
    exec_on: eng-06
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-19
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

- **What Was Getting In The Way:** Dense bird's-eye-view (BEV) grid features compute representations for every cell regardless of planning relevance, incurring quadratic computational cost and capturing spurious correlations with irrelevant scene elements that degrade planning performance and cause causal confusion [s:004].
- **What Changed:** The authors replaced the fixed dense BEV grid with a small set of sparse, learnable candidate future trajectories (proposals) and used the corner points of those proposals as the only anchor points for multi-view image feature sampling, making feature extraction planning-aware from the start [s:006][s:019].
- **What Moved:** iPad achieves state-of-the-art results on both NAVSIM and CARLA Bench2Drive benchmarks while being over 10× more computationally efficient than UniAD [s:010].
- **One-Sentence Insight:** Making planning the central organizing principle of the entire architecture—rather than a final-stage task on fixed features—simultaneously improves efficiency, planning quality, and multi-modal expressiveness [s:006].
- **The Trick:** An iterative predict–anchor–refine cycle where a BEV encoder (ProFormer) predicts candidate trajectories, uses their corner points as spatial anchors to sample image features, refines the queries, and repeats, converging on accurate plans with linear scaling in proposal count [s:006][s:019].
- **Counterfactual:** Without proposal-anchored attention, replacing ProFormer with standard BEVFormer that also predicts proposals at each iteration yields only limited gains because the image feature extraction process does not incorporate the predicted proposals [s:037].

## 1. What Was the Problem?

End-to-end autonomous driving systems aim to map raw sensor data directly to planning outputs, bypassing modular pipelines that suffer from information loss and error accumulation between decoupled components [s:003]. However, existing E2E approaches generate dense BEV grid features for every cell and then directly output a final plan from those features, which is computationally expensive and captures spurious correlations with irrelevant scene elements [s:004]. This dense grid approach leads to degraded planning performance and causal confusion, where the model latches onto features unrelated to the actual driving decision [s:004]. Additionally, most existing E2E methods generate deterministic plans, which can lead to unrealistic or suboptimal behaviors in inherently multi-modal driving environments where multiple valid actions exist [s:014]. Auxiliary tasks like object detection and occupancy prediction require dense, computationally expensive features and are poorly aligned with the ultimate planning objective, diverging from human driving intuition that prioritizes context directly relevant to the current decision [s:008][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck is architectural misalignment between feature extraction and planning. Dense BEV grid methods like UniAD, VAD, and ST-P3 generate high-resolution grid features from images and sequentially perform perception, prediction, and planning, but the high resolution required for accurate perception makes these methods computationally expensive [s:012]. The dense grid captures information for every cell regardless of whether it matters for the current planning decision, creating an information bottleneck where task-relevant signals compete with irrelevant scene content [s:007]. Sparse query-centric methods like SparseDrive and DriveTransformer avoid costly view transformations but still treat planning as a final-stage task built on fixed intermediate features rather than making planning the organizing principle [s:012][s:006]. Fixed anchor trajectory vocabularies used by methods like VADv2 and Hydra-MDP constrain expressiveness and adaptability because the anchor set cannot dynamically adjust to scene complexity [s:014]. Auxiliary tasks requiring dense features add computational overhead without improving planning alignment, since they model all objects rather than focusing on elements relevant to the current driving decision [s:013].

## 3. What Solution Worked

iPad places sparse, learnable candidate future trajectories (proposals) at the center of the entire architecture, unifying feature extraction, mapping, prediction, and planning around these proposals [s:009]. The key component is ProFormer, a proposal-centric BEV encoder that iteratively refines proposals through a predict–anchor–refine cycle: at each iteration, proposals are predicted from current BEV queries via an MLP, then proposal-anchored deformable self-attention captures interactions among proposals, followed by proposal-anchored deformable spatial cross-attention that aggregates multi-view image features using the four corner points of each proposal as anchors [s:019][s:020][s:021]. Two lightweight proposal-centric auxiliary tasks—mapping (predicting on-road/on-route probabilities per proposal) and prediction (forecasting future states of collision-relevant agents per proposal)—enhance planning quality with minimal computational overhead [s:008][s:026][s:027]. A learned scorer evaluates final proposals using max-pooled BEV proposal features fed through an MLP, selecting the highest-scored trajectory as the output plan [s:023]. The system scales linearly with proposal count rather than quadratically like dense BEV methods [s:007].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Scene Encoding:** Multi-view images pass through a backbone (e.g., ResNet-34) and neck to produce image feature maps; ego status (velocity, acceleration, commands) is encoded into a single ego feature vector via a linear layer [s:017].
2. **Proposal Initialization:** BEV proposal queries are initialized by adding ego features to learnable positional embeddings, creating N queries of shape N×T×C where each query corresponds to a candidate future trajectory of T future (x, y, heading) states [s:019].
3. **Iterative Refinement via ProFormer:** At each iteration k, an MLP predicts proposals P_k from current queries Q_k; proposal-anchored deformable self-attention then captures temporal dependencies and interactions among proposals using predicted positions as anchors [s:019]. Next, proposal-anchored deformable spatial cross-attention lifts each proposal's four corner points into 3D pillars, projects reference points onto image planes, and samples features from valid camera views to refine queries into Q_{k+1} [s:020][s:021].
4. **Weight Sharing Across Iterations:** Following autoregressive and diffusion model conventions, ProFormer shares weights across all K iterations, with a Minimum-over-N (MoN) loss supervising proposal prediction at each iteration using a discount factor λ that relaxes constraints for earlier iterations [s:022].
5. **Scoring:** Final BEV proposal queries Q_K are max-pooled over the temporal dimension and fed through an MLP to predict scores; the proposal with the highest score is selected as the output plan, trained with binary cross-entropy against ground-truth scores computed from safety, efficiency, and comfort sub-metrics [s:023].
6. **Proposal-Centric Auxiliary Tasks:** During training, a mapping task predicts on-road/on-route probabilities for each proposal's simulated states, and a prediction task forecasts future states of the first at-fault and likely-to-collide agents identified via log-replay simulation, both using MLPs on max-pooled BEV proposal features [s:026][s:027].
7. **Results:** iPad achieves state-of-the-art on NAVSIM (all metrics without lidar) and Bench2Drive (success rate and driving score without expert model distillation), with significantly reduced latency enabling real-time applications [s:031][s:036].

## 5. Concrete Walkthrough / Core Equation

Consider the Minimum-over-N (MoN) loss used to supervise proposal prediction at each iteration [s:022]. The MoN loss takes the minimum distance between any of the N predicted proposals and the expert trajectory, weighted by a discount factor λ raised to the iteration power. This encourages at least one proposal to converge toward the expert while allowing diversity among the others. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

# [d:toy_check] Toy setup: 3 proposals, T=2 timesteps, 3D states (x, y, heading)
expert = np.array([[1.0, 0.0, 0.0], [2.0, 0.0, 0.0]])  # expert trajectory
proposals = np.array([
    [[0.9, 0.1, 0.0], [1.9, 0.1, 0.0]],   # proposal 0: close to expert
    [[0.5, 0.5, 0.1], [1.0, 1.0, 0.2]],   # proposal 1: far off
    [[1.1, -0.1, 0.0], [2.1, -0.1, 0.0]], # proposal 2: close to expert
])  # shape (3, 2, 3)

# Compute L2 distance from each proposal to expert
dists = np.sqrt(np.sum((proposals - expert[None, :, :]) ** 2, axis=2))  # (3, 2)
# Sum over timesteps per proposal
per_proposal_dist = dists.sum(axis=1)  # (3,)
# Minimum over N proposals
mon_loss = per_proposal_dist.min()

# With discount factor lambda=0.8 at iteration k=2
lam = 0.8
k = 2
weighted_loss = (lam ** k) * mon_loss

# Verify: proposal 0 has smallest distance
assert per_proposal_dist[0] < per_proposal_dist[1]
assert per_proposal_dist[0] < per_proposal_dist[2]
# Verify: weighted loss equals lambda^k * min distance
expected_min = np.linalg.norm(proposals[0] - expert)  # Frobenius-style
assert abs(weighted_loss - (lam**k) * mon_loss) < 1e-10
```

The MoN loss ensures that at each iteration, the closest proposal to the expert trajectory drives the gradient, while the discount factor λ ∈ (0,1) gradually relaxes the constraint for earlier iterations, allowing the model to explore diverse proposals before converging [s:022].

## 6. Verification & Where It Breaks

The paper validates iPad on two complementary benchmarks: NAVSIM (open-loop with closed-loop metrics on real-world nuPlan data, 103k training / 12k test samples) and CARLA Bench2Drive (closed-loop simulation across 220 routes with safety-critical scenarios) [s:030][s:032]. On NAVSIM, iPad significantly outperforms prior works on all metrics without relying on lidar input, with high drivable area compliance underscoring effective extraction of planning-relevant map information and superior ego progress highlighting the expressiveness of multi-modal planning [s:031]. On Bench2Drive, iPad achieves state-of-the-art success rate and driving score without expert model distillation, with significantly reduced latency for real-time applications [s:036]. Ablation studies confirm that replacing ProFormer with standard BEVFormer (even with proposal prediction) yields limited gains, demonstrating that proposal-aware spatial cross-attention is the critical mechanism [s:037]. Replacing proposal-centric auxiliary tasks with standard Transfuser-style tasks degrades driving area compliance and collision metrics [s:038]. A clear power-law scaling trend is observed for PDM score with respect to proposal number, iteration count, and training data size [s:039]. The approach's reliance on proposal corner points as anchors means that extremely elongated or curved trajectories may require more corner points to adequately sample relevant image features, and the linear scaling with proposal count—while superior to quadratic dense methods—still imposes a practical ceiling on the number of proposals that can be refined in real-time [s:007][s:021].
