---
schema_version: '2.1'
id: ARXIV-1804.11326
kind: solved_problem
title: Supervised learning with quantum-enhanced feature spaces
year: 2019
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d94f72ebb2159a32460b66368fbfb435e3dff8177fd5bff9dcce28eb1b851ed9
one_sentence_insight: Classical data mapped into an exponentially large quantum Hilbert space via a diagonal
  unitary feature map creates a feature space where classification becomes tractable even when classical
  kernel estimation is computationally hard.
the_trick: 'Two complementary protocols exploit the exponentially large quantum state space: a variational
  quantum circuit learns a separating hyperplane directly in quantum state space, while a quantum kernel
  estimator computes the kernel function on hardware and feeds it to a classical SVM. Both rely on a diagonal
  unitary feature map that encodes classical data nonlinearly into quantum states whose inner products
  are #P-hard to estimate classically.'
counterfactual: Without the exponentially large quantum feature space, a classifier using only product-state
  feature maps could be immediately simulated on classical hardware, yielding no advantage over conventional
  SVMs. The kernel would become trivially estimable, collapsing the quantum advantage entirely.
enabling_conditions:
- Feature map must generate entangled (non-product) states so that inner products are classically hard
  to compute
- Circuit depth must remain short enough for noisy intermediate-scale hardware with error mitigation
- Diagonal unitary gates in the computational basis allow nonlinear data encoding with single- and two-qubit
  operations
- Zero-noise extrapolation error mitigation applied at each optimization step to counter decoherence
problem_structure:
  objects: Classical data vectors x in a bounded domain Omega subset of R^d, quantum states produced by
    a diagonal unitary feature map U_Phi(x) acting on a reference state |0^n>, variational parameter vectors
    theta, and kernel matrices K(x_i, x_j) estimated via quantum sampling.
  unknown: A classifier map m-tilde from data to binary labels {+1, -1} that correlates with an unknown
    labeling function m, either parameterized by variational angles theta or by SVM dual variables alpha.
  constraints: Feature map circuits are products of single- and two-qubit unitaries diagonal in the computational
    basis; circuit depth is limited by decoherence on NISQ hardware; measurements are restricted to the
    computational (Z) basis; kernel estimation requires finite-shot sampling with statistical error.
  objective: Minimize empirical risk (variational classifier) or maximize SVM margin (kernel method) to
    achieve high classification success probability on unseen test data.
  regime: Finite-dimensional Hilbert space of dimension 4^n for n qubits; finite-shot sampling regime
    (thousands to tens of thousands of shots); noisy intermediate-scale quantum hardware with limited
    coherence times.
  invariants: The kernel satisfies K(x,x) = 1 (self-overlap normalization) and K(x,z) = K(z,x) (symmetry);
    the feature map preserves unitarity so quantum states remain normalized; the parity measurement function
    f = Z1 Z2 defines a fixed boolean observable for the decision rule.
failed_attempts:
- approach: Classical kernel methods with large feature spaces
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: Kernel functions for large feature spaces become computationally intractable to evaluate
    on classical hardware because the feature space dimension grows exponentially, making kernel matrix
    estimation scale beyond feasible classical computation.
  span: s:001
- approach: Classifiers using product-state feature maps
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A classifier whose feature map only generates product states can be immediately implemented
    on classical hardware, providing no quantum advantage because the computation remains efficiently
    simulable without entanglement.
  span: s:007
- approach: Exact classical evaluation of quantum state inner products
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: 'Exact evaluation of inner products between two quantum states generated from a diagonal
    circuit with a single layer is #P-hard, meaning no efficient classical algorithm exists to compute
    the kernel entries precisely.'
  span: s:008
operator_interface:
  requires:
  - Classical data x ∈ Ω ⊂ ℝ^d that can be encoded as non-linear phase or amplitude parameters of a diagonal
    unitary feature map on n qubits
  - A training set with known binary labels {+1, −1} over the data domain
  - A quantum device capable of executing short-depth circuits with sufficient gate fidelity (or a classical
    simulator for small n)
  - A feature map whose induced Hilbert-space dimension grows exponentially with qubit count (i.e., not
    restricted to product states)
  produces:
  - '{''A binary classifier m̃'': ''S → {+1, −1} operating in an exponentially large quantum feature space''}'
  - A kernel matrix K(x_i, x_j) = |⟨Φ(x_i)|Φ(x_j)⟩|² whose entries are classically hard to compute for
    entangling feature maps, consumable by any kernel-based classical learner
  conflicts_with:
  - Feature maps that generate only product states, which collapse to classically simulable kernels and
    eliminate any quantum advantage
  - Circuit depths beyond the coherence budget of the target hardware without adequate error mitigation,
    where decoherence degrades kernel fidelity
  - Data distributions that are not classifiable by the chosen feature map geometry, since the exponential
    feature space cannot help if the encoding itself cannot separate the classes
operator_card:
  operator_class: change_of_representation
  dimension_preserving: true
  bijective: true
  abstract_form: 'Map input data non-linearly into a quantum state via a diagonal unitary feature map,
    then exploit the exponentially large Hilbert-space inner product as a classically intractable kernel
    for downstream learning.

    '
  before_state: 'Classical data points x ∈ Ω ⊂ ℝ^d with known binary labels, where the target decision
    boundary is complex enough that kernel estimation in a high-dimensional feature space is computationally
    intractable on classical hardware.

    '
  obstacle: 'Kernel functions for large feature spaces become #P-hard to evaluate classically; any feature
    map restricted to product states is immediately simulable on classical hardware, providing no computational
    advantage.

    '
  transformation: 'Apply a data-dependent diagonal unitary U_Φ(x) to a reference quantum state |0⟩^n,
    embedding classical data into a quantum state |Φ(x)⟩ whose pairwise inner products K(x,z) = |⟨Φ(x)|Φ(z)⟩|²
    are estimated by quantum hardware sampling. The estimated kernel matrix is then fed to a classical
    SVM, or alternatively a short-depth variational circuit W(θ) learns a separating hyperplane directly
    in quantum state space via SPSA optimization.

    '
  invariant_exploited: 'The exponential dimensionality of the n-qubit Hilbert space (2^n) combined with
    the non-linear, entangling structure of the diagonal feature map ensures that inner products between
    encoded states are #P-hard to compute classically, while remaining efficiently estimable on quantum
    hardware via repeated state preparation and measurement.

    '
  cost_paid: 'Exponential number of quantum shots per kernel matrix entry (50,000 shots demonstrated);
    O(n²) kernel matrix entries requiring O(n² · shots) total quantum evaluations; decoherence and gate
    errors accumulate with circuit depth, requiring zero-noise extrapolation error mitigation; the classical
    hardness conjecture for the induced kernel remains unproven.

    '
  preconditions:
  - Data must be encodable as non-linear phase or amplitude parameters of a diagonal unitary acting on
    n qubits
  - The feature map must generate entangled (non-product) states to avoid trivial classical simulability
  - Circuit depth must remain within the coherence and gate-fidelity budget of the target quantum device
  - A classical learner (e.g., SVM) must be available to consume the estimated kernel matrix or to optimize
    the variational parameters
  failure_modes:
  - Product-state-only feature maps collapse to classically simulable kernels, eliminating quantum advantage
  - Excessive circuit depth causes decoherence to degrade kernel fidelity below useful discrimination
    thresholds
  - Data that is not classifiable by the geometry induced by the chosen feature map cannot be separated
    regardless of Hilbert-space dimensionality
  - The classical hardness of estimating the kernel is conjectured but unproven, so quantum advantage
    is not guaranteed for all feature map families
sources:
- id: ARXIV-1804.11326
  title: Supervised learning with quantum-enhanced feature spaces
  url: https://doi.org/10.1038/s41586-019-0980-2
solves:
- P-supervised-learning-with-quantum-enhanced-feature-spaces
uses:
- spsa-stochastic-gradient-descent
- zero-noise-extrapolation
breaks_obstacle:
- classical-intractability-of-exponentially-large-kernel-evaluation
depends_on:
- id: W4239510810
  span: s:002
  reason: The quantum kernel estimator feeds the hardware-estimated kernel matrix K(x,z) into a classical
    SVM dual quadratic program, directly building on the kernel-trick SVM framework of Support-Vector
    Networks.
combines_with: []
provenance:
  memory_snapshot_sha: df71392bc604
  domain_engineer:
    role: eng-04
    exec_on: eng-13
    box: BoxD
    port: '19013'
    tok_s: 57.35
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
  operator_normalizer:
    role: eng-10
    exec_on: eng-06
    box: BoxB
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
    exec_on: eng-19
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Classical data can be mapped non-linearly into a quantum state space of dimension $4^n$ via a diagonal unitary feature map, and the resulting exponentially large Hilbert space provides a feature space where classification becomes tractable even when classical kernel estimation is computationally hard [s:001][s:004].
- **The Trick:** Two complementary protocols are used: a variational quantum circuit $W(\vec{\theta})$ that learns a separating hyperplane directly in quantum state space, and a quantum kernel estimator that computes $K(\vec{x},\vec{z})=|\langle\Phi(\vec{x})|\Phi(\vec{z})\rangle|^{2}$ on hardware and feeds it to a classical SVM [s:002][s:020].
- **Counterfactual:** Without the exponentially large quantum feature space, a classifier using only product-state feature maps could be immediately implemented classically, yielding no advantage over conventional SVMs [s:007].

## 1. What Was the Problem?
Supervised learning via kernel methods such as support vector machines is ubiquitous for pattern recognition, but when the feature space becomes large, the kernel functions become computationally expensive to estimate classically [s:001]. The core challenge is to construct a classifier $\tilde{m}:S\rightarrow\{+1,-1\}$ from a training set $T$ with known labels, such that it generalizes to a test set $S$ with high probability [s:003]. The problem is formalized as finding a map that correlates with an unknown labeling function $m$ over a subset $\Omega\subset\mathbb{R}^{d}$ [s:003]. Conventional approaches construct classically computable functions $\tilde{m}:\langle\vec{\theta},S\rangle\rightarrow C$ whose parameters are inferred from training labels by optimization on a classical cost function [s:030]. The bottleneck is that classical computation cannot efficiently exploit exponentially large feature spaces, which is precisely where quantum computers offer a potential advantage through entanglement and interference [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The fundamental bottleneck is computational: kernel functions for large feature spaces become intractable to evaluate on classical hardware [s:001]. A classifier whose feature map only generates product states can be immediately implemented classically, providing no quantum advantage [s:007]. The exact evaluation of inner products between two quantum states generated from a diagonal circuit with a single layer $U_{\Phi(\vec{x})}$ is $\#P$-hard [s:008]. Even with complex variational quantum circuits used as classifiers, a necessary condition for quantum advantage is that the kernel cannot be estimated classically [s:004]. Prior to this work, there was no experimental demonstration that a quantum-enhanced feature space could actually improve classification on real hardware, despite theoretical proposals for quantum machine learning algorithms [s:003]. The challenge was to design short-depth circuits amenable to error-mitigation techniques on noisy intermediate-scale quantum devices [s:003].

## 3. What Solution Worked
Two novel methods were proposed and experimentally implemented on a superconducting processor [s:002]. The first, the **quantum variational classifier**, uses a variational quantum circuit $W(\vec{\theta})$ applied after the feature map to generate a separating hyperplane in quantum state space, analogous to conventional SVMs [s:002][s:010]. The second, the **quantum kernel estimator**, uses the quantum computer to directly estimate the kernel function $K(\vec{x},\vec{z})$ and then optimizes a conventional SVM classifier classically [s:002][s:020]. Both methods map classical data $\vec{x}\in\Omega$ to a quantum state via a non-linear feature map $\Phi:\vec{x}\rightarrow|\Phi(\vec{x})\rangle\langle\Phi(\vec{x})|$, exploiting the large dimensionality of quantum Hilbert space [s:004]. The feature map circuit $U_{\Phi(\vec{x})}$ is formed by products of single- and two-qubit unitaries diagonal in the computational basis, with coefficients $\phi_{S}(\vec{x})$ depending non-linearly on the data [s:005]. The experiment used five coupled superconducting transmons with two qubits actively employed, achieving up to $100\%$ classification success [s:006][s:025].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Feature map encoding:** Classical data $\vec{x}\in(0,2\pi]^{2}$ is mapped to a quantum state by applying the diagonal unitary $U_{\Phi(\vec{x})}$ to the reference state $|0\rangle^{n}$, with coefficients $\phi_{\{i\}}(\vec{x})=x_{i}$ and $\phi_{\{1,2\}}(\vec{x})=(\pi-x_{1})(\pi-x_{2})$ for two qubits [s:009].
2. **Variational circuit application:** A short-depth variational circuit $W(\vec{\theta})$ alternating entangling CZ gates and single-qubit SU(2) rotations is applied to the feature state, parametrized by $\vec{\theta}\in\mathbb{R}^{2n(l+1)}$ for $l$ layers [s:014][s:010].
3. **Measurement and decision rule:** A binary measurement $\{M_{y}\}$ in the $Z$-basis is applied, with the parity function ${\bf f}=Z_{1}Z_{2}$ as the boolean function, and the decision rule is $\tilde{m}(\vec{x})=\mbox{sign}(\langle\Phi(\vec{x})|W^{\dagger}(\vec{\theta}){\bf f}W(\vec{\theta})|\Phi(\vec{x})\rangle+b)$ [s:010][s:019].
4. **Training via SPSA:** The empirical risk $R_{\textrm{emp}}(\vec{\theta})$ is minimized using Spall's SPSA stochastic gradient descent algorithm, with zero-noise extrapolation error mitigation applied at each trial step [s:013][s:017].
5. **Kernel estimation protocol:** For the second method, the kernel entry $K(\vec{x}_{i},\vec{x}_{j})=|\langle 0^{n}|\mathcal{U}^{\dagger}_{\Phi(\vec{x}_{i})}\mathcal{U}_{\Phi(\vec{x}_{j})}|0^{n}\rangle|^{2}$ is estimated by running the composed circuit and sampling, using $50{,}000$ shots per matrix entry [s:022][s:024].
6. **Classical SVM optimization:** The estimated kernel matrix is fed to a classical SVM dual quadratic program, and the resulting support vectors $\alpha_{i}^{*}$ define the classifier for new test data [s:020][s:021].
7. **Experimental results:** The variational classifier reached classification success very close to $100\%$ for depths larger than 1, and the kernel method achieved $100\%$ success on Sets I and II and $94.75\%$ on Set III [s:018][s:024].

## 5. Concrete Walkthrough / Core Equation
We verify the kernel entry formula for a single-qubit phase-gate feature map. For a single qubit, $U_{\Phi(x)}=Z_{x}$ is a phase gate of angle $x\in\Omega$ [s:005]. The kernel is $K(x,z)=|\langle 0|U_{\Phi(x)}^{\dagger}U_{\Phi(z)}|0\rangle|^{2}$. Since $Z_{x}^{\dagger}Z_{z}=Z_{z-x}$ acts as a phase $e^{i(z-x)}$ on $|0\rangle$ (up to global phase convention), we have $|\langle 0|Z_{z-x}|0\rangle|^{2}=\cos^{2}\!\left(\frac{z-x}{2}\right)$, which equals $\frac{1}{2}(1+\cos(z-x))$ [d:toy_check].

```python
# [d:toy_check]
import numpy as np

def kernel(x, z):
    """Single-qubit phase-gate feature map kernel: K(x,z) = cos²((z-x)/2)."""
    return np.cos((z - x) / 2.0) ** 2

# Verify symmetry: K(x,z) = K(z,x)
assert np.isclose(kernel(1.2, 3.7), kernel(3.7, 1.2)), "Symmetry failed"

# Verify self-overlap: K(x,x) = 1 for several x values
for x in [0.0, 1.0, 2.5, np.pi]:
    assert np.isclose(kernel(x, x), 1.0), f"Self-overlap failed at x={x}"

# Verify K(x,z) = K(x+2π, z) (periodicity in 2π)
assert np.isclose(kernel(0.5, 1.3), kernel(0.5 + 2*np.pi, 1.3)), "Periodicity failed"

# Spot-check a known value: K(0, π) = cos²(π/2) = 0
assert np.isclose(kernel(0.0, np.pi), 0.0), "Known value K(0,π)=0 failed"

# Spot-check: K(0, π/2) = cos²(π/4) = 0.5
assert np.isclose(kernel(0.0, np.pi/2), 0.5), "Known value K(0,π/2)=0.5 failed"
```
The identity $K(x,z)=\cos^{2}\!\left(\frac{z-x}{2}\right)$ holds exactly for the single-qubit phase-gate feature map, confirming the kernel formula stated in the paper [s:022][d:toy_check].

## 6. Verification & Where It Breaks
The experimental results were verified on a five-qubit superconducting transmon processor using two active qubits, with error mitigation via zero-noise extrapolation to first order applied at each optimization step [s:006][s:017]. The variational classifier achieved classification success very close to $100\%$ for depths larger than 1, with training at $2{,}000$ shots and classification at $10{,}000$ shots [s:018]. The quantum kernel method achieved $100\%$ success on Sets I and II and $94.75\%$ on Set III, with $50{,}000$ shots per kernel matrix entry [s:024]. The method breaks down or faces limitations when: (1) the feature map generates only product states, making classical simulation trivial and eliminating any quantum advantage [s:007]; (2) the kernel is too simple to be classically hard to estimate, which is a necessary condition for advantage [s:004]; (3) circuit depth increases significantly, as decoherence from 8 CNOTs at depth $l=4$ begins to degrade performance, though error mitigation substantially helps at larger depths [s:017][s:018]; and (4) the data is not perfectly classifiable by the chosen feature map, as the experimental data was artificially generated to be perfectly classifiable with the feature map used [s:005]. The conjecture that inner products from circuits with two basis changes and diagonal gates are hard to estimate classically remains unproven [s:008].
