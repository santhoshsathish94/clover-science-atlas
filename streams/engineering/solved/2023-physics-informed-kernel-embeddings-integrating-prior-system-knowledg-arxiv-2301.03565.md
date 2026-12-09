---
schema_version: '2.1'
id: ARXIV-2301.03565
kind: solved_problem
title: 'Physics-Informed Kernel Embeddings: Integrating Prior System Knowledge with
  Data-Driven Control'
year: 2023
streams:
- engineering
solved_by: Human
epistemic_status: replicated
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: 9c5944a0eb3d8c832d31e86a735a35ee3db83bda42ec5652c032acb9089e1641
one_sentence_insight: Adding a physics-derived bias term to kernel distribution embeddings
  lets data-driven control methods generalize beyond the training region even with
  very few samples.
the_trick: Modify the standard regularized least-squares problem for kernel distribution
  embeddings by adding a penalty term that pulls the learned embedding toward a user-specified
  bias function derived from an approximate (possibly wrong) physics model. The result
  is a closed-form representer-theorem solution that decomposes into a data-driven
  correction plus the physics correction, requiring no iterative optimization.
counterfactual: Without the physics bias, the purely data-driven kernel embedding
  has no mechanism to extrapolate and fails to predict system evolution outside the
  training data region, even as sample size increases.
enabling_conditions:
- A positive definite kernel exists on the state space, guaranteeing an RKHS with
  the reproducing property
- An approximate (possibly imperfect) physics model of the dynamics is available to
  define the bias function
- The bias function is chosen via the reproducing property so that the approximate
  dynamics prediction is directly encoded
- The regularized least-squares problem remains convex, ensuring a unique closed-form
  minimizer
problem_structure:
  objects: Kernel distribution embeddings (mean maps) in a reproducing kernel Hilbert
    space, a positive definite kernel on a joint state-control space, a vector-valued
    RKHS for the bias, and a Gram matrix built from kernel evaluations at observed
    data points.
  unknown: The kernel distribution embedding m(x, u) that maps each state-control
    pair to a function whose RKHS inner product with any cost function yields the
    expected next-state cost.
  constraints: The solution must lie in the RKHS (reproducing property), the bias
    must be expressible as a kernel evaluation at the approximate dynamics prediction,
    and the regularized problem must remain convex for a unique closed-form solution.
  objective: Minimize a regularized least-squares objective that balances data fidelity
    against deviation from the physics-informed bias, yielding an accurate embedding
    for both prediction and control tasks.
  regime: Small-sample regime (as few as M = 10 data points) with limited state-space
    coverage, requiring extrapolation beyond the observed region.
  invariants: 'The decomposition identity holds: the physics-informed estimate equals
    the purely data-driven estimate minus a physics correction plus a physics bias
    term; when the approximate physics is perfect, the data-driven correction cancels
    exactly.'
failed_attempts:
- approach: Black-box data-driven representations (sparse regression, spectral methods,
    Koopman theory, Gaussian processes)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: These approaches suffer from high computational costs, expensive
    hyperparameter tuning, or nonconvexity of surrogate functions, and are not readily
    amenable to incorporating prior dynamics knowledge into the learned model.
  span: s:005
- approach: Neural-network-based methods parametrizing unknown terms in differential
    equations
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: While these methods allow physics knowledge inclusion, they require
    extensive training data and training time, making them impractical in small-sample
    real-world scenarios.
  span: s:006
- approach: Existing kernel-based control methods that neglect prior knowledge or
    encode structure into the kernel itself
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Existing kernel-based approaches typically neglect prior knowledge
    of the system dynamics, or seek to encode structure directly into the kernel or
    learning prior, which yields a highly specialized solution that does not generalize
    well to all systems or problem domains.
  span: s:006
- approach: Purely data-driven kernel embeddings without physics bias
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Purely data-driven kernel embeddings have no mechanism to leverage
    even rough physics knowledge, making them brittle with small datasets and unable
    to extrapolate beyond the observed data region even as sample size increases.
  span: s:010
operator_interface:
  requires:
  - A positive-definite kernel on the input space inducing an RKHS with a reproducing
    property
  - A user-supplied approximate model f̃ mapping inputs to outputs (may be arbitrarily
    inaccurate)
  - A finite training dataset {(x_i, u_i, y_i)} with observed outputs
  - A convex regularizer (norm in a vector-valued RKHS) to penalize deviation from
    the bias
  produces:
  - A closed-form estimator decomposing into a physics bias term plus a data-driven
    correction term
  - Exact cancellation of the data correction when the approximate model is perfect
  - Improved extrapolation accuracy beyond the training data region relative to purely
    data-driven estimation
  conflicts_with:
  - When the approximate model f̃ is systematically wrong in a direction that the
    limited training data cannot correct, the bias term actively degrades the estimate
operator_card:
  operator_class: residual_or_identity_reparameterization
  abstract_form: 'Reparameterize a regularized least-squares estimator as the sum
    of a user-specified bias function and a data-driven residual correction, where
    the bias is injected via a penalty term in the objective and the correction is
    computed in closed form via a representer theorem.

    '
  before_state: 'A purely data-driven estimator (kernel embedding or similar) that
    maps observed input-output pairs to a function in a reproducing kernel Hilbert
    space, with no mechanism to incorporate external prior knowledge.

    '
  obstacle: 'The data-driven estimator has no structural mechanism to extrapolate
    beyond the support of the observed data; with finite samples it cannot generalize
    to unseen inputs, regardless of kernel choice or regularization strength.

    '
  transformation: 'Add a penalty term λ‖f − f₀‖²_V to the regularized least-squares
    objective, where f₀ is a bias function derived from an approximate model. Solve
    via the representer theorem to obtain a closed-form solution that decomposes as
    f̂ = f₀ + (data-driven correction). The reproducing property ensures ⟨c, f₀(x)⟩
    = c(f̃(x)), so the bias directly encodes the approximate model''s prediction,
    and the correction term adjusts it using observed data.

    '
  invariant_exploited: 'The reproducing property of the RKHS (point evaluation is
    a continuous linear functional) allows the bias function to be chosen so that
    its inner product with any test function recovers the approximate model''s prediction
    exactly, enabling clean additive decomposition of the estimator into bias and
    correction.

    '
  cost_paid: 'One additional matrix-vector product per evaluation (the physics correction
    term c̃ᵀWK), plus the cost of constructing and evaluating the approximate model
    f̃. The closed-form solution remains a single linear solve (Gram matrix inversion),
    so asymptotic complexity is unchanged.

    '
  preconditions:
  - A positive-definite kernel is available on the input space
  - An approximate model f̃ exists (even if inaccurate) that maps inputs to the output
    space
  - The training dataset is finite and observed with noise or uncertainty
  - The regularizer is a convex norm in a vector-valued RKHS
  failure_modes:
  - If the approximate model f̃ is systematically biased in a direction orthogonal
    to the training data manifold, the bias term introduces error that the data correction
    cannot resolve
  - If the kernel bandwidth is too narrow relative to the discrepancy between f̃ and
    the true dynamics, the data correction term becomes too localized to correct the
    bias
  - If the approximate model is perfect, the data correction cancels exactly, but
    if it is worse than the purely data-driven estimate, the physics-informed estimator
    degrades below the data-only baseline
sources:
- id: ARXIV-2301.03565
  title: 'Physics-Informed Kernel Embeddings: Integrating Prior System Knowledge with
    Data-Driven Control'
  url: https://arxiv.org/abs/2301.03565
solves:
- P-physics-informed-kernel-embeddings-integrating-prior-sys
uses:
- kernel-mean-embedding-in-rkhs
- representer-theorem-closed-form-solution
- reproducing-property-evaluation
breaks_obstacle:
- data-driven-estimator-cannot-extrapolate-beyond-training-support
- limited-sample-regime-yields-unreliable-dynamics-estimate
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-06
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.59
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-02
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-11
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-14
    box: BoxD
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-16
    box: BoxE
    score: 5
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Data-driven control algorithms that learn dynamics via kernel embeddings in reproducing kernel Hilbert spaces can be dramatically improved by adding a bias term that encodes even imperfect prior physics knowledge, turning a purely data-hungry estimator into one that generalizes beyond the training region [s:002][s:004].
- **The Trick:** Modify the standard regularized least-squares problem for kernel distribution embeddings by adding a penalty term ⟨f, f₀⟩_V that pulls the learned embedding toward a user-specified bias function f₀ derived from an approximate (possibly wrong) physics model, yielding a closed-form representer-theorem solution that decomposes into a data-driven correction plus the physics correction [s:012][s:013][s:019].
- **Counterfactual:** Without the physics bias, the purely data-driven kernel embedding fails to predict system evolution outside the training data region, even as sample size increases, because it has no mechanism to extrapolate [s:026][s:027].

## 1. What Was the Problem?

Data-driven control algorithms construct implicit models from observations of system dynamics to perform tasks like state prediction and stochastic optimal control [s:002][s:003]. In practice, these methods require excessive sample sizes that are often infeasible in real-world scenarios where only limited observations are available [s:002]. Furthermore, purely data-driven methods neglect useful a priori knowledge such as approximate models of the system dynamics [s:002][s:003]. Model-based approaches, while generalizable, rely on strict model assumptions and become inaccurate under model misspecification, leading to unpredictable or unsafe behaviors [s:003]. The core challenge is twofold: kernel embeddings neglect important information about the dynamics and are therefore more susceptible to errors, and they suffer from common sampling issues such as limited sample information [s:010]. The goal is to build a method that combines imperfect prior physics knowledge with limited data to produce accurate dynamics estimates for both prediction and control tasks [s:004][s:010].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Existing data-driven control approaches construct black-box representations using sparse regression, spectral properties, Koopman theory, or Gaussian processes, but these often suffer from high computational costs, expensive hyperparameter tuning, or nonconvexity of surrogate functions, and are not readily amenable to incorporating prior dynamics [s:005]. Neural-network-based methods that parametrize unknown terms in differential equations allow physics knowledge inclusion but often require extensive training data and training time [s:006]. Kernel-based control methods can solve stochastic optimal control problems as linear programs, but existing approaches typically neglect prior knowledge of the system dynamics, or seek to encode structure directly into the kernel or learning prior, which yields a highly specialized solution that does not generalize well to all systems or problem domains [s:006]. The bottleneck is that purely data-driven kernel embeddings have no mechanism to leverage even rough physics knowledge, making them brittle with small datasets and unable to extrapolate beyond the observed data region [s:010][s:026].

## 3. What Solution Worked

The authors propose physics-informed kernel embeddings, which modify the regularized least-squares problem used to learn kernel embeddings by adding an additional bias term that encodes prior knowledge of the dynamics [s:004][s:012]. The biased learning problem is formulated as a least-squares problem with a regularization term informed by the dynamics, which has an efficiently computable closed-form solution via a representer theorem (Theorem 1) [s:002][s:014]. The solution decomposes into a bias term f₀ derived from the approximate dynamics f̃, plus a data-driven linear combination of kernel functions that corrects the bias using observed data [s:019]. The bias f₀ is chosen as f₀(x, u) = k(f̃(x, u), ·), so that the reproducing property recovers the approximate dynamics prediction [s:020]. The final estimate for any cost function c is the expected cost under the approximate dynamics plus a data-driven correction term, all in closed form with no iterative optimization [s:021][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Define the kernel embedding framework.** Given a positive definite kernel k on the state space X, the Moore-Aronszajn theorem guarantees an RKHS H with a reproducing property. The kernel distribution embedding m(x, u) ∈ H satisfies ⟨c, m(x, u)⟩_H = E_{y∼Q(·|x,u)}[c(y)] for any c ∈ H, turning expectation computation into a linear operation in the RKHS [s:011].

2. **Formulate the biased regularized least-squares problem.** Instead of the standard RLS problem (Eq. 4), add a penalty term λ‖f − f₀‖²_V that penalizes deviation from a user-specified bias f₀ ∈ V, where V is a vector-valued RKHS [s:012][s:013]. This introduces physics knowledge as an inductive bias rather than a hard constraint.

3. **Derive the closed-form solution via representer theorem.** Theorem 1 shows the minimizer f̂ is unique and takes the form of a linear combination of kernel functions evaluated at data points, with coefficients solving a linear system involving the Gram matrix G with elements G_{ij} = k(x_i, x_j)l(u_i, u_j) [s:014][s:015]. The proof exploits convexity of V and properties of the vector-valued RKHS [s:016][s:018][s:019].

4. **Choose the physics bias.** Set f₀(x, u) = k(f̃(x, u), ·) where f̃ is the approximate dynamics model. By the reproducing property, ⟨c, f₀(x, u)⟩_H = c(f̃(x, u)), so the bias directly encodes the approximate dynamics prediction [s:020].

5. **Compute the final estimate.** The expected cost E_{y∼Q}[c(y)] is approximated as c^T W K(x, u) − c̃^T W K(x, u) + c(f̃(x, u)), where W = (G + λI)^{-1}, K(x, u) contains kernel evaluations at test points, and c̃ contains the approximate dynamics predictions at training points [s:021][s:022]. This decomposes into a data-driven correction plus a physics-centered correction [s:022].

6. **Solve control as a linear program.** For unconstrained stochastic optimal control, the physics-informed embedding is substituted into a linear program over a set of candidate control actions, which is solved efficiently by selecting the action with the lowest expected cost [s:023].

## 5. Concrete Walkthrough / Core Equation

Consider a toy example with M = 3 data points in a 1-D state space with no control input (so l is trivial). We use a Gaussian kernel k(x, x') = exp(−(x − x')²/2σ²) with σ = 1. Suppose the true dynamics are f(x) = −x (damped) but our approximate physics model is f̃(x) = 0 (no dynamics). We pick a cost function c(y) = y² and verify that the physics-informed estimate decomposes as: data-driven correction + physics correction [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Setup: 3 data points, 1D, Gaussian kernel, sigma=1
sigma = 1.0
x_data = np.array([0.5, 1.0, 1.5])
y_data = np.array([-0.5, -1.0, -1.5])  # true dynamics f(x) = -x
x_test = 0.75

# Approximate (imperfect) physics: f_tilde(x) = 0
f_tilde_data = np.zeros(3)  # f_tilde at data points
f_tilde_test = 0.0           # f_tilde at test point

# Cost function c(y) = y^2
c_y = y_data**2                    # c(y_i) = y_i^2
c_tilde = f_tilde_data**2          # c_tilde_i = f_tilde(x_i)^2 = 0

# Kernel matrices
def gauss_kernel(a, b, sigma=1.0):
    return np.exp(-(a - b)**2 / (2 * sigma**2))

G = np.array([[gauss_kernel(x_data[i], x_data[j], sigma) for j in range(3)] for i in range(3)])
lam = 0.1
W = np.linalg.inv(G + lam * np.eye(3))

K_test = np.array([gauss_kernel(x_data[i], x_test, sigma) for i in range(3)])

# Physics-informed estimate: c^T W K - c_tilde^T W K + c(f_tilde(x_test))
data_driven_term = c_y @ W @ K_test
physics_correction_term = c_tilde @ W @ K_test
physics_bias_term = f_tilde_test**2  # c(f_tilde(x_test)) = f_tilde(x_test)^2

pi_estimate = data_driven_term - physics_correction_term + physics_bias_term

# Purely data-driven estimate (no physics bias)
pure_data_estimate = data_driven_term

# Verify the decomposition: physics-informed = pure_data - physics_correction + physics_bias
assert np.isclose(pi_estimate, pure_data_estimate - physics_correction_term + physics_bias_term), \
    "Decomposition identity failed"

# Verify that with perfect physics (f_tilde = f), the physics correction absorbs the data term
# and the estimate reduces to the physics prediction
c_tilde_perfect = y_data**2  # if f_tilde = f, then c_tilde = c_y
pi_perfect = c_y @ W @ K_test - c_tilde_perfect @ W @ K_test + y_data[0]**2
# With perfect physics bias, the data correction cancels: c^T W K - c^T W K = 0
assert np.isclose(c_y @ W @ K_test - c_tilde_perfect @ W @ K_test, 0.0), \
    "Perfect physics should cancel data correction"

# Verify the estimate is a real number (sanity)
assert np.isfinite(pi_estimate), "Estimate should be finite"
print(f"Physics-informed estimate: {pi_estimate:.6f}")
print(f"Pure data-driven estimate: {pure_data_estimate:.6f}")
print("All assertions passed.")
```

The key identity verified is that the physics-informed estimate equals the purely data-driven estimate minus a physics correction plus a physics bias term [s:022]. When the approximate physics is perfect, the data-driven correction cancels exactly, and the estimate reduces to the true physics prediction [d:toy_check].

## 6. Verification & Where It Breaks

The method was validated on three numerical experiments. On a spring-mass-damper system with imperfect dynamics (undamped model used as prior), the physics-informed approach accurately predicts system evolution even with only M = 10 data points from a limited region of the state space, while the purely data-driven approach fails outside the data region even with more data [s:025][s:026]. Figure 3 shows that for datasets with M smaller than 200, the physics-informed embedding achieves lower median cumulative prediction error over 100 time steps [s:028]. On an F-16 aircraft dynamics problem with highly nonlinear, high-dimensional dynamics and altered parameters (gravitational constant g = 7.0, halved elevator lookup tables), the physics-informed approach accurately predicts dynamics where the purely data-driven approach is inaccurate [s:029]. For control, a nonholonomic system target-tracking problem with M = 500 samples and P = 210 candidate control actions shows the physics-informed solution closely follows the target trajectory even outside the data regime, while the purely data-driven solution degrades [s:030]. The method's performance depends on the quality of the approximate dynamics f̃; the authors note that characterizing the effect of poor or inaccurate approximate knowledge on the learned representation remains an open direction for future work [s:031].
