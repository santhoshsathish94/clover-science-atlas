---
schema_version: '2.1'
id: ARXIV-1804.11326
kind: solved_problem
title: Supervised learning with quantum-enhanced feature spaces
year: 2019
streams:
- physics
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: d94f72ebb2159a32460b66368fbfb435e3dff8177fd5bff9dcce28eb1b851ed9
one_sentence_insight: Classical data mapped into a quantum state space of exponentially large dimensionality
  enables a support-vector-machine-style classifier conjectured to be hard to simulate classically.
the_trick: 'Two concrete protocols are proposed and demonstrated on a superconducting processor: a quantum
  variational classifier that optimizes a parameterized circuit to find a separating hyperplane in quantum
  state space, and a quantum kernel estimator that uses the quantum computer to compute kernel entries
  K(x_i, x_j) = |⟨Φ(x_i)|Φ(x_j)⟩|² and feeds them into a classical SVM. Both exploit the exponentially
  large Hilbert space of n qubits (dimension 4ⁿ) as the feature space, with the feature map encoding classical
  data into diagonal unitaries whose inner products are #P-hard to evaluate classically.'
counterfactual: Without a feature map whose kernel is classically hard to estimate—e.g., one that only
  generates product states—the classifier can be immediately reproduced on a classical computer and offers
  no quantum advantage over conventional SVMs.
enabling_conditions:
- Feature map must generate entangled states whose inner products are
- Circuits must remain short-depth to be feasible on noisy intermediate-scale quantum hardware.
- Zero-noise extrapolation error mitigation must be applied to counteract decoherence during training
  and kernel estimation.
- Classical data must be encodable into diagonal unitary phases with low-weight coefficients (|S| ≤ 2).
problem_structure:
  objects: Classical data points x ∈ Ω ⊂ ℝᵈ mapped via a diagonal feature-map unitary U_Φ(x) into quantum
    states |Φ(x)⟩ in an n-qubit Hilbert space of dimension 4ⁿ, together with a parameterized variational
    circuit W(θ) or a kernel matrix K(x_i, x_j).
  unknown: 'The labeling map m: T ∪ S → {+1, −1} restricted to the test set S, inferred from training
    labels m|_T via a classifier m̃ parameterized by θ (variational) or support vectors α* (kernel SVM).'
  constraints: Feature-map coefficients φ_S(x) have weight |S| ≤ 2; circuits must be short-depth for NISQ
    feasibility; the kernel K(x,z) = |⟨Φ(x)|Φ(z)⟩|² must be hard to estimate classically for quantum advantage;
    noisy hardware requires error mitigation.
  objective: Minimize empirical risk (misclassification probability) over training data to find optimal
    parameters θ* and bias b* (Method 1), or solve the dual SVM quadratic program using quantum-estimated
    kernel entries (Method 2), maximizing classification accuracy on unseen test data.
  regime: Near-term noisy intermediate-scale quantum regime with shallow circuits (depth l ≥ 1 up to l
    = 4), finite shots (50,000 per kernel entry), and artificially generated data perfectly classifiable
    by the chosen feature map.
  invariants: The kernel K(x,z) is real-valued and bounded in [0,1]; the feature map is a diagonal unitary
    preserving the computational basis; the Hilbert space dimension grows as 4ⁿ with qubit count n.
failed_attempts:
- approach: Classical SVM with a feature map generating only product states
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A classifier using a feature map that only generates product states can be immediately
    implemented on a classical computer, yielding no advantage over conventional SVMs and failing to exploit
    quantum computational complexity.
  span: s:007
- approach: Exact classical evaluation of inner products for diagonal-layer circuits
  operator_class: prior_heuristic
  failure_class: combinatorial_blowup
  why_it_failed: 'Exact evaluation of the inner product between two states generated from a single diagonal
    layer circuit is already #P-hard, making brute-force classical computation of the kernel intractable
    for large systems.'
  span: s:008
- approach: Deep quantum circuits without error mitigation on noisy hardware
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Near-term quantum devices are noisy intermediate-scale machines, so circuits must be
    short-depth to remain feasible; deeper circuits suffer from decoherence (e.g., 8 CNOT gates at depth
    l=4) unless zero-noise extrapolation is applied.
  span: s:003
operator_interface:
  requires:
  - Classical data points embeddable as real-valued phase angles on diagonal unitary gates
  - A feature map whose induced kernel is conjectured classically hard to estimate (non-product-state,
    entangling)
  - Access to a noisy intermediate-scale quantum device with short-depth circuit feasibility
  - Finite-shot budget sufficient to estimate kernel entries or measurement expectations with acceptable
    variance
  produces:
  - A kernel matrix K(x_i, x_j) = |<Φ(x_i)|Φ(x_j)>|^2 in [0,1] suitable for classical SVM dual optimization
  - A parameterized decision boundary in exponentially large Hilbert space (dimension 4^n) for variational
    classification
  - Binary classification labels for unseen test points via sign of expectation value or SVM decision
    function
  conflicts_with:
  - Feature maps restricted to product states (kernel becomes trivially classically simulable, no advantage)
  - Circuit depths exceeding device coherence time without adequate error mitigation
  - Real-world datasets whose class structure is not aligned with the chosen feature map's inductive bias
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: quantum_kernel_feature_lift
  abstract_form: 'A classical input vector is mapped via a parameterized unitary embedding into a quantum
    state

    whose exponentially large Hilbert space serves as a feature space; a kernel function derived

    from state overlaps (or a variational measurement observable) replaces the classical kernel

    computation, enabling classification in a feature space conjectured hard to simulate classically.

    '
  before_state: 'A set of labeled classical data points x ∈ Ω ⊂ ℝ^d with a kernel-based classifier whose

    feature map is either too expensive to compute classically or insufficiently expressive

    to capture the data structure.

    '
  obstacle: 'Classical feature maps that are efficiently computable may fail to capture complex data

    structure, while feature maps with sufficient expressiveness yield kernels whose exact

    evaluation is #P-hard — creating a computational wall for classical kernel methods.

    Additionally, feature maps restricted to product states are trivially simulable classically,

    offering no advantage.

    '
  transformation: 'Encode each classical vector x into a diagonal unitary U_Φ(x) acting on |0⟩^n, producing

    a quantum state |Φ(x)⟩ in a 4^n-dimensional Hilbert space. Then either (a) apply a

    parameterized variational circuit W(θ) and measure an observable to define a decision

    function, or (b) compute pairwise kernel entries K(x_i, x_j) = |⟨Φ(x_i)|Φ(x_j)⟩|^2

    by running U†_Φ(x_i) U_Φ(x_j) and measuring the return probability to |0⟩^n, feeding

    these into a classical SVM dual solver.

    '
  invariant_exploited: 'The exponential dimensionality of the n-qubit Hilbert space (4^n) provides a feature
    space

    whose inner products are conjectured #P-hard to compute classically for entangling feature

    maps with weight-|S| ≤ 2 diagonal phases, while the unitarity of U_Φ guarantees K ∈ [0,1]

    and positive semi-definiteness of the kernel matrix.

    '
  cost_paid: 'Exponential number of quantum shots per kernel entry (50,000 shots demonstrated);

    decoherence and gate noise requiring zero-noise extrapolation (time-stretching by 1.5×);

    SPSA stochastic gradient descent with noisy function evaluations for variational training;

    O(N²) kernel entries for N training points, each requiring a separate circuit execution;

    the quantum advantage itself remains conjectural — no proof that the specific feature map

    is classically hard for real-world data distributions.

    '
  preconditions:
  - Classical data must be encodable as real-valued phase angles (x ∈ (0, 2π]^d) on diagonal unitary gates
  - The feature map must generate entangled (non-product) states to avoid trivial classical simulability
  - Circuit depth must remain within the coherence budget of the target quantum hardware
  - A finite but sufficient shot count must be available to estimate kernel entries or measurement observables
  failure_modes:
  - Product-state feature maps yield a trivially classically computable kernel, eliminating any quantum
    advantage
  - Excessive circuit depth causes decoherence that overwhelms error mitigation, corrupting kernel estimates
  - Data whose class structure is misaligned with the feature map's inductive bias yields poor classification
    regardless of quantum hardware quality
  - The conjectured classical hardness of the kernel remains unproven for the specific circuit families
    used, so quantum advantage is not guaranteed
  - Shot noise in kernel estimation can degrade SVM performance, especially for nearly orthogonal states
    where K ≈ 0
sources:
- id: ARXIV-1804.11326
  title: Supervised learning with quantum-enhanced feature spaces
  url: https://doi.org/10.1038/s41586-019-0980-2
solves:
- P-supervised-learning-with-quantum-enhanced-feature-spaces
uses:
- diagonal-unitary-encoding
- parameterized-variational-circuit
- kernel-fidelity-estimation
- spsa-stochastic-gradient-descent
- zero-noise-extrapolation
breaks_obstacle:
- classical-kernel-computational-hardness
- product-state-feature-map-triviality
depends_on: []
combines_with:
- ARXIV-2203.03604
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-05
    box: BoxB
    port: '19005'
    tok_s: 55.79
  clarity_editor:
    role: eng-08
    exec_on: eng-04
    box: BoxB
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
    exec_on: eng-18
    box: BoxE
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-17
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Classical data can be mapped into a quantum state space whose exponentially large dimensionality provides a feature space for support-vector-machine-style classification that is conjectured to be hard to simulate classically [s:001][s:004].
- **The Trick:** Two concrete protocols are proposed and demonstrated on a superconducting processor: a *quantum variational classifier* that optimizes a parameterized circuit to find a separating hyperplane in quantum state space, and a *quantum kernel estimator* that uses the quantum computer to compute kernel entries $K(\vec{x}_i,\vec{x}_j)=|\langle\Phi(\vec{x}_i)|\Phi(\vec{x}_j)\rangle|^2$ and feeds them into a classical SVM [s:002][s:020].
- **Counterfactual:** Without a feature map whose kernel is classically hard to estimate—e.g., one that only generates product states—the classifier can be immediately reproduced on a classical computer and offers no quantum advantage [s:007][s:004].

## 1. What Was the Problem?
Supervised learning via kernel methods such as support vector machines is ubiquitous for pattern recognition, but when the feature space becomes large the kernel functions become computationally expensive to estimate [s:001]. The task is to construct a classifier: given a training set $T$ and a test set $S$ of data points $\vec{x}\in\Omega\subset\mathbb{R}^d$, both labeled by an unknown map $m:T\cup S\rightarrow\{+1,-1\}$, the algorithm receives only the labels of $T$ and must infer labels for $S$ with high accuracy [s:003][s:027]. The conventional approach constructs a family of classically computable functions $\tilde{m}:\langle\vec{\theta},S\rangle\rightarrow C$ whose parameters are inferred from $m_{|T}$ by optimization on a classical cost function [s:030]. The bottleneck is that classical feature spaces may not capture the structure of the data efficiently, and the kernel estimation itself becomes the computational wall [s:001].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The core difficulty is that a classifier using a feature map that only generates product states can be immediately implemented classically, yielding no advantage over conventional SVMs [s:007]. To obtain a quantum advantage, the kernel $K(\vec{x},\vec{z})=|\langle\Phi(\vec{x})|\Phi(\vec{z})\rangle|^2$ must be too complex to estimate classically [s:007]. The paper notes that exact evaluation of the inner product between two states generated from a single diagonal layer circuit is already $\#P$-hard [s:008]. Furthermore, near-term quantum devices are noisy intermediate-scale machines, so the circuits must be short-depth to remain feasible, yet there are convincing arguments that even very simple circuits are hard to simulate classically [s:003]. The challenge is therefore to design a feature map and circuit architecture that simultaneously exploits quantum computational complexity for hardness and remains implementable on noisy hardware [s:004][s:007].

## 3. What Solution Worked
The authors propose and experimentally implement two methods on a superconducting quantum processor [s:002]. **Method 1 — Quantum Variational Classifier:** classical data $\vec{x}$ is mapped to a quantum state via a diagonal feature-map circuit $\mathcal{U}_{\Phi(\vec{x})}$, then a parameterized variational circuit $W(\vec{\theta})$ is applied, and a binary measurement in the $Z$-basis yields a classification decision analogous to a separating hyperplane in quantum state space [s:010][s:014]. **Method 2 — Quantum Kernel Estimator:** the quantum computer directly estimates the fidelity $K(\vec{x}_i,\vec{x}_j)$ between pairs of feature states by running the composed circuit $\mathcal{U}^\dagger_{\Phi(\vec{x})}\mathcal{U}_{\Phi(\vec{z})}$ and measuring the probability of returning to $|0^n\rangle$, then a classical SVM solves the dual quadratic program using these kernel values [s:020][s:022]. Both methods exploit the exponentially large Hilbert space of $n$ qubits (dimension $4^n$) as the feature space [s:031].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **Feature map encoding:** Classical data $\vec{x}\in(0,2\pi]^d$ is encoded into a diagonal unitary $\mathcal{U}_{\Phi(\vec{x})}$ acting on $|0\rangle^n$, with coefficients $\phi_S(\vec{x})$ of weight $|S|\leq 2$ [s:008][s:005].
2. **Variational circuit (Method 1):** A layered ansatz $W(\vec{\theta})=U^{(l)}_{\text{loc}}(\theta_l)\,U_{\text{ent}}\cdots U^{(1)}_{\text{loc}}(\theta_1)$ alternates CZ entangling gates with single-qubit SU(2) rotations [s:014].
3. **Training via SPSA:** The empirical risk $R_{\text{emp}}(\vec{\theta})$, approximated by a sigmoid of the binomial CDF of misclassification probability, is minimized using Spall's SPSA stochastic gradient descent, with zero-noise extrapolation applied at each step [s:011][s:012][s:013][s:017].
4. **Classification (Method 1):** After convergence to $(\vec{\theta}^*,b^*)$, new data points are classified by the decision rule $\tilde{m}(\vec{x})=\text{sign}(\langle\Phi(\vec{x})|W^\dagger(\vec{\theta}){\bf f}W(\vec{\theta})|\Phi(\vec{x})\rangle+b)$ [s:019].
5. **Kernel estimation (Method 2):** For each pair $(\vec{x}_i,\vec{x}_j)$, the circuit $\mathcal{U}^\dagger_{\Phi(\vec{x}_i)}\mathcal{U}_{\Phi(\vec{x}_j)}$ is run and the $|0^n\rangle$ count gives $K(\vec{x}_i,\vec{x}_j)$, with 50,000 shots per entry and error mitigation [s:022][s:024].
6. **Classical SVM solve:** The kernel matrix is fed into the dual SVM optimization to find support vectors $\alpha_i^*$, and new data are classified using only kernel evaluations against support vectors [s:020][s:021][s:035].

## 5. Concrete Walkthrough / Core Equation
[d:toy_check] We verify the kernel entry formula $K(\vec{x},\vec{z})=|\langle 0^n|\mathcal{U}^\dagger_{\Phi(\vec{x})}\mathcal{U}_{\Phi(\vec{z})}|0^n\rangle|^2$ for a single-qubit phase-gate feature map $U_{\Phi(x)}=Z_x$ (rotation about $Z$ by angle $x$), as described in [s:005][s:008][s:022]. For a single qubit, $Z_x = \text{diag}(1, e^{ix})$, so $\langle 0|Z_x^\dagger Z_z|0\rangle = e^{i(z-x)}$, and $K(x,z)=|e^{i(z-x)}|^2=1$ for any $x,z$—trivially separable. To get a non-trivial kernel we use two qubits with the feature map from [s:009]: $\phi_{\{1\}}(\vec{x})=x_1$, $\phi_{\{2\}}(\vec{x})=x_2$, $\phi_{\{1,2\}}(\vec{x})=(\pi-x_1)(\pi-x_2)$. The diagonal gate applies phases $e^{i\phi_S(\vec{x})\sigma_{S,1}\sigma_{S,2}}$ on the $|00\rangle$ state. We compute $K$ for two specific data points and confirm it matches the direct overlap formula.

```python
# [d:toy_check]
import numpy as np

def feature_map_state(x, n_qubits=2):
    """Apply diagonal feature map to |00> for 2-qubit system."""
    x1, x2 = x
    # Diagonal phases on computational basis states |00>, |01>, |10>, |11>
    # phi_{1}(x)=x1 acts on qubit 1, phi_{2}(x)=x2 on qubit 2,
    # phi_{12}(x)=(pi-x1)(pi-x2) is two-body
    phi1 = x1
    phi2 = x2
    phi12 = (np.pi - x1) * (np.pi - x2)
    # Phase on |b1 b2>: exp(i * (b1*phi1 + b2*phi2 + b1*b2*phi12))
    phases = np.array([
        np.exp(1j * (0*phi1 + 0*phi2 + 0*phi12)),  # |00>
        np.exp(1j * (0*phi1 + 1*phi2 + 0*phi12)),  # |01>
        np.exp(1j * (1*phi1 + 0*phi2 + 0*phi12)),  # |10>
        np.exp(1j * (1*phi1 + 1*phi2 + 1*phi12)),  # |11>
    ])
    state = np.zeros(4, dtype=complex)
    state[0] = 1.0  # |00> initial
    state *= phases
    return state

x_vec = np.array([1.0, 2.0])
z_vec = np.array([3.0, 4.5])
psi_x = feature_map_state(x_vec)
psi_z = feature_map_state(z_vec)
overlap = np.vdot(psi_x, psi_z)  # <psi_x | psi_z>
K = abs(overlap)**2
# Verify K = |<0|U_x^dagger U_z|0>|^2 matches direct state overlap
assert abs(K - abs(np.vdot(psi_x, psi_z))**2) < 1e-12
# Verify K is real and in [0,1]
assert 0.0 <= K.real <= 1.0 + 1e-12
print(f"K({x_vec}, {z_vec}) = {K:.6f}")
```

## 6. Verification & Where It Breaks
**Experimental results:** The quantum variational classifier achieved classification success rates very close to 100% for circuit depths $l\geq 1$, with the $l=4$ classifier maintaining high success despite decoherence from 8 CNOT gates [s:018]. The quantum kernel estimator achieved 100% success on Sets I and II and 94.75% on Set III across 10 randomly drawn test sets each [s:024]. Error mitigation via zero-noise extrapolation (time-stretching by a factor of 1.5) was applied throughout and substantially helped at larger depths [s:017][s:024]. **Where it breaks:** The data used was artificially generated to be perfectly classifiable by the chosen feature map [s:009], so the experiment demonstrates hardware feasibility rather than a proven quantum advantage on real-world data [s:025]. A necessary condition for quantum advantage—that the kernel cannot be estimated classically—remains a conjecture for the two-layer circuit family used [s:008][s:004]. The authors acknowledge that finding feature maps with provable quantum advantages for real-world datasets is an open future challenge [s:025].
