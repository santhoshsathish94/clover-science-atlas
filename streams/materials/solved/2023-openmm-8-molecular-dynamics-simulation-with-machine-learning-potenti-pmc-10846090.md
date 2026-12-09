---
schema_version: '2.1'
id: PMC-10846090
kind: solved_problem
title: 'OpenMM 8: Molecular Dynamics Simulation with Machine Learning Potentials'
year: 2023
streams:
- materials
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 108f556bcb331f39d0f0a2eebb948da9ada8f1e589d81582c23fc85e1af654e7
one_sentence_insight: OpenMM 8 embeds arbitrary PyTorch machine learning potentials directly into a production
  MD engine via TorchForce, while optimized CUDA kernels in NNPOps deliver a 5.7× speedup that makes hybrid
  ML/MM simulations practical.
the_trick: 'A three-layer software stack separates concerns cleanly: OpenMM-Torch provides a generic TorchForce
  class that wraps any PyTorch model and computes forces by automatic backpropagation, OpenMM-ML offers
  a high-level convenience layer for pretrained potentials with automatic hybrid ML/MM setup, and NNPOps
  supplies hand-tuned CUDA kernels for the three bottleneck operations (symmetry functions, neighbor lists,
  PME electrostatics). The hybrid ML/MM strategy then confines the expensive MLP to a small ligand region
  (53 atoms) while the remaining 134,046 atoms use a fast classical force field, so accuracy gains come
  at only a 2.7× cost increase over fully classical simulation.'
counterfactual: Without the NNPOps CUDA optimizations, ANI-2x ensemble simulations would run at only 9.8
  ns/day instead of 56 ns/day, making even small-ligand ML/MM simulations prohibitively slow for real-world
  drug-discovery timelines. Without the layered TorchForce/OpenMM-ML abstraction, each new MLP architecture
  would require bespoke integration code, preventing the plug-and-play usability that drives adoption.
enabling_conditions:
- PyTorch's automatic differentiation provides forces from energy gradients without manual derivation
- TorchScript compilation enables GPU-accelerated inference of arbitrary user-supplied models
- CUDA kernel optimization for symmetry functions, neighbor lists, and PME electrostatics reduces MLP
  overhead by 5.7×
- Hybrid ML/MM mechanical embedding confines expensive MLP evaluation to a small atom subset
- Pretrained ANI-1ccx and ANI-2x potentials are available for immediate use without custom training
problem_structure:
  objects: Atomic configurations (positions, velocities, element types) of a solvated macromolecular system
    containing a small quantum-critical region (e.g., a 53-atom ligand) embedded in a large classical
    environment (e.g., 134,046 atoms).
  unknown: The potential energy surface and resulting forces for the quantum-critical region, approximated
    by a machine learning potential trained on quantum chemistry data, while the remainder is described
    by a classical force field.
  constraints: The MLP must produce forces consistent with energy gradients (conservative forces), must
    handle periodic boundary conditions, and must interface with existing MD integrators. Pretrained potentials
    are limited to four-to-seven elements and cannot handle charged molecules. Mechanical embedding (not
    electrostatic) couples the ML and MM regions.
  objective: Minimize wall-clock simulation cost per nanosecond of trajectory while maintaining force
    accuracy approaching quantum chemistry level for the critical region, subject to the constraint that
    the full system remains physically sensible at the ML/MM boundary.
  regime: Large solvated biomolecular systems (10⁴–10⁵ atoms) at physiological conditions, where the quantum-critical
    region is a small subset (10¹–10² atoms) and the simulation must run for microseconds or longer.
  invariants: Total energy conservation under NVE dynamics, momentum conservation, and consistency of
    the hybrid energy decomposition (E_total = E_ML + E_MM + E_embedding) across the ML/MM boundary.
failed_attempts:
- approach: Direct use of unoptimized TorchANI for ANI-2x inference in a production MD engine
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The standard TorchANI implementation achieved only 9.8 ns/day for a 53-atom ligand in
    a 134,099-atom system, making MLP-based simulations orders of magnitude slower than classical force
    fields and impractical for macromolecular systems.
  span: s:040
- approach: Using pretrained MLPs alone (without hybrid ML/MM) for full macromolecular systems
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: MLPs remain orders of magnitude slower than classical force fields, making them impractical
    for simulating macromolecules or other large systems on their own; even 53 atoms with ANI-2x cost
    more than 134,046 atoms with Amber14.
  span: s:007
- approach: Relying on existing pretrained potentials (ANI-1ccx, ANI-2x) for general drug-like molecules
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ANI-2x supports only seven elements and ANI-1ccx only four, and neither can handle charged
    molecules, leaving most biologically relevant drug-like systems outside their coverage.
  span: s:014
- approach: Absence of a standard integration pathway for diverse MLP architectures into production MD
    engines
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: MLP architectures are diverse and rapidly evolving, yet there was no standard, flexible
    way to plug them into a widely used MD engine, forcing custom integration for each new model.
  span: s:006
operator_interface:
  requires:
  - A trained neural network model that maps a discrete set of indexed entities to a scalar energy (or
    equivalent) function
  - A partitioning of the system into a high-cost region (neural model) and a low-cost region (analytic
    model) with a well-defined boundary
  - Optimized low-level kernels for the bottleneck operations of the neural model on the target hardware
  produces:
  - A unified simulation engine where both high-cost and low-cost models are invoked through a single
    interface with automatic force computation
  - A throughput within a small constant factor of the low-cost baseline, despite the high-cost model
    being orders of magnitude more expensive per entity
  conflicts_with:
  - Systems where the high-cost region cannot be spatially localized (e.g., long-range correlated interactions
    spanning the entire domain)
  - Neural models whose element or entity-type coverage does not span the full system composition
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a large system into a small high-fidelity region and a large low-fidelity
    region, embed a learned surrogate model into the high-fidelity region via a unified computational
    interface, and accelerate bottleneck operations with hardware-optimized kernels to achieve near-baseline
    throughput.

    '
  before_state: 'A large system of N entities where accurate modeling of a small subset (k << N) requires
    an expensive learned function, but no practical integration pathway exists between the learned function
    and the fast analytic model governing the remaining N−k entities.

    '
  obstacle: 'The learned function is orders of magnitude slower per entity than the analytic model, and
    no standard interface exists to compose the two into a single simulation loop; naive integration makes
    even small high-fidelity regions prohibitively slow.

    '
  transformation: '(1) Partition the system into high-cost (k entities) and low-cost (N−k entities) regions
    with mechanical embedding at the boundary. (2) Embed the learned model into the high-cost region via
    an automatic-differentiation interface that computes forces from a scalar energy function. (3) Fuse
    bottleneck operations of the learned model into hardware-optimized kernels. (4) Optionally reduce
    ensemble size to trade accuracy for throughput.

    '
  invariant_exploited: 'Spatial locality of interactions: the expensive learned model is needed only for
    a small fraction of entities, and the cost of the low-cost model scales linearly with entity count,
    so the total wall-clock time is dominated by the high-cost region''s per-entity cost times k, not
    N.

    '
  cost_paid: '(1) Accuracy loss from mechanical (rather than electrostatic) embedding at the region boundary.
    (2) Accuracy loss from ensemble reduction (single model vs. full ensemble). (3) Residual throughput
    penalty of ~2.7× relative to fully analytic simulation. (4) Element/type coverage limited to the training
    distribution of the learned model.

    '
  preconditions:
  - The expensive learned model must be differentiable end-to-end so that forces can be obtained by automatic
    backpropagation of a scalar energy.
  - The system must admit a clean spatial partition into high-cost and low-cost regions with a well-defined
    boundary.
  - Hardware-optimized kernels must exist for the dominant bottleneck operations of the learned model
    on the target hardware.
  - The learned model's training distribution must cover the entity types present in the high-cost region.
  failure_modes:
  - If the high-cost region is not spatially localizable (e.g., long-range electronic correlations), the
    partition strategy fails and the entire system must use the expensive model, making simulation intractable.
  - If the learned model's entity-type coverage is narrower than the system's composition, the hybrid
    setup cannot be constructed without imputation or substitution heuristics.
  - Mechanical embedding at the region boundary introduces systematic errors in electrostatic-dominated
    regimes; electrostatic embedding would require the learned model to also predict partial charges,
    which may not be available.
  - Ensemble reduction below a critical model count degrades accuracy beyond acceptable tolerance for
    the target observable.
sources:
- id: PMC-10846090
  title: 'OpenMM 8: Molecular Dynamics Simulation with Machine Learning Potentials'
  url: https://doi.org/10.1021/acs.jpcb.3c06662
solves:
- P-openmm-8-molecular-dynamics-simulation-with-machine-lear
uses:
- amortized-neural-inference
- divide-and-conquer-multiscale-partitioning
- cuda-kernel-fusion-for-bottleneck-ops
breaks_obstacle:
- ml-potential-integration-barrier
- ml-inference-throughput-bottleneck
- hybrid-accuracy-cost-tradeoff
depends_on: []
combines_with:
- W2120145199
- ARXIV-2410.12771
provenance:
  domain_engineer:
    role: eng-05
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 60.0
  clarity_editor:
    role: eng-08
    exec_on: eng-07
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-07
    box: BoxB
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-11
    box: BoxC
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-02
    box: BoxA
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** OpenMM 8 makes machine learning potentials as easy to use as conventional force fields in production molecular dynamics by embedding arbitrary PyTorch models directly into the simulation engine via the `TorchForce` class, while optimized CUDA kernels in `NNPOps` deliver a 5.7× speedup over the standard TorchANI implementation [s:010][s:028].
- **The Trick:** The key trick is a layered software stack — `OpenMM-Torch` for arbitrary PyTorch model embedding and `OpenMM-ML` for pretrained-potential convenience — combined with hybrid ML/MM simulations where only a small region (e.g., a 53-atom ligand) uses the expensive MLP while the remaining 134,046 atoms use a fast classical force field, making accuracy gains practical at only a modest cost increase [s:009][s:012][s:013][s:029].
- **Counterfactual:** Without the NNPOps CUDA optimizations, ANI-2x ensemble simulations would run at only 9.8 ns/day instead of 56 ns/day, making even small-ligand ML/MM simulations prohibitively slow for real-world use [s:040][s:028].

## 1. What Was the Problem?
Molecular simulation faces a persistent accuracy–cost tradeoff: classical force fields are fast but less accurate, while high-level quantum chemistry (QC) methods are accurate but orders of magnitude too slow for anything beyond tiny systems [s:003][s:005]. Machine learning potentials (MLPs) promise an intermediate — approaching QC accuracy at a cost between QC and classical force fields — but integrating them into production simulation toolkits has been difficult [s:005]. Existing MLP architectures are diverse and rapidly evolving, yet there is no standard, flexible way to plug them into a widely used MD engine [s:006]. Furthermore, MLPs remain orders of magnitude slower than classical force fields, making them impractical for macromolecular systems without a hybrid strategy [s:007]. OpenMM 8 was built to solve all of these integration, performance, and usability barriers simultaneously [s:004][s:009].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core bottleneck was not the absence of accurate MLPs but the absence of a practical integration pathway into production MD engines [s:004]. MLPs are still orders of magnitude slower than most force fields, which makes them impractical for simulating macromolecules or other large systems on their own [s:007]. Even when hybrid ML/MM approaches are used, raw MLP inference is slow: the standard TorchANI implementation of ANI-2x achieved only 9.8 ns/day for a 53-atom ligand in a 134,099-atom solvated protein system [s:040]. Without optimized CUDA kernels for bottleneck operations — such as computing atom-centered symmetry functions, building neighbor lists, and computing electrostatic interactions with Particle Mesh Ewald — the overhead of MLP evaluation dominates wall-clock time [s:016]. Additionally, pretrained general-purpose MLPs were scarce and limited in element coverage (ANI-2x supports only seven elements; ANI-1ccx only four) and could not handle charged molecules [s:014].

## 3. What Solution Worked
OpenMM 8 introduced a three-layer solution: (1) the `OpenMM-Torch` module with the `TorchForce` class, which lets arbitrary PyTorch models compute forces and energies inside a running simulation, with forces obtained automatically via backpropagation [s:010][s:011]; (2) the `OpenMM-ML` module, which provides a high-level interface for running simulations with pretrained potentials (ANI-1ccx, ANI-2x) as easily as conventional force fields, including automatic setup of hybrid ML/MM systems with mechanical embedding [s:012][s:013]; and (3) the `NNPOps` module with optimized CUDA kernels for bottleneck MLP operations, yielding a 5.7× speedup over TorchANI [s:016][s:028]. Together these allow a user to simulate a 53-atom ligand with ANI-2x (single model, NNPOps) at 105 ns/day — only 2.7× slower than a fully classical simulation at the same 2 fs step size [s:028][s:040].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **PyTorch embedding via `TorchForce`:** Users supply any PyTorch model that takes atomic positions and returns potential energy; forces are computed by automatic backpropagation, and the model is compiled to TorchScript for GPU execution [s:010][s:011].
2. **Pretrained-potential convenience layer:** `OpenMM-ML` wraps pretrained MLPs (ANI-1ccx, ANI-2x) so that given a `Topology` object, a full simulation is set up with a few lines of code, making MLPs as simple to use as conventional force fields [s:012].
3. **Hybrid ML/MM setup:** Users specify which atoms to model with ML and which with a classical force field; mechanical embedding between the two regions is handled automatically [s:013].
4. **CUDA kernel optimization (`NNPOps`):** Optimized kernels for atom-centered symmetry functions, neighbor lists, and PME electrostatics accelerate ANI-2x by 5.7× over TorchANI (9.8 → 56 ns/day for the ensemble) [s:016][s:028][s:040].
5. **Single-model ensemble reduction:** Using one of eight ANI-2x models instead of the full ensemble adds another 1.9× speedup (56 → 105 ns/day), trading a small accuracy loss for speed [s:025][s:028][s:040].
6. **Demonstration on GFP chromophore:** An equivariant transformer (TorchMD-NET) trained on AIMD/AI-PIMD data achieved a test-set force RMSE of 45.7 meV/Å and reproduced RDFs and dihedral distributions within AIMD error bars, at a 1517× speedup over DFT force evaluation [s:032][s:035].

## 5. Concrete Walkthrough / Core Equation
The paper reports that NNPOps is faster than TorchANI by a factor of 5.7, and that using a single model instead of the full eight-model ensemble improves speed by another factor of 1.9 [s:028]. We can verify the combined speedup factor and the resulting ratio to classical simulation using the exact benchmark numbers from Table 3 [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Exact benchmark numbers from Table 3 [s:040]
speed_torchani_ensemble = 9.8    # ns/day
speed_nnpops_ensemble   = 56     # ns/day
speed_nnpops_single     = 105    # ns/day
speed_openff_2fs        = 281    # ns/day

# Verify NNPOps speedup factor over TorchANI (paper says 5.7)
speedup_nnpops = speed_nnpops_ensemble / speed_torchani_ensemble
assert abs(speedup_nnpops - 5.7) < 0.1, f"NNPOps speedup: {speedup_nnpops:.1f}"

# Verify single-model speedup factor (paper says 1.9)
speedup_single = speed_nnpops_single / speed_nnpops_ensemble
assert abs(speedup_single - 1.9) < 0.1, f"Single-model speedup: {speedup_single:.1f}"

# Verify combined ratio to classical at 2 fs (paper says 2.7x slower)
ratio_to_classical = speed_openff_2fs / speed_nnpops_single
assert abs(ratio_to_classical - 2.7) < 0.1, f"Ratio to classical: {ratio_to_classical:.1f}"

print("All benchmark ratios verified.")
```

The combined effect: ANI-2x single-model with NNPOps runs at 105 ns/day, only 2.7× slower than OpenFF at 281 ns/day, making ML/MM simulations of protein–ligand systems practical [s:028][s:040].

## 6. Verification & Where It Breaks
The GFP chromophore demonstration validates the MLP against AIMD: oxygen–oxygen radial distribution functions and dihedral angle distributions (ɸI, ɸP) agree within ±1 standard deviation across 10 independent AIMD trajectories [s:035]. The equivariant transformer achieved a test-set force RMSE of 45.7 meV/Å [s:032]. However, the current pretrained potentials (ANI-1ccx, ANI-2x) are limited to a small set of elements (four to seven) and do not support charged molecules [s:014]. The hybrid ML/MM approach currently uses mechanical embedding rather than electrostatic embedding, which is less accurate; electrostatic embedding would require ML models that predict atomic partial charges in addition to energy [s:037]. The benchmarks were run at only 2 fs time steps without bond constraints on the ligand; using larger time steps with constraints could further improve speed but requires careful validation of constrained bond lengths on MLP results [s:026][s:028]. Finally, MLPs remain orders of magnitude slower than classical force fields — simulating just 53 atoms with ANI-2x costs more than simulating the other 134,046 atoms with Amber14 [s:029].
