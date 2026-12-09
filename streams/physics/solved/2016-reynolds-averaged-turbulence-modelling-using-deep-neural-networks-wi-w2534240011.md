---
schema_version: '2.1'
id: W2534240011
kind: solved_problem
title: Reynolds averaged turbulence modelling using deep neural networks with embedded invariance
year: 2016
streams:
- physics
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: 92cb57e8d6032bea896c38d67ea499be2c527a9e0c104df27ddecb83e9d46c95
one_sentence_insight: Embedding Galilean invariance into a neural network via a multiplicative layer on
  a fixed tensor basis yields far more accurate turbulence closures than a generic network.
the_trick: 'The authors split the network into two parallel input paths: one feeding scalar invariants
  into hidden layers that predict ten scalar coefficients, and another holding a fixed set of ten isotropic
  basis tensors. A final multiplicative layer performs element-wise multiplication of the predicted coefficients
  with the basis tensors and sums them, so the output tensor is automatically invariant under any coordinate
  rotation regardless of what the hidden layers compute.'
counterfactual: Without the tensor-basis multiplicative structure, a standard MLP produces different predictions
  for the same physical flow expressed in different coordinate frames, making its output physically meaningless
  and qualitatively wrong. Random Forests cannot be restructured to enforce this invariance at all, leaving
  no machine-learning path to a correct anisotropy prediction.
enabling_conditions:
- Availability of Pope's integrity basis expressing any invariant tensor as a linear combination of ten
  fixed basis tensors with scalar coefficients dependent on five invariants.
- Neural network architecture flexibility that permits a custom multiplicative merge layer, unlike tree-based
  methods.
- High-fidelity simulation data (DNS or LES) to train the scalar coefficient predictors on.
problem_structure:
  objects: Reynolds stress anisotropy tensor, mean strain-rate and rotation-rate tensors, scalar invariants
    derived from the velocity gradient, and a fixed integrity basis of ten isotropic tensors.
  unknown: The ten scalar coefficients g^(n) that, when multiplied by the basis tensors, reconstruct the
    correct anisotropy tensor for any given flow state.
  constraints: Galilean (rotational and translational) invariance must hold exactly; the predicted anisotropy
    must lie in the span of the integrity basis tensors.
  objective: Minimize prediction error of the Reynolds stress anisotropy tensor relative to high-fidelity
    reference data while respecting invariance.
  regime: Turbulent engineering flows at moderate-to-high Reynolds numbers, including complex geometries
    with curvature, separation, and impingement.
  invariants: Five scalar invariants (lambda_1 through lambda_5) of the velocity gradient tensor remain
    unchanged under coordinate rotations; the ten basis tensors transform covariantly so their linear
    combination is always an invariant tensor.
failed_attempts:
- approach: Linear Eddy Viscosity Model (LEVM)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: The LEVM postulates a strictly linear relationship between Reynolds stresses and mean
    strain rate, which cannot represent the complex anisotropy found in non-equilibrium flows involving
    curvature, separation, or impingement.
  span: s:002
- approach: Non-linear Eddy Viscosity Models
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Higher-order non-linear models built from products of strain and rotation rates worsened
    solver convergence and stability without delivering consistent accuracy improvements across flow regimes.
  span: s:002
- approach: Generic Multi-Layer Perceptron (MLP)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: A standard MLP lacks any structural constraint enforcing rotational invariance, so it
    produces different predictions for the same physical flow in different coordinate frames, yielding
    qualitatively and quantitatively inaccurate anisotropy predictions.
  span: s:010
- approach: Random Forest regression
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Random Forests cannot be architecturally restructured to preserve tensor invariance properties,
    unlike neural networks whose layer design can embed the required symmetry constraints.
  span: s:003
operator_interface:
  requires:
  - A known finite integrity basis of invariant tensors spanning the target output space under the relevant
    symmetry group
  - A set of scalar invariants computable from the input that fully parameterize the symmetry orbit
  - A target output expressible as a linear combination of the basis tensors with scalar coefficients
  produces:
  - A symmetry-equivariant output tensor guaranteed to transform correctly under the symmetry group by
    construction
  - Scalar coefficient functions (learned by a generic regressor) that are free to model arbitrary nonlinearity
    without violating invariance
  conflicts_with:
  - When the relevant symmetry group is unknown or only approximately satisfied, the fixed basis enforces
    an incorrect constraint
  - When the integrity basis is incomplete (missing tensors), the output space is artificially truncated
    regardless of learned coefficients
operator_card:
  operator_class: symmetry_annihilation
  abstract_form: 'A learnable function is constrained to produce outputs in a symmetry-equivariant subspace
    by expressing the output as a fixed linear combination of a known invariant tensor basis with learned
    scalar coefficients, so that the symmetry is satisfied exactly by architecture rather than approximately
    by data.

    '
  before_state: 'A generic regressor (e.g., MLP) mapping scalar invariants to a tensor-valued output,
    with no structural constraint ensuring equivariance under a known symmetry group; the regressor must
    learn both the functional form and the symmetry from data, failing when training coverage is insufficient.

    '
  obstacle: 'The target output must transform covariantly under a symmetry group, but a generic regressor
    has no built-in mechanism to enforce this; it produces inconsistent predictions under coordinate transformations,
    and no amount of training data can guarantee exact equivariance.

    '
  transformation: 'Decompose the target tensor output into a fixed, precomputed integrity basis of invariant
    tensors {T^(n)} and a set of learned scalar coefficient functions g^(lambda). The architecture computes
    g^(lambda) via a standard regressor on scalar invariants, then reconstructs the output as b = sum_n
    g^(lambda_n) T^(n) via an element-wise multiplication and summation layer, making the symmetry hold
    identically.

    '
  invariant_exploited: 'The existence of a finite integrity basis (Pope''s theorem) for the target tensor
    under the relevant symmetry group (Galilean / rotational invariance), which guarantees that any equivariant
    tensor can be written as a linear combination of a fixed set of basis tensors with scalar invariant
    coefficients.

    '
  cost_paid: 'Requires prior analytical derivation of the complete integrity basis (domain-specific, not
    learned); the basis may be large (10 tensors for this case), adding a fixed multiplicative layer cost;
    accuracy is upper-bounded by basis completeness — missing basis tensors cannot be recovered by any
    learned coefficients.

    '
  preconditions:
  - The symmetry group of the target mapping is known exactly and admits a finite integrity basis
  - A complete set of scalar invariants can be computed from the input features
  - The target output tensor lies in the span of the chosen integrity basis
  failure_modes:
  - If the integrity basis is incomplete for the flow regime or physics at hand, the model cannot represent
    the true output regardless of training
  - If the symmetry is only approximately valid (e.g., broken by boundary conditions or additional physics),
    the hard architectural constraint introduces systematic bias
  - The scalar coefficient functions may still overfit or extrapolate poorly outside the training distribution
    of invariants, even though the output structure is correct
sources:
- id: W2534240011
  title: Reynolds averaged turbulence modelling using deep neural networks with embedded invariance
  url: https://doi.org/10.1017/jfm.2016.615
solves:
- P-reynolds-averaged-turbulence-modelling-using-deep-neural
uses:
- prediction-ensemble-averaging
breaks_obstacle:
- model-class-specific-visualization-fragmentation
- overconfident-deterministic-prediction
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: a3ed1d368f60
  domain_engineer:
    role: eng-04
    exec_on: eng-04
    box: BoxB
    port: '19004'
    tok_s: 69.09
  clarity_editor:
    role: eng-08
    exec_on: eng-13
    box: BoxD
  operator_normalizer:
    role: eng-10
    exec_on: eng-14
    box: BoxD
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Embedding Galilean invariance directly into a neural network architecture via a multiplicative layer built on an invariant tensor basis yields significantly more accurate RANS turbulence closures than a generic network without such constraints [s:001][s:014].
- **The Trick:** The authors construct a Tensor Basis Neural Network (TBNN) where the final layer performs an element-wise multiplication between the scalar outputs of a hidden layer (coefficients $g^{(n)}$) and a fixed tensor input layer (basis tensors $T^{(n)}$), enforcing the linear combination $b = \sum g^{(n)} T^{(n)}$ [s:008].
- **Counterfactual:** A standard Multi-Layer Perceptron (MLP) trained on the same data fails to capture the anisotropy tensor correctly because it lacks the structural constraint of rotational invariance, leading to qualitatively and quantitatively inaccurate predictions [s:010].

## 1. What Was the Problem?
Reynolds Averaged Navier Stokes (RANS) models are computationally tractable but suffer from poor predictive accuracy in complex engineering flows involving curvature, impingement, and separation [s:002]. The standard Linear Eddy Viscosity Model (LEVM) postulates a linear relationship between Reynolds stresses and mean strain rate, which fails to capture correct Reynolds stress anisotropy in many flows, including simple shear flows [s:002]. While non-linear eddy viscosity models exist, they often lead to worsened convergence and stability properties without consistent performance improvements [s:002]. There is a significant demand for improved RANS turbulence models that can learn from high-fidelity simulation data while respecting fundamental physical principles like Galilean invariance [s:001]. Previous attempts using machine learning often employed shallow networks or failed to embed necessary tensor invariance properties into the architecture [s:003]. [s:002]

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The primary bottleneck in traditional turbulence modeling is the inability of the Linear Eddy Viscosity Model (LEVM) to represent the complex anisotropy of Reynolds stresses in non-equilibrium flows [s:002]. Advanced non-linear models rely on higher-order products of strain and rotation rates but fail to provide consistent improvements and often destabilize the solver [s:002]. When applying generic deep learning, such as Multi-Layer Perceptrons (MLPs), to this problem, the models fail because they do not inherently respect the rotational invariance of fluid physics [s:010]. Without embedded invariance, a neural network evaluated on identical flows with different coordinate axes yields different, inconsistent predictions [s:006]. Random Forests, another common machine learning tool, cannot easily be restructured to preserve these tensor invariance properties, unlike neural networks which offer architectural flexibility [s:003]. [s:002]

## 3. What Solution Worked
The solution is the Tensor Basis Neural Network (TBNN), a specialized architecture designed to embed Galilean invariance by enforcing that the predicted anisotropy tensor lies on a basis of isotropic tensors [s:006]. The network utilizes Pope's integrity basis, which expresses the eddy viscosity model as a linear combination of 10 isotropic basis tensors $T^{(n)}$ with scalar coefficients $g^{(n)}$ dependent on 5 invariants [s:007][s:008]. The architecture splits inputs into an "Invariant Input Layer" for the scalar invariants and a "Tensor Input Layer" for the basis tensors [s:008]. The hidden layers process the invariants to predict the 10 scalar coefficients, which are then multiplied element-wise by the tensor basis in a "Merge Output Layer" [s:008]. This structure guarantees that the output automatically satisfies Galilean invariance regardless of the coordinate frame [s:008]. [s:006]

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1.  **Input Transformation:** The model takes the velocity gradient tensor and computes the mean strain rate $S$ and rotation rate $R$ tensors, deriving 5 scalar invariants $\lambda_1, ..., \lambda_5$ and 10 basis tensors $T^{(n)}$ [s:007][s:008].
2.  **Invariant Processing:** The 5 invariants are fed into a Multi-Layer Perceptron (MLP) with 10 hidden layers (10 nodes each), optimized via Bayesian optimization, to capture complex non-linear relationships [s:006][s:008].
3.  **Coefficient Prediction:** The final hidden layer outputs 10 scalar values representing the coefficients $g^{(n)}$ for the linear combination [s:008].
4.  **Multiplicative Layer:** A unique multiplicative layer performs element-wise multiplication between the predicted coefficients $g^{(n)}$ and the fixed tensor basis $T^{(n)}$ [s:008].
5.  **Summation:** The result is summed to produce the final Reynolds stress anisotropy tensor $b$, ensuring the prediction is an invariant tensor [s:008].
6.  **Performance:** This architecture achieved a 43% error reduction compared to LEVM in duct flow tests and correctly predicted flow separation in wavy wall cases where LEVM failed [s:011][s:013]. [s:008]

## 5. Concrete Walkthrough / Core Equation
The core equation implemented in the TBNN is the linear expansion of the anisotropy tensor $b$ using the integrity basis [d:toy_check].
$$ b = \sum_{n=1}^{10} g^{(n)}(\lambda) T^{(n)} $$
We verify this operation using a simplified 2-term expansion with fixed numpy arrays to demonstrate the element-wise multiplication and summation logic used in the "Merge Output Layer" [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Define a simplified 2x2 tensor basis T1 and T2 (symmetric tensors)
# T1 might represent a strain-aligned component, T2 a rotation-aligned one
T1 = np.array([[1.0, 0.5], 
               [0.5, -1.0]])
               
T2 = np.array([[0.0, 0.2], 
               [0.2, 0.0]])

# Define scalar coefficients g1 and g2 predicted by the neural network
# These would be the outputs of the 'Final Hidden Layer'
g1 = 0.8
g2 = -0.4

# Perform the element-wise multiplication and summation (The Merge Layer)
# b = g1 * T1 + g2 * T2
b_prediction = (g1 * T1) + (g2 * T2)

# Manually calculate expected result to verify
# b_11 = 0.8*1.0 + (-0.4)*0.0 = 0.8
# b_12 = 0.8*0.5 + (-0.4)*0.2 = 0.4 - 0.08 = 0.32
# b_21 = 0.8*0.5 + (-0.4)*0.2 = 0.32
# b_22 = 0.8*(-1.0) + (-0.4)*0.0 = -0.8

expected_b = np.array([[0.8, 0.32],
                       [0.32, -0.8]])

# Verify the algebraic identity holds
assert np.allclose(b_prediction, expected_b), "Tensor basis expansion failed"
print("Verification Passed: TBNN Merge Layer Logic")
``` [d:toy_check]

## 6. Verification & Where It Breaks
The TBNN was verified using two distinct test cases: turbulent duct flow and flow over a wavy wall [s:009]. In the duct flow case, the TBNN provided a 43% reduction in Root Mean Squared Error (RMSE) compared to the standard LEVM and was significantly more accurate than the generic MLP, which failed completely [s:011]. In the wavy wall test case, which involved flow separation, the TBNN correctly predicted the separation region, whereas both LEVM and QEVM failed to predict the separation entirely [s:013]. The model demonstrated the ability to extrapolate to new geometries and Reynolds numbers not present in the training set [s:015]. However, while the TBNN improved predictions, it was not perfect; for instance, in the duct flow case, it did not fully capture the strength and shape of the corner vortices as accurately as the Direct Numerical Simulation (DNS) reference [s:013]. [s:011]
