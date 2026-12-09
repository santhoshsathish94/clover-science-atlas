---
schema_version: '2.1'
id: ARXIV-2304.11277
kind: solved_problem
title: 'PyTorch FSDP: Experiences on Scaling Fully Sharded Data Parallel'
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by-nc-nd
source_sha256: eccd559309b5faf9f2ab612581fcfe7339855b2cf889cc5c0b013762768a513b
raw_observation:
  what_was_getting_in_the_way: Standard data parallelism requires every GPU to hold a full copy of model
    parameters, gradients, and optimizer states, which causes out-of-memory errors for models exceeding
    single-GPU capacity [s:015].
  what_changed: FSDP shards parameters across GPUs, materializes them on-demand unit-by-unit during computation,
    and immediately discards them afterward, keeping peak memory proportional to the sharded model size
    plus the largest single unit [s:021].
  what_moved: FSDP enables training models that previously caused OOM errors on 40GB GPUs, achieving near-linear
    TFLOPS scalability up to 512 A100 GPUs while matching DDP performance on smaller models [s:011].
one_sentence_insight: Sharding parameters and materializing them one unit at a time reduces peak memory
  from full model size to sharded size plus largest unit, enabling large model training without architectural
  changes.
the_trick: Flatten parameters within each FSDP unit into a single FlatParameter tensor, shard it evenly
  across ranks, and use NCCL's efficient AllGather/ReduceScatter collectives without additional copies
  [s:032]. Deferred initialization lets users create models on a fake device, recording operations for
  later replay unit-by-unit on real GPUs, so large models never need to be fully allocated on a single
  GPU [s:025].
counterfactual: Without unit-by-unit materialization, FSDP would need to keep all unsharded parameters
  in memory simultaneously, negating the memory savings and failing to support models larger than single-GPU
  capacity [s:021].
enabling_conditions:
- Models must be decomposable into FSDP units where each unit's parameter count fits within single-GPU
  memory [s:021]
- NCCL AllGather and ReduceScatter collectives must achieve high efficiency with large even-sized inputs
  (above ~33M elements) [s:031]
- GPU clusters must have high-bandwidth intra-machine interconnects to exploit hybrid sharding locality
  [s:008]
- PyTorch autograd engine must support deferred initialization and operation replay for fake-device model
  creation [s:025]
problem_structure:
  objects: Neural network model parameters partitioned into FSDP units, each unit's parameters flattened
    into a single FlatParameter tensor and sharded into equal chunks across ranks.
  unknown: The peak GPU memory allocation during training as a function of sharding factor, unit granularity,
    and model size, and the communication volume required to keep computation fed.
  constraints: Each FSDP unit must fit within single-GPU memory when fully materialized; sharding factor
    must evenly divide the flattened parameter tensor (padded if necessary); communication must exploit
    datacenter locality to avoid cross-host bottlenecks.
  objective: Minimize peak memory per GPU while maintaining near-linear TFLOPS scalability, subject to
    communication overhead staying within bandwidth budgets of the cluster interconnect topology.
  regime: Models with billions to trillions of parameters on clusters of up to 512 GPUs with 40–80GB memory
    per device, where full replication is infeasible.
  invariants: Peak memory equals sharded model size plus the largest single FSDP unit's full parameter
    count; gradient equivalence is maintained across all ranks through ReduceScatter/AllReduce composition
    regardless of sharding strategy.
failed_attempts:
- approach: DistributedDataParallel (DDP) full replication
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: DDP requires all model parameters, gradients, and optimizer states to fit in a single
    GPU's memory, making it inadequate for models exceeding device capacity and causing out-of-memory
    errors on every device for models with more than one billion parameters on 40GB GPUs [s:015].
  span: s:015
- approach: Pipeline parallelism
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Pipeline parallelism partitions models into stages but requires architectural modifications
    and limits models to sequential stage structures, creating significant adoption barriers for general
    model architectures [s:016].
  span: s:016
- approach: Tensor parallelism
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Tensor parallelism shards parameters but requires inserting remote computation calls
    into model code, creating adoption obstacles because users must modify their model code to accommodate
    distributed execution [s:016].
  span: s:016
- approach: Prior PyTorch distributed features requiring full model materialization
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior PyTorch distributed features like DDP required full model materialization on one
    device, but large models cannot even be initialized efficiently on a single GPU, breaking down before
    training can begin [s:007].
  span: s:007
operator_interface:
  requires:
  - A composite system decomposable into independently processable units whose internal parameters can
    be coalesced into a single contiguous buffer
  - A communication substrate supporting efficient collective gather and scatter primitives with bandwidth
    proportional to payload size
  - A unit granularity fine enough that the largest single unit fits within the per-node capacity budget
  produces:
  - Peak memory bounded by (total payload / sharding factor) + max(single-unit payload), enabling processing
    of systems exceeding single-node capacity
  - Near-linear throughput scalability with increasing node count when communication is overlapped with
    computation
  conflicts_with:
  - When any single indivisible unit exceeds per-node capacity, the operator cannot reduce peak memory
    below that unit's size
  - When unit count is very large and unit size is very small, collective launch overhead dominates and
    communication efficiency degrades
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  scale_hierarchy_or_partition: 'Two-level partition: (1) the composite system is partitioned into independently
    managed units of tunable granularity; (2) each unit''s flattened parameter buffer is partitioned into
    equal shards distributed across nodes, with a configurable sharding factor controlling the memory-vs-communication
    trade-off along a continuum from full replication (factor=1) to full sharding (factor=world_size).

    '
  abstract_form: 'Partition a composite system into independently processable units, shard each unit''s
    state evenly across distributed nodes, materialize one unit at a time on demand for computation, then
    immediately discard the materialized form—keeping peak memory proportional to (total state / sharding
    factor) + max(single-unit state).

    '
  before_state: 'Every node holds a full replica of the entire composite system''s state (parameters,
    gradients, optimizer buffers), requiring total memory proportional to the full system size per node.

    '
  obstacle: 'The full system state exceeds single-node memory capacity, making full-replica storage infeasible;
    alternative partitioning schemes (pipeline, tensor) require architectural restructuring or intrusive
    code modifications that create adoption barriers.

    '
  transformation: '(1) Decompose the composite system into units; (2) flatten each unit''s parameters
    into a single contiguous buffer padded for divisibility; (3) shard each buffer into equal chunks,
    one per node; (4) before processing a unit, gather all shards via collective communication to materialize
    the full unit; (5) process the unit; (6) immediately free the materialized form, reverting to sharded
    state; (7) overlap gather/scatter communication with computation of other units via prefetching and
    operation reordering.

    '
  invariant_exploited: 'The composite system''s computation is local to each unit—no inter-unit state
    is needed during a single unit''s forward or backward pass—so only one unit''s full state must be
    resident at any instant, while all other units remain in their sharded (1/F) form.

    '
  cost_paid: 'Full sharding incurs 1.5× the communication volume of gradient-only AllReduce (AllGather
    for parameters + ReduceScatter for gradients vs. AllReduce for gradients alone). Communication efficiency
    degrades when individual AllGather payloads fall below ~33M elements due to launch overhead dominance.
    Finer unit granularity reduces peak memory but increases the number of collective calls.

    '
  preconditions:
  - The composite system must be decomposable into units whose individual state fits within per-node memory
    capacity
  - A collective communication substrate (e.g., NCCL) with efficient AllGather and ReduceScatter primitives
    must be available
  - Unit boundaries must be chosen so that no single unit exceeds the per-node memory budget
  failure_modes:
  - A single indivisible unit larger than per-node memory capacity causes out-of-memory even under full
    sharding
  - Very fine-grained units produce small AllGather payloads where communication launch overhead dominates,
    collapsing throughput
  - Full sharding across low-bandwidth inter-node links without hybrid locality-aware grouping saturates
    network bandwidth, negating computation overlap benefits
sources:
- id: ARXIV-2304.11277
  title: 'PyTorch FSDP: Experiences on Scaling Fully Sharded Data Parallel'
  url: https://doi.org/10.14778/3611540.3611569
solves:
- P-pytorch-fsdp-experiences-on-scaling-fully-sharded-data-p
uses:
- memory-bound-scalability-of-pairwise-computation
breaks_obstacle:
- full-replica-memory-capacity-wall
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: b73710700fd5
  domain_engineer:
    role: eng-01
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.51
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-04
    box: BoxB
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-05
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-19
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** Standard data parallelism requires every GPU to hold a full copy of model parameters, gradients, and optimizer states, which causes out-of-memory errors for models exceeding single-GPU capacity [s:015].
- **What Changed:** FSDP shards parameters across GPUs, materializes them on-demand unit-by-unit during computation, and immediately discards them afterward, keeping peak memory proportional to the sharded model size plus the largest single unit [s:021].
- **What Moved:** FSDP enables training models that previously caused OOM errors on 40GB GPUs, achieving near-linear TFLOPS scalability up to 512 A100 GPUs while matching DDP performance on smaller models [s:011].
- **One-Sentence Insight:** Sharding parameters and materializing them one unit at a time reduces peak memory from full model size to sharded size plus largest unit, enabling large model training without architectural changes [s:021].
- **The Trick:** Flatten parameters within each FSDP unit into a single `FlatParameter` tensor, shard it evenly across ranks, and use NCCL's efficient AllGather/ReduceScatter collectives without additional copies [s:032].
- **Counterfactual:** Without unit-by-unit materialization, FSDP would need to keep all unsharded parameters in memory simultaneously, negating the memory savings and failing to support models larger than single-GPU capacity [s:021].

## 1. What Was the Problem?
Large neural network models (e.g., GPT-3 with 175 billion parameters, recommendation models exceeding 1 trillion parameters) require distributed training across multiple GPUs, but existing approaches create a technical barrier for the wider community [s:004]. DistributedDataParallel (DDP) replicates the entire model on each device and synchronizes gradients via AllReduce, which works well for small models but fails when parameters, gradients, and optimizer states exceed single-GPU memory [s:015]. For models with more than one billion parameters on 40GB GPUs, DDP encounters out-of-memory errors on every device [s:015]. Pipeline parallelism partitions models into stages but requires architectural modifications and limits models to sequential stage structures [s:016]. Tensor parallelism shards parameters but requires inserting remote computation calls into model code, creating adoption obstacles [s:016]. The community needed an industry-grade solution that scales to large models while maintaining simple user experience similar to local training [s:002].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
DDP's fundamental limitation is that it requires all model parameters, gradients, and optimizer states to fit in a single GPU's memory, making it inadequate for models exceeding device capacity [s:015]. Pipeline and tensor parallelism approaches either constrain model architecture to specific stage structures or require users to modify their model code to insert remote computations, which poses significant adoption barriers [s:016]. Many industrial training infrastructures only support the single-program multi-data paradigm, necessitating simpler entry points for large models [s:016]. Prior PyTorch distributed features like DDP required full model materialization on one device, but large models cannot even be initialized efficiently on a single GPU [s:007]. The challenge extends beyond memory: hardware heterogeneity in GPU clusters (high-bandwidth intra-machine interconnects versus low-bandwidth inter-machine mesh) requires careful communication optimization [s:008]. Memory planning becomes critical when operating near GPU capacity, as frequent defragmentations significantly slow training [s:009].

## 3. What Solution Worked
FSDP decomposes models into smaller units, flattens and shards parameters within each unit, and materializes them on-demand before computation while keeping them sharded otherwise [s:006]. The system introduces deferred initialization: users create models on a "fake" device, record all initialization operations, then replay them unit-by-unit on real GPUs, enabling large model creation without allocating GPU memory upfront [s:025]. FSDP organizes parameters within each unit into `FlatParameter` tensors that coalesce communications and shard evenly across ranks, enabling efficient NCCL AllGather and ReduceScatter operations without additional copies [s:032]. The framework provides configurable sharding strategies: full sharding (factor equals world size) minimizes memory but maximizes communication, while hybrid sharding (factor between 1 and world size) balances memory savings with throughput by exploiting datacenter locality [s:027]. FSDP overlaps communication with computation through operation reordering and parameter prefetching, squeezing out bubbles that would otherwise block execution [s:010].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Deferred initialization** allows users to instantiate models on a fake device without GPU memory allocation, recording all operations for later replay on real GPUs unit-by-unit [s:025].
2. **FlatParameter construction** concatenates flattened parameters within each FSDP unit, pads to achieve divisibility by the sharding factor, and divides into equal chunks assigned one per rank [s:032].
3. **On-demand materialization** gathers parameter shards via AllGather before computation, executes the local computation, then immediately frees the unsharded parameters to reduce peak memory [s:022].
4. **Gradient reduction** uses ReduceScatter within sharded groups followed by AllReduce within replicated groups for hybrid sharding, exploiting datacenter locality to reduce cross-host traffic [s:036].
5. **Communication optimization** leverages NCCL's efficient AllGather/ReduceScatter with even input sizes and batches communications to avoid launch overhead, achieving highest efficiency with large even-sized inputs [s:030].
6. **Memory-throughput trade-off** is controlled by FSDP unit granularity: finer-grained units decrease peak memory (proportional to max unit size) but increase collective count, while coarser units reduce communication overhead [s:034].
7. **Hybrid sharding** maps device mesh to datacenter layout, setting sharding factor F = W/G to limit AllGather/ReduceScatter within hosts while creating replication groups across hosts, reducing cross-host traffic to 2M(W-1)/(GW) versus full sharding's 3M(W-1)/W [s:038].

## 5. Concrete Walkthrough / Core Equation
Consider a model with 3 FSDP units containing 4, 6, and 2 parameters respectively, with sharding factor F=2 across 2 GPUs [d:toy_check]. The peak parameter memory is O(Σ(ψᵢ/F) + max(ψᵢ)) = O((4+6+2)/2 + max(4,6,2)) = O(6 + 6) = O(12) elements, versus O(12) for full replication [s:034]. Each GPU holds 2+3+1=6 sharded parameters at rest. During forward pass, GPU 0 materializes unit 1 (4 elements), computes, then frees it before materializing unit 2 (6 elements), keeping peak at 6+6=12 elements [s:022].

```python
# [d:toy_check]
import numpy as np

# Model with 3 units: 4, 6, 2 parameters
unit_sizes = np.array([4, 6, 2])
F = 2  # sharding factor

# Sharded memory per GPU (resting state)
sharded_memory = np.sum(unit_sizes) // F
print(f"Sharded memory: {sharded_memory}")

# Peak memory: sharded + largest unsharded unit
peak_memory = sharded_memory + np.max(unit_sizes)
print(f"Peak memory: {peak_memory}")

# Full replication memory
full_memory = np.sum(unit_sizes)
print(f"Full replication: {full_memory}")

# Verify peak <= full (FSDP saves memory when max_unit < full/2)
assert peak_memory <= full_memory, "FSDP peak exceeds full replication"
assert peak_memory == 12, f"Expected peak 12, got {peak_memory}"
assert sharded_memory == 6, f"Expected sharded 6, got {sharded_memory}"
```

## 6. Verification & Where It Breaks
FSDP was evaluated on various models including popular language models and recommendation system models, utilizing up to 512 80GB A100 GPUs, achieving similar performance to DDP on small models and facilitating significantly larger models with near-linear scalability in TFLOPS [s:011]. The approach builds on PyTorch's autograd engine rather than hacking around it, automatically handling unconventional cases such as when not all parameters are used in the forward pass [s:040]. FSDP's memory requirement is proportional to the sharded model size plus the largest fully-materialized FSDP unit, meaning peak memory is determined by max(ψᵢ) across all units [s:034]. The system breaks down when individual FSDP units exceed single-GPU capacity, requiring users to decompose models into smaller units [s:021]. Communication efficiency degrades rapidly when AllGather size decreases below 33M elements, as launch overhead dominates [s:031]. Full sharding incurs 1.5x communication overhead and volume over DDP when using bandwidth-optimal ring algorithms, making hybrid sharding preferable for medium-sized models that don't fully utilize accelerator memory under full sharding [s:028].
