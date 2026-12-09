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
one_sentence_insight: OpenMM 8 embeds arbitrary PyTorch machine learning potentials
  into molecular dynamics via TorchForce and accelerates them with optimized CUDA
  kernels, achieving a 5.7× speedup that makes hybrid ML/MM simulations practical.
the_trick: 'A layered architecture separates concerns: OpenMM-Torch provides a generic
  TorchForce class that wraps any PyTorch model and computes forces via automatic
  backpropagation, while OpenMM-ML offers a high-level interface for pretrained potentials.
  The NNPOps module then replaces bottleneck PyTorch operations—symmetry functions,
  neighbor lists, PME electrostatics—with hand-tuned CUDA kernels, yielding a 5.7×
  speedup over standard TorchANI.'
counterfactual: Without the CUDA-optimized NNPOps kernels and the layered TorchForce/OpenMM-ML
  architecture, MLPs would remain orders of magnitude slower than classical force
  fields, making production-scale ML/MM simulations of macromolecules entirely impractical.
  Researchers would continue building custom, unoptimized pipelines with no standardized
  interface for embedding PyTorch models into mainstream MD workflows.
enabling_conditions:
- PyTorch adopted as the standard ML framework with TorchScript compilation support
  for model portability
- CUDA-optimized kernels (NNPOps) for bottleneck operations including symmetry functions,
  neighbor lists, and PME electrostatics
- Layered software architecture separating generic model integration (OpenMM-Torch)
  from pretrained potential convenience (OpenMM-ML)
- Hybrid ML/MM mechanical embedding that restricts expensive MLP evaluation to a small
  subsystem while the rest uses a classical force field
- Large training datasets (e.g., SPICE) covering sufficient elements and charge states
  to train general-purpose pretrained potentials
problem_structure:
  objects: Atomic configurations (positions, elements, charges) of molecular systems
    ranging from small molecules to macromolecular assemblies (>134,000 atoms), parameterized
    by PyTorch neural network models or classical force-field terms.
  unknown: The potential energy surface and resulting forces on each atom as a function
    of nuclear positions, at quantum-chemistry-level accuracy but at near-classical
    computational cost.
  constraints: 'MLPs must be compilable to TorchScript; pretrained potentials are
    limited to specific element sets (ANI-2x: 7 elements, ANI-1ccx: 4 elements) and
    cannot handle charged molecules; hybrid ML/MM uses mechanical embedding only,
    not electrostatic embedding.'
  objective: Minimize the wall-clock cost per nanosecond of simulated trajectory while
    maintaining force accuracy (RMSE in meV/Å) comparable to the quantum chemistry
    method used for training data.
  regime: Production-scale molecular dynamics with systems of 50–135,000+ atoms at
    2–4 fs timesteps, where MLP cost must be amortized against classical force-field
    cost for the surrounding environment.
  invariants: Total system topology (atom identities, bonds) remains fixed during
    simulation; mechanical embedding boundary between ML and MM regions is user-specified
    and held constant; energy conservation is maintained by the underlying MD integrator
    regardless of force source.
failed_attempts:
- approach: Custom researcher-built MLP simulation pipelines without integration into
    mainstream MD packages
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: MLPs remained orders of magnitude slower than classical force fields,
    and custom pipelines lacked the performance optimizations—GPU acceleration, efficient
    integrators, enhanced sampling—that packages like OpenMM already provided, making
    them impractical for macromolecular or production-scale simulations.
  span: s:007
- approach: Direct use of PyTorch models in MD without a standardized embedding interface
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: No major MD package provided a native way to embed PyTorch models
    into simulations, so model developers could not easily test architectures in realistic
    settings and end users could not easily adopt pretrained potentials, despite PyTorch
    being the standard ML framework in the community.
  span: s:010
- approach: Pretrained MLPs like ANI-1ccx and ANI-2x used as general-purpose potentials
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: ANI-2x supports only seven elements and ANI-1ccx only four, and neither
    supports charged molecules, severely restricting their applicability to real chemical
    systems that commonly involve more elements and charged species.
  span: s:014
operator_interface:
  requires:
  - A trained neural network model mapping local structural descriptors to scalar
    potential energy
  - A partition of the system into a high-accuracy (ML) subsystem and a low-accuracy
    (classical) environment
  - GPU hardware with CUDA-capable kernels for the neural inference bottleneck operations
  produces:
  - Hybrid MD trajectories where the high-accuracy subsystem evolves under a learned
    potential while the environment evolves under a fast approximate potential, at
    a total cost within a small constant factor of the fully approximate simulation
  - A standardized interface allowing arbitrary neural architectures to be swapped
    in without modifying the simulation engine
  conflicts_with:
  - Systems where the high-accuracy subsystem is too large relative to the environment,
    causing the constant-factor overhead to dominate total wall-clock time
  - Scenarios requiring electrostatic embedding between ML and classical regions (mechanical
    embedding only)
operator_card:
  operator_class: divide_and_conquer_or_multiscale
  abstract_form: 'Partition a large computational domain into a high-fidelity subsystem
    and a low-fidelity environment, evaluate the expensive model only on the small
    subsystem while the cheap model handles the remainder, and couple both through
    a shared interface to achieve near-fidelity accuracy at near-cheap cost.

    '
  before_state: 'A large system whose full high-fidelity simulation is computationally
    intractable, and a small subsystem requiring higher accuracy than the available
    fast model can provide.

    '
  obstacle: 'The high-fidelity model is orders of magnitude slower than the low-fidelity
    model, making full-domain high-fidelity simulation infeasible; additionally, no
    standardized interface exists to embed the high-fidelity model into the simulation
    workflow alongside the low-fidelity model.

    '
  transformation: '(1) Partition the domain into a small high-accuracy region and
    a large low-accuracy region. (2) Embed an arbitrary learned model into the simulation
    engine via a unified force-computation interface (automatic differentiation for
    forces from a scalar energy model). (3) Apply optimized GPU kernels to the bottleneck
    operations of the learned model (symmetry functions, neighbor lists, electrostatics)
    to reduce its per-step cost. (4) Couple the two regions through mechanical embedding,
    handling boundary interactions automatically.

    '
  invariant_exploited: 'Spatial locality of interactions: the high-fidelity model''s
    accuracy is needed only where the physics is most sensitive (e.g., a reactive
    site), while the remainder of the system is adequately described by the low-fidelity
    model, so the total error is dominated by the low-fidelity region''s error, not
    the partition boundary.

    '
  cost_paid: 'A constant-factor slowdown (≈2.7× at matched integration step size)
    relative to a fully low-fidelity simulation, proportional to the ratio of the
    high-fidelity model''s per-step cost to the low-fidelity model''s per-step cost
    on the high-accuracy subsystem; additionally, the learned model must be trained
    on domain-specific data, and the mechanical embedding (without electrostatic embedding)
    introduces a systematic accuracy gap at the region boundary.

    '
  preconditions:
  - A trained neural network model exists for the high-accuracy subsystem, covering
    the relevant chemical elements and charge states
  - The high-accuracy subsystem is small enough relative to the full system that its
    per-step cost, even after GPU optimization, remains a small constant factor of
    the total simulation cost
  - The low-fidelity model provides a reasonable description of the environment far
    from the high-accuracy subsystem
  - The neural model is compilable to a portable intermediate representation (e.g.,
    TorchScript) for deployment in the simulation engine
  failure_modes:
  - If the high-accuracy subsystem is too large, the constant-factor overhead grows
    and the simulation becomes slower than a full high-fidelity run, negating the
    benefit
  - If the learned model's training distribution does not cover the conformational
    or chemical space explored during simulation, forces become inaccurate and the
    trajectory diverges
  - Mechanical embedding at the region boundary lacks electrostatic polarization transfer,
    introducing systematic errors when charge redistribution across the boundary is
    significant
  - The learned model may not support all elements or charge states present in the
    subsystem, requiring retraining or substitution
sources:
- id: PMC-10846090
  title: 'OpenMM 8: Molecular Dynamics Simulation with Machine Learning Potentials'
  url: https://doi.org/10.1021/acs.jpcb.3c06662
solves:
- P-openmm-8-molecular-dynamics-simulation-with-machine-lear
uses:
- amortized-neural-force-evaluation
- multiscale-mechanical-embedding
breaks_obstacle:
- ml-potential-speed-gap-vs-classical-force-fields
- absence-of-unified-ml-potential-simulation-interface
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-05
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 65.31
  clarity_editor:
    role: eng-08
    exec_on: eng-14
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-13
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-16
    box: BoxE
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-12
    box: BoxD
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** OpenMM 8 makes machine learning potentials (MLPs) as easy to use as conventional force fields by embedding arbitrary PyTorch models directly into molecular dynamics simulations via the `TorchForce` class, while optimized CUDA kernels in the NNPOps module deliver a 5.7× speedup over the standard TorchANI implementation [s:010][s:028].
- **The Trick:** The key trick is a layered architecture — `OpenMM-Torch` for arbitrary PyTorch model integration and `OpenMM-ML` for pretrained potentials — combined with hybrid ML/MM simulations where only a small subsystem (e.g., a 53-atom ligand) uses the MLP while the rest (134,046 atoms) runs with a classical force field, keeping the total cost overhead to only 2.7× a fully classical run at the same step size [s:013][s:028][s:029].
- **Counterfactual:** Without these optimizations, simulating a protein-ligand system at quantum-chemistry-level accuracy would remain orders of magnitude slower than classical force fields, making production-scale ML/MM simulations of macromolecules entirely impractical [s:007][s:029].

## 1. What Was the Problem?

Molecular simulation faces a persistent accuracy-cost tradeoff: classical force fields are fast but less accurate, while high-level quantum chemistry (QC) methods are accurate but prohibitively slow for large systems [s:003]. Machine learning potentials (MLPs) offer a promising middle ground — they can approach the accuracy of the QC method used to generate training data while being orders of magnitude faster [s:005]. However, despite an explosion of new MLP architectures in recent years, there was no widely used, production-ready simulation package that made it straightforward to embed MLPs into molecular dynamics workflows [s:006][s:008].

The bottleneck was twofold. First, researchers developing new MLPs lacked a flexible, high-performance environment to test their models in realistic simulation contexts [s:009]. Second, end users who wanted to benefit from MLP accuracy had no simple interface to select and run pretrained potentials — setting up an ML or ML/MM simulation was no easier than using a conventional force field [s:009]. Additionally, MLPs remained orders of magnitude slower than classical force fields, making them impractical for simulating macromolecules or other large systems without significant speed optimizations [s:007][s:016].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The core bottleneck was that MLPs, while far faster than quantum chemistry, were still orders of magnitude slower than classical force fields [s:007]. This made them impractical for simulating macromolecules or large systems at production scale [s:007]. Existing MLP implementations were not integrated into mainstream simulation packages, so researchers had to build custom pipelines that lacked the performance optimizations — such as GPU acceleration, efficient integrators, and enhanced sampling — that packages like OpenMM already provided for classical force fields [s:008].

A second bottleneck was the lack of a standardized interface. PyTorch had become the standard ML framework in the simulation community, with nearly all recent MLP models implemented in it, but no major MD package provided a native way to embed PyTorch models into simulations [s:010]. Without such an interface, model developers could not easily test their architectures in realistic simulation settings, and end users could not easily adopt pretrained potentials [s:009][s:010]. Furthermore, pretrained MLPs like ANI-1ccx and ANI-2x were limited in scope — ANI-2x supports only seven elements and does not support charged molecules — restricting their applicability [s:014].

## 3. What Solution Worked

OpenMM 8 introduced a layered software architecture to solve this problem. At the lowest level, the `OpenMM-Torch` module provides the `TorchForce` class, which allows arbitrary PyTorch models to be embedded in a simulation and used to compute forces and energies via automatic backpropagation [s:010][s:011]. At the next level, the `OpenMM-ML` module provides a high-level interface for running simulations with pretrained potentials like ANI-1ccx and ANI-2x, making MLPs as simple to use as conventional force fields [s:012]. For hybrid simulations, users specify which atoms to model with ML and which with a classical force field, and all mechanical embedding details are handled automatically [s:013].

To address the speed bottleneck, the NNPOps module was created with optimized CUDA kernels and custom PyTorch operations for bottleneck operations in important MLPs, including computing atom-centered symmetry functions, building neighbor lists, and computing electrostatic interactions with Particle Mesh Ewald [s:016]. These optimizations yielded a 5.7× speedup over the standard TorchANI implementation [s:028]. Additionally, the SPICE dataset was created — a large collection of molecular forces and energies at the ωB97M-D3BJ/def2-TZVPPD level of theory covering 15 elements, both charged and neutral molecules — to facilitate development of new pretrained MLPs [s:015].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **PyTorch integration via `TorchForce`:** Users provide a PyTorch model that takes atomic positions as input and computes potential energy; forces are automatically calculated through backpropagation, and the model must be compilable to TorchScript [s:011]. This leverages PyTorch's ubiquity in the ML community so existing models can easily interface with OpenMM [s:010].

2. **Pretrained potential interface via `OpenMM-ML`:** Given a `Topology` object describing atoms and bonds, the module prepares a simulation with a pretrained MLP (e.g., ANI-2x) with minimal user effort, making MLPs as simple to use as conventional force fields [s:012].

3. **Hybrid ML/MM simulations:** Users provide a full force-field version of the system and a list of atoms to model with ML; mechanical embedding between the two regions is handled automatically, enabling large accuracy improvements at modest cost [s:013].

4. **NNPOps CUDA acceleration:** Optimized CUDA kernels for bottleneck operations (symmetry functions, neighbor lists, PME electrostatics) achieve a 5.7× speedup over TorchANI, and using a single model from the ANI-2x eight-model ensemble provides an additional 1.9× speedup [s:016][s:025][s:028].

5. **Combined speedup makes ML/MM practical:** With NNPOps and single-model ANI-2x, simulating a 53-atom ligand with ML costs only 2.7× a fully classical simulation at the same 2 fs step size, while the remaining 134,046 atoms run with Amber14 [s:028][s:029].

6. **GFP chromophore demonstration:** An equivariant transformer MLP trained on AIMD data for the anionic GFP chromophore in water (528 atoms) achieved a test-set force RMSE of 45.7 meV/Å and reproduced RDFs and dihedral distributions within AIMD error bars, with a 1517× speedup over AIMD force evaluation [s:032][s:035].

## 5. Concrete Walkthrough / Core Equation

We verify the combined speedup ratio reported in the paper: modeling a 53-atom ligand with ANI-2x (single model, NNPOps) at 105 ns/day versus a fully classical OpenFF 2.0.0 simulation at 2 fs step size running at 281 ns/day, yielding a slowdown factor of 2.7× [s:040][s:028]. We also verify the NNPOps speedup factor of 5.7× over TorchANI [s:028][s:040]. `[d:toy_check]`

```python
# [d:toy_check]
import numpy as np

# Benchmark speeds from Table 3 (ns/day) [s:040]
speed_torchani_ensemble = 9.8
speed_nnpops_ensemble = 56.0
speed_nnpops_single = 105.0
speed_openff_2fs = 281.0
speed_openff_4fs = 531.0

# NNPOps speedup over TorchANI (ensemble)
nnpops_speedup = speed_nnpops_ensemble / speed_torchani_ensemble
assert np.isclose(nnpops_speedup, 5.7, atol=0.1), f"NNPOps speedup: {nnpops_speedup:.1f}x"

# Single-model speedup over ensemble with NNPOps
single_speedup = speed_nnpops_single / speed_nnpops_ensemble
assert np.isclose(single_speedup, 1.9, atol=0.1), f"Single-model speedup: {single_speedup:.1f}x"

# ML/MM slowdown vs classical at same step size (2 fs)
ml_slowdown = speed_openff_2fs / speed_nnpops_single
assert np.isclose(ml_slowdown, 2.7, atol=0.1), f"ML/MM slowdown: {ml_slowdown:.1f}x"

# ML/MM slowdown vs classical at 4 fs step size
ml_slowdown_4fs = speed_openff_4fs / speed_nnpops_single
assert np.isclose(ml_slowdown_4fs, 5.1, atol=0.1), f"ML/MM slowdown (4fs): {ml_slowdown_4fs:.1f}x"
```

## 6. Verification & Where It Breaks

The MLP accuracy was verified on the GFP chromophore system: the equivariant transformer model achieved a test-set force RMSE of 45.7 meV/Å, and both oxygen-oxygen radial distribution functions and dihedral angle distributions (ɸI and ɸP) were in good agreement with AIMD trajectories within ±1 standard deviation across 10 AIMD trajectories [s:032][s:035]. The MLP force evaluation on a single Nvidia RTX 4080 GPU took 8.7 ms compared to 13.2 seconds for AIMD on two AMD EPYC 7763 processors (128 cores total), a speedup of 1517× [s:035].

However, the current pretrained MLPs have significant limitations. ANI-2x supports only seven elements and ANI-1ccx only four, and neither supports charged molecules [s:014]. The hybrid ML/MM approach currently uses mechanical embedding rather than electrostatic embedding, which is less accurate; electrostatic embedding would require ML models that can predict atomic partial charges in addition to energy [s:037]. MLPs remain orders of magnitude slower than classical force fields — simulating just 53 atoms with ANI-2x is more expensive than simulating the other 134,046 atoms with Amber14 [s:029]. The field of MLPs is described as immature, with few pretrained general-purpose potentials available, meaning users must often train their own special-purpose potentials [s:036].
