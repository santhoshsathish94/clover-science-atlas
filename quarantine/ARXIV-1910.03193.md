---
schema_version: '2.1'
id: ARXIV-1910.03193
kind: solved_problem
title: Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators
year: 2021
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: cc-by-nc-sa
source_sha256: 2e1bf51d89756d1e2cf5f45b82cd12da31b2a0a7e0a99533f1ea7e606e8196a9
one_sentence_insight: A neural network with a single hidden layer can approximate any nonlinear continuous
  operator, but realizing this requires separating input-function encoding from output-location encoding.
the_trick: 'The DeepONet splits the network into two sub-networks: a branch net that encodes the input
  function values at fixed sensor locations, and a trunk net that encodes the spatial coordinate where
  the output is evaluated. Their outputs are merged via a dot product, mirroring the theoretical decomposition
  guaranteed by the universal approximation theorem for operators. This separation provides the inductive
  bias that a monolithic network lacks.'
counterfactual: Without the branch-trunk separation, a standard fully connected network that concatenates
  input function values and output coordinates treats them identically, losing the structural prior needed
  to generalize. This leads to significantly higher generalization error that worsens as network size
  increases.
enabling_conditions:
- Input function is discretized at a fixed set of sensor locations consistent across all training samples
- The operator maps between continuous function spaces (not just finite-dimensional vectors)
- Training data consists of (input function, output location, output value) triplets
- The universal approximation theorem for operators guarantees representability as a sum of products of
  a function of u and a function of y
problem_structure:
  objects: Nonlinear operators mapping one infinite-dimensional function space to another, e.g., solutions
    of ODEs or PDEs parameterized by initial conditions, coefficients, or forcing terms.
  unknown: The operator G itself, i.e., the mapping from an input function u to the output function G(u)
    evaluated at arbitrary spatial or temporal points y.
  constraints: Input functions are observed only at a finite set of fixed sensor locations; sensor placement
    need not be on a regular grid but must be consistent across samples; no assumption on the functional
    form of the operator.
  objective: Minimize generalization error of the learned operator approximation on unseen input functions
    and evaluation points, measured as test error over (u, y, G(u)(y)) triplets.
  regime: Finite-data regime with as few as 100 training samples; error scales exponentially with maximum
    prediction time T and inversely with input-function smoothness length scale l.
  invariants: The sensor locations {x_1, ..., x_m} are fixed across all training and test samples; the
    latent dimension p of the branch-trunk dot product is a fixed architectural hyperparameter.
failed_attempts:
- approach: Fully Connected Network (FNN) with concatenated inputs
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A standard FNN that simply concatenates input function values and the output location
    treats them as a flat vector, failing to capture the structural decomposition of the operator into
    a function of u times a function of y, which leads to high generalization error.
  span: s:011
- approach: Convolutional Neural Network (CNN)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: CNNs require input data to be structured on a regular grid like images, which is incompatible
    with scattered or irregularly placed sensor data for general operator learning.
  span: s:015
- approach: Recurrent Neural Network (RNN)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: RNNs are designed for sequential data and do not fit the general operator learning setup
    where the input is a function sampled at fixed sensor points rather than a time series.
  span: s:011
- approach: Universal approximation theorem alone (without architectural guidance)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The universal approximation theorem guarantees that a large network can represent any
    continuous operator but says nothing about optimization or generalization error, providing no inductive
    bias to guide practical architecture design.
  span: s:007
operator_interface:
  requires:
  - Input function discretized at a fixed set of sensor locations consistent across all training samples
  - Output evaluation point treated as a separate continuous coordinate input
  - Training data provided as (input_function, evaluation_point, output_value) triplets
  produces:
  - Scalar approximation of a nonlinear operator mapping an input function to a value at an arbitrary
    output coordinate
  - Generalizable operator approximation valid at unseen evaluation points and (with sufficient sensors)
    unseen input functions
  conflicts_with:
  - Input functions whose sensor discretization varies across samples (fixed sensor grid required)
  - Prediction horizons or domains where error grows exponentially with the maximum extent of the output
    domain
operator_card:
  operator_class: problem_reduction_or_unified_interface
  abstract_form: 'A nonlinear operator mapping between function spaces is approximated by decomposing
    it into a sum of products of two learned sub-networks—one encoding the input function at fixed sensors
    and one encoding the output evaluation coordinate—merged via a dot product, thereby reducing operator
    learning to two coupled but structurally distinct feature-extraction problems.

    '
  before_state: 'A target mapping from one function space to another, where both the input function (sampled
    at discrete sensor locations) and the output evaluation point are continuous or high-dimensional,
    and no architectural prior guides how to separate their roles.

    '
  obstacle: 'A standard single-network approach that concatenates input-function samples and output coordinates
    into one vector treats both as interchangeable features, lacking the inductive bias to distinguish
    the "what" (input function content) from the "where" (output evaluation location), leading to high
    generalization error that worsens with network size.

    '
  transformation: 'Split the network into a branch sub-network mapping the discretized input function
    to a latent vector and a trunk sub-network mapping the output coordinate to a latent vector of the
    same dimension; combine via element-wise dot product plus bias to produce the scalar operator output,
    mirroring the sum-of-products form guaranteed by the universal approximation theorem for operators.

    '
  invariant_exploited: 'The universal approximation theorem for operators guarantees that any continuous
    nonlinear operator can be expressed as a finite sum of products of a function of the input and a function
    of the output coordinate; the branch-trunk dot product directly realizes this additive-separable product
    structure.

    '
  cost_paid: 'Requires a fixed set of sensor locations for input discretization (number of sensors scales
    inversely with the smoothness length-scale of the input functions); error grows exponentially with
    the maximum extent of the output domain; latent dimension p must be chosen sufficiently large, risking
    optimization difficulty if too wide.

    '
  preconditions:
  - Input functions must be sampled at a consistent fixed set of sensor locations across all training
    and test samples
  - The target operator must be continuous on the relevant compact function spaces
  - Training data must include diverse input functions and output evaluation points to enable generalization
  failure_modes:
  - Exponential error growth with increasing maximum output domain extent
  - Increased test error when network width is too large due to optimization pathologies
  - Degradation when sensor locations are inconsistent or insufficiently dense relative to input function
    smoothness
sources:
- id: ARXIV-1910.03193
  title: Learning nonlinear operators via DeepONet based on the universal approximation theorem of operators
  url: https://doi.org/10.1038/s42256-021-00302-5
solves:
- P-learning-nonlinear-operators-via-deeponet-based-on-the-u
uses:
- universal_approximation_theorem_for_operators
- branch_trunk_dot_product_decomposition
- fixed_sensor_discretization
breaks_obstacle:
- operator_learning_without_architectural_inductive_bias
- standard_fnn_concatenation_generalization_failure
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-04
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 53.9
  clarity_editor:
    role: eng-08
    exec_on: eng-02
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-17
    box: BoxE
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A neural network with a single hidden layer can approximate any nonlinear continuous operator, but realizing this in practice requires a specific architecture that separates the encoding of the input function from the encoding of the output evaluation point [s:002].
- **The Trick:** The DeepONet architecture splits the network into two sub-networks: a "branch net" that encodes the input function values at fixed sensor locations, and a "trunk net" that encodes the spatial location where the output is evaluated, merging them via a dot product to approximate the operator [s:002][s:012].
- **Counterfactual:** Without this separation, a standard Fully Connected Network (FNN) concatenating inputs and outputs suffers from significantly higher generalization error, especially as network size increases, because it lacks the inductive bias required to handle the distinct roles of function inputs and spatial coordinates [s:011][s:024].

## 1. What Was the Problem?
The problem is learning nonlinear operators—mappings from one function space to another—from data, which is required for identifying dynamic systems and partial differential equations (PDEs) [s:002]. While the universal approximation theorem guarantees that a neural network can approximate any continuous operator, it only ensures small approximation error for sufficiently large networks and ignores optimization and generalization errors [s:002][s:007]. Existing methods like CNNs or RNNs often assume specific structures (like image-to-image mapping or sequential data) or fail to generalize to new, unseen input signals [s:009]. The challenge is to design an architecture that can learn these operators accurately and efficiently from relatively small datasets without enforcing strict constraints on sensor locations or output evaluation points [s:008].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Prior approaches relied on standard architectures like Fully Connected Networks (FNNs), Convolutional Neural Networks (CNNs), or Recurrent Neural Networks (RNNs) [s:009]. CNNs require input data to be structured like images on a grid, which is not always possible for scattered sensor data [s:015]. RNNs are designed for sequential data, which does not fit the general operator learning setup [s:011]. When using a standard FNN by simply concatenating the input function values $[u(x_{1}),\dots,u(x_{m})]$ and the output location $y$, the network treats them equally [s:011]. This approach fails to capture the specific structure of the operator $G(u)(y)$, leading to high generalization error [s:024]. The bottleneck is the lack of "inductive bias"—prior knowledge embedded in the architecture that guides the network to learn the correct mapping, which the universal approximation theorem alone does not provide [s:007][s:016].

## 3. What Solution Worked
The solution is the **Deep Operator Network (DeepONet)**, an architecture specifically designed to learn nonlinear operators [s:002]. It consists of two sub-networks:
1.  **Branch Net:** Encodes the input function $u$ evaluated at $m$ fixed sensor locations $\{x_{1},\dots,x_{m}\}$ [s:002].
2.  **Trunk Net:** Encodes the coordinate $y$ where the output function $G(u)$ is evaluated [s:002].

The outputs of these networks are merged to approximate $G(u)(y)$ [s:012]. The paper proposes two versions:
- **Stacked DeepONet:** Uses $p$ separate branch networks, one for each output of the trunk net, corresponding to the theoretical expansion [s:012].
- **Unstacked DeepONet:** Uses a single branch network that outputs a vector of dimension $p$, which is computationally more efficient and uses fewer parameters [s:014].

This architecture explicitly separates the "what" (input function) from the "where" (output location), providing the necessary inductive bias [s:016].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Input Representation:** The input function $u$ is discretized at $m$ fixed sensor locations $\{x_{1},\dots,x_{m}\}$, which are consistent across all training samples [s:008]. The output location $y$ is treated as a separate input [s:011].
2.  **Branch Network:** The vector $[u(x_{1}),\dots,u(x_{m})]^{T}$ is fed into the branch network. In the unstacked version, this network outputs a vector $[b_{1},\dots,b_{p}]^{T} \in \mathbb{R}^{p}$ [s:014].
3.  **Trunk Network:** The location $y$ is fed into the trunk network, which outputs a vector $[t_{1},\dots,t_{p}]^{T} \in \mathbb{R}^{p}$ [s:012].
4.  **Merging:** The final prediction is obtained by combining these vectors, typically via a dot product (plus a bias term $b_0$), effectively computing $\sum_{k=1}^{p} b_k t_k + b_0$ [s:012][s:013].
5.  **Inductive Bias:** This structure mirrors the theoretical form of the universal approximation theorem for operators, where the operator is approximated by a sum of products of functions of $u$ and functions of $y$ [s:012]. This separation reduces the generalization error compared to concatenating inputs in a single FNN [s:026].
6.  **Training:** The network is trained using standard optimizers (e.g., Adam) on triplets of $(u, y, G(u)(y))$ [s:022].

## 5. Concrete Walkthrough / Core Equation
The core equation of the DeepONet (specifically the unstacked version with bias) is:
$$ G(u)(y) \approx \sum_{k=1}^{p} b_k(u) t_k(y) + b_0 $$
where $b_k(u)$ are outputs of the branch net and $t_k(y)$ are outputs of the trunk net [s:012][s:013].

Below is a verification of this algebraic structure using a toy example where the "networks" are replaced by simple linear projections to demonstrate the dimension matching and dot product operation.

```python
# [d:toy_check]
import numpy as np

# 1. Setup Toy Dimensions
m = 5  # Number of sensors for input function u
p = 3  # Dimension of the latent space (trunk/branch output)
d = 2  # Dimension of output location y

# 2. Mock Inputs
u_vals = np.random.rand(m)      # Input function values at sensors
y_loc = np.random.rand(d)       # Output evaluation location

# 3. Mock "Branch Net" (Linear layer without bias for simplicity)
# Maps u_vals (m,) -> b_vec (p,)
W_branch = np.random.rand(p, m)
b_vec = W_branch @ u_vals

# 4. Mock "Trunk Net" (Linear layer)
# Maps y_loc (d,) -> t_vec (p,)
W_trunk = np.random.rand(p, d)
t_vec = W_trunk @ y_loc

# 5. Mock Bias
b_0 = 0.5

# 6. Compute DeepONet Output (Dot product + bias)
# Formula: sum(b_k * t_k) + b_0
prediction = np.dot(b_vec, t_vec) + b_0

# 7. Verify Shape and Value
# The result must be a scalar (real number) representing G(u)(y)
assert np.isscalar(prediction) or prediction.shape == (), "Output must be a scalar"

# 8. Verify Manual Calculation matches Dot Product
manual_calc = sum(b_vec[k] * t_vec[k] for k in range(p)) + b_0
assert np.isclose(prediction, manual_calc), "Dot product calculation failed"

print(f"Branch Output Shape: {b_vec.shape}")
print(f"Trunk Output Shape: {t_vec.shape}")
print(f"Final Operator Prediction: {prediction:.4f}")
```

## 6. Verification & Where It Breaks
The DeepONet was verified on identifying ODEs (e.g., antiderivative, gravity pendulum) and PDEs (diffusion-reaction) [s:023][s:039].
- **Accuracy:** It achieved significantly smaller test error than FNNs, with generalization error being negligible in some cases [s:026]. For the diffusion-reaction system, it reached a test error of $\sim 10^{-5}$ with only 100 input samples [s:042].
- **Convergence:** The test error showed exponential convergence with respect to the training dataset size in the small dataset regime [s:036].
- **Sensor Requirements:** The number of sensors $m$ required depends on the smoothness of the input functions (length scale $l$) and the prediction time $T$. Specifically, $m \propto l^{-1}$ for Gaussian Random Fields [s:033].
- **Breakdown:** The error grows exponentially with the maximum prediction time $T$ [s:034]. If the network width is too large, the error can increase due to optimization issues [s:035]. The method requires fixed sensor locations for the input function; while they don't need to be on a lattice, they must be consistent [s:008].
