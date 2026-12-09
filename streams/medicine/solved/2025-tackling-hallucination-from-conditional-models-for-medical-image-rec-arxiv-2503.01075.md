---
schema_version: '2.1'
id: ARXIV-2503.01075
kind: solved_problem
title: Tackling Hallucination from Conditional Models for Medical Image Reconstruction with DynamicDPS
year: 2025
streams:
- medicine
solved_by: Human
epistemic_status: claimed_preprint
distillation_status: trusted
source_tier: A
license: arXiv-OA
source_sha256: ad3675814286f2360ebae75c3fda7a130ac915cf14719c7ca131df4c9523935f
raw_observation:
  what_was_getting_in_the_way: Conditional generative models for medical image reconstruction produce
    hallucinations—spurious yet realistic-looking structures not present in the ground truth—especially
    in out-of-distribution regions, and these errors distort downstream clinical analyses like tissue
    volume estimation [s:003][s:014].
  what_changed: The authors combine a conditional model's initial prediction with an unconditional diffusion
    model's reverse process, starting from a data-consistency-aware intermediate time step and applying
    Wolfe's line search to adaptively set step sizes, thereby enforcing both data consistency and a broad
    anatomical prior [s:004][s:009].
  what_moved: On out-of-distribution data, DynamicDPS boosted PSNR and LPIPS by over 50% compared to conditional
    baselines, reduced brain tissue volume error by more than 15% in critical structures like the thalamus
    and hippocampus, and achieved over 80% faster inference than standard DPS (average 50 time steps vs.
    1000) [s:028][s:032][s:029].
one_sentence_insight: Hallucinations from conditional models can be systematically reduced by refining
  their output through an unconditional diffusion prior combined with explicit data consistency enforcement,
  without retraining the conditional model [s:015][s:009].
the_trick: Skip most of the reverse diffusion process by selecting an optimal starting time point per
  sample via Data-Consistency-Aware Time Selection (DCATS), then use Wolfe's line search to dynamically
  adjust step sizes—focusing compute where hallucination correction matters most [s:019][s:024]. The unconditional
  diffusion prior guides the reconstruction in the null space of the measurement operator where data provides
  no constraint, while the enhanced data consistency loss (combining ℓ₂ fidelity with Sobel edge and SSIM
  terms) corrects violations in measurement space [s:016][s:023].
counterfactual: Without DCATS and adaptive step sizes, the diffusion refinement would require the full
  1000-step reverse process with fixed step sizes, making it computationally impractical and still suboptimal
  at suppressing intrinsic hallucinations under limited iterations [s:008][s:024].
enabling_conditions:
- A pre-trained unconditional diffusion model on high-quality medical images is available to serve as
  a broad anatomical prior [s:012]
- The degradation operator A is known and differentiable, enabling explicit data consistency gradient
  computation [s:012][s:016]
- A reference dataset with average data likelihoods at each diffusion time step is available to calibrate
  DCATS time selection [s:020]
- The conditional model's output, despite containing hallucinations, is close enough to the true image
  to serve as a useful warm start [s:018]
problem_structure:
  objects: A degraded measurement y = A(x) + noise where A is a known non-invertible degradation operator
    (e.g., low-field MRI acquisition), a conditional image-quality-transfer model mapping y to a prediction
    x̂_cond, and an unconditional diffusion score network s_θ(x_t, t) trained on high-quality medical
    images.
  unknown: The true high-quality image x from which y was acquired, specifically correcting both intrinsic
    hallucinations (data consistency violations) and extrinsic hallucinations (null-space errors) in the
    conditional model's prediction.
  constraints: The degradation operator A is non-invertible, so errors in its null space are unobservable
    from measurements alone [s:013][s:014]. The diffusion reverse process must satisfy data consistency
    at each step while respecting the learned anatomical prior. Step sizes must satisfy Wolfe conditions
    (Armijo decrease and curvature bound) to ensure stable convergence [s:024][s:025].
  objective: Minimize hallucinations in the reconstructed image by jointly enforcing data consistency
    (measurement fidelity) and anatomical plausibility (diffusion prior), while keeping inference computationally
    tractable.
  regime: Out-of-distribution medical imaging where the conditional model has not seen the test distribution
    during training, with degradation operators that are ill-posed (non-invertible), requiring regularization
    from learned priors to resolve null-space ambiguity.
  invariants: The measurement y = A(x) is fixed and must be matched by the reconstruction. The unconditional
    diffusion prior encodes the manifold of anatomically plausible medical images, which does not change
    across test samples. The null space of A remains constant regardless of the input.
failed_attempts:
- approach: Conditional models (U-Net, ESRGAN) trained on in-distribution data
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: Conditional models perform well on in-distribution data but degrade sharply on out-of-distribution
    inputs, producing hallucinations precisely where they are most dangerous, because the ill-posed inverse
    problem leaves null-space errors undetected [s:028][s:006].
  span: s:028
- approach: Diffusion Posterior Sampling (DPS) with full reverse process
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: DPS requires a large number of sampling steps at inference time (e.g., T=1000), making
    it computationally expensive, and prior work extending DPS to low-field MRI further increased inference
    cost through test-time model-parameter optimization [s:007].
  span: s:007
- approach: Vanilla DPS with ℓ₂-only data consistency penalty
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: Vanilla DPS uses only an ℓ₂ penalty for data consistency, which is suboptimal for noisy
    or heavily undersampled inputs, and a single fixed step size is suboptimal for each test input, leading
    to sub-optimal convergence and inability to effectively reduce intrinsic hallucinations under a limited
    number of iterations [s:023][s:024].
  span: s:024
operator_interface:
  requires:
  - A known forward degradation operator A whose null space is non-trivial
  - A pre-trained unconditional diffusion model providing a broad prior score function s_theta(x_t, t)
  - A conditional model whose output serves as warm-start initialization (may contain hallucinations)
  - A reference dataset with pre-computed likelihood profiles at each diffusion time step for DCATS
  - A composite data-consistency loss combining fidelity, edge, and structural-similarity terms
  produces:
  - A refined reconstruction with reduced hallucinations in both intrinsic (data-inconsistent) and extrinsic
    (null-space) error modes
  - Per-sample adaptive diffusion trajectory with data-consistency-aware starting time and dynamically
    selected step sizes
  - Computational savings of >80% in diffusion steps relative to fixed-schedule posterior sampling
  conflicts_with:
  - When the unconditional diffusion prior is poorly matched to the target domain, refinement may reinforce
    prior biases rather than correct hallucinations
  - When the degradation operator A is unknown or highly nonlinear, the data-consistency gradient becomes
    intractable
  - When the conditional model output is already far from the true manifold, DCATS may select a suboptimal
    starting time step
operator_card:
  operator_class: variational_or_energy_minimization
  abstract_form: 'Refine a noisy conditional estimate by minimizing a composite energy—combining a learned
    prior score function, a multi-term data-consistency penalty, and adaptively selected step sizes via
    Wolfe conditions—over a truncated stochastic reverse-diffusion trajectory whose starting point is
    chosen per-sample by comparing data likelihood to a reference profile.

    '
  before_state: 'A conditional model produces an estimate x_hat that lies close to the training distribution
    but contains spurious structures in the null space of the degradation operator A (extrinsic hallucinations)
    and potential violations of measurement consistency (intrinsic hallucinations). The estimate is a
    single point in a high-dimensional space with no mechanism to detect or correct null-space errors.

    '
  obstacle: 'The degradation operator A is non-invertible, so its null space admits infinitely many preimages
    consistent with the observed measurement. A conditional model trained on in-distribution data cannot
    detect or correct errors in this null space, and errors are most severe out-of-distribution. Standard
    posterior sampling (DPS) requires a prohibitively large number of fixed-step diffusion iterations,
    and a single fixed step size is suboptimal across heterogeneous test samples.

    '
  transformation: '(1) Use the conditional estimate as initialization. (2) Select an optimal intermediate
    diffusion time t_optimal per sample by comparing the test data likelihood (raised to temperature power
    tau) against a reference-dataset likelihood bank at each time step, skipping the majority of the reverse
    process. (3) At each remaining time step, minimize a composite objective: the unconditional score
    function s_theta(x_t, t) guides the null-space correction toward anatomical plausibility, while a
    multi-term data-consistency loss (l2 fidelity + l2-Sobel edge + l2-SSIM) corrects measurement-space
    violations. (4) At each step, apply Wolfe line search—Armijo sufficient-decrease rule and curvature
    condition—to adaptively select the step size alpha_t, ensuring non-trivial progress without overshooting.

    '
  invariant_exploited: 'The decomposition of the reconstruction error into a range-space component (detectable
    via data consistency) and a null-space component (correctable only via a learned prior) is invariant
    under the degradation operator. The unconditional score function provides a prior over the full data
    manifold, enabling null-space correction without retraining the conditional model. The Wolfe conditions
    guarantee that each step achieves sufficient decrease while respecting curvature bounds, a property
    that holds for any continuously differentiable objective.

    '
  cost_paid: 'Requires a pre-trained unconditional diffusion model on high-quality data from the target
    domain (training cost amortized). DCATS requires a reference dataset with pre-computed likelihood
    profiles at all time steps (memory cost). The composite loss introduces three hyperparameters (tau,
    lambda_1, lambda_2) set manually. The diffusion refinement still requires ~50 steps per sample (though
    >80% fewer than the 1000-step baseline). The unconditional prior may reinforce biases if poorly matched
    to the target domain.

    '
  preconditions:
  - The forward degradation operator A is known and differentiable (or its adjoint is computable) for
    data-consistency gradient evaluation
  - A pre-trained unconditional diffusion model exists whose learned distribution covers the target reconstruction
    domain
  - A reference dataset with representative likelihood profiles is available for DCATS time-step selection
  - The conditional model output is a reasonable warm start (not arbitrarily far from the true solution)
  failure_modes:
  - If the unconditional diffusion prior is mismatched to the target domain, null-space corrections may
    introduce new hallucinations consistent with the wrong prior
  - If the degradation operator is unknown or highly nonlinear, the data-consistency gradient is intractable
    and intrinsic hallucinations cannot be corrected
  - If the DCATS temperature tau is poorly chosen, the selected starting time step may be too early (insufficient
    refinement) or too late (loss of conditional initialization benefit)
  - If the conditional model output is extremely poor, DCATS may select a degenerate starting point and
    the refinement cannot recover
  - The manually set loss weights lambda_1 and lambda_2 may not generalize across domains without re-tuning
sources:
- id: ARXIV-2503.01075
  title: Tackling Hallucination from Conditional Models for Medical Image Reconstruction with DynamicDPS
  url: https://arxiv.org/abs/2503.01075
solves:
- P-tackling-hallucination-from-conditional-models-for-medic
uses:
- diffusion-posterior-sampling
- wolfe-line-search
- data-consistency-projection
breaks_obstacle:
- conditional-model-hallucination-in-null-space
- fixed-step-size-suboptimal-convergence
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5446201c07b0
  domain_engineer:
    role: eng-14
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 69.13
  clarity_editor:
    role: eng-08
    exec_on: eng-01
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-01
    box: BoxA
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-01
    box: BoxA
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-01
    box: BoxA
    score: 4
---

## 0. One-Sentence Insight & The Trick

- **What Was Getting In The Way:** Conditional generative models for medical image reconstruction produce hallucinations—spurious yet realistic-looking structures not present in the ground truth—especially in out-of-distribution regions, and these errors distort downstream clinical analyses like tissue volume estimation [s:003][s:014].
- **What Changed:** The authors combine a conditional model's initial prediction with an unconditional diffusion model's reverse process, starting from a data-consistency-aware intermediate time step and applying Wolfe's line search to adaptively set step sizes, thereby enforcing both data consistency and a broad anatomical prior [s:004][s:009].
- **What Moved:** On out-of-distribution data, DynamicDPS boosted PSNR and LPIPS by over 50% compared to conditional baselines, reduced brain tissue volume error by more than 15% in critical structures like the thalamus and hippocampus, and achieved over 80% faster inference than standard DPS (average 50 time steps vs. 1000) [s:028][s:032][s:029].
- **One-Sentence Insight:** Hallucinations from conditional models can be systematically reduced by refining their output through an unconditional diffusion prior combined with explicit data consistency enforcement, without retraining the conditional model [s:015][s:009].
- **The Trick:** Skip most of the reverse diffusion process by selecting an optimal starting time point per sample via Data-Consistency-Aware Time Selection (DCATS), then use Wolfe's line search to dynamically adjust step sizes—focusing compute where hallucination correction matters most [s:019][s:024].
- **Counterfactual:** Without DCATS and adaptive step sizes, the diffusion refinement would require the full 1000-step reverse process with fixed step sizes, making it computationally impractical and still suboptimal at suppressing intrinsic hallucinations under limited iterations [s:008][s:024].

## 1. What Was the Problem?

Medical image reconstruction from low-quality inputs—such as low-field MRI—relies on conditional generative models that map degraded images to high-quality counterparts. However, these models hallucinate: they generate spurious structures (e.g., false sulci, contrast artifacts) that look realistic but are absent in the true anatomy [s:003][s:030]. These hallucinations arise because the inverse problem is ill-posed: the degradation operator $\mathbf{A}$ is non-invertible, so errors in its null space introduce structures that cannot be detected from measurements alone [s:013][s:014]. The authors categorize hallucinations into two types: **intrinsic** hallucinations, where the reconstruction violates data consistency (its projection onto measurement space differs from the true measurement), and **extrinsic** hallucinations, where errors in the null space of $\mathbf{A}$ introduce anatomically impossible features [s:014]. Critically, hallucinations are most severe in out-of-distribution (OOD) regions—areas the conditional model hasn't seen during training—where they can obscure or mimic clinically significant details, potentially leading to misdiagnosis [s:006][s:015]. The problem is especially dangerous because global image quality metrics like PSNR and SSIM under-penalize localized hallucinations, meaning a reconstruction can score well on standard metrics while still containing dangerous false structures [s:032].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Conditional models (U-Net, ESRGAN) perform well on in-distribution data but degrade sharply on OOD inputs, producing hallucinations precisely where they are most dangerous [s:028][s:006]. Diffusion Posterior Sampling (DPS) offers a principled Bayesian framework for hallucination reduction by combining a score-matching network as a domain prior with data consistency enforcement, but it requires a large number of sampling steps at inference time (e.g., $T=1000$), making it computationally expensive [s:007]. Prior work that extended DPS to low-field MRI enhancement incorporated test-time model-parameter optimization, further increasing inference cost [s:007]. Additionally, vanilla DPS uses only an $\ell_2$ penalty for data consistency, which is suboptimal for noisy or heavily undersampled inputs [s:023]. A key limitation across all diffusion-based approaches is sensitivity to fixed step sizes: a single fixed step size is suboptimal for each test input, leading to sub-optimal convergence and inability to effectively reduce intrinsic hallucinations under a limited number of iterations [s:024]. Existing efforts to minimize hallucinations from conditional generative models had been limited to handling OOD regions separately from in-distribution regions, rather than providing a unified correction mechanism [s:006].

## 3. What Solution Worked

DynamicDPS is a two-phase framework that integrates any conditional model with an unconditional diffusion model to systematically reduce hallucinations [s:004][s:009]. **Phase I** uses any conditional IQT model to predict a high-field-like image $\hat{x}_{cond}$ from the low-field input, which serves as a strong initialization despite still containing hallucinations [s:018]. **Phase II** refines this prediction through a diffusion-based inverse problem solver with three key innovations: (1) **DCATS** (Data-Consistency-Aware Time Selection) selects an optimal intermediate starting time point $t_{optimal}$ per sample by comparing the test data likelihood to a reference dataset's likelihood at each time step, skipping most of the reverse process [s:019][s:020]; (2) an **enhanced data consistency loss** $L_{DC}$ that combines $\ell_2$ fidelity with $\ell_2$-Sobel Edge and $\ell_2$-SSIM losses (weights $\lambda_1=0.5$, $\lambda_2=0.1$) to preserve anatomical boundaries and local structural similarity [s:023]; and (3) **Wolfe's line search** to dynamically select step size $\alpha_t$ at each time step, satisfying both the Armijo rule (non-trivial decrease) and curvature condition (no overshooting) [s:024][s:025]. The framework is model-agnostic, requires no fine-tuning of the conditional backbone, and achieves over 80% faster inference than standard DPS [s:009][s:029].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Conditional prediction provides initialization.** Any conditional IQT model maps the low-field input $\mathbf{y}$ to a high-field prediction $\hat{x}_{cond}$. This prediction may contain hallucinations but serves as a strong warm start for the diffusion refinement [s:018].

2. **DCATS selects the optimal diffusion starting point.** A memory bank stores average data likelihood at each time step $t$ from a reference dataset. At test time, the method compares the scaled likelihood $p(\mathbf{y}|\hat{\mathbf{x}}_{cond})^{\tau}$ (with temperature $\tau=0.4$) to reference likelihoods $p(\mathbf{y_{ref}}|\hat{\mathbf{x}}_{ref,0|t})$ at each $t$, selecting $t_{optimal}$ that minimizes the discrepancy. This skips most reverse diffusion steps while maintaining image quality [s:020][s:021].

3. **Diffusion prior suppresses extrinsic hallucinations.** The unconditional score function $s_{\theta}(x_t, t)$, trained on a broad high-field MRI distribution, guides the reconstruction in the null space of the measurement operator $\mathbf{A}$, ensuring anatomical plausibility where measurements provide no constraint [s:016][s:022].

4. **Data consistency term suppresses intrinsic hallucinations.** At each time step, the gradient $\nabla_{x_t}\|y - A(\hat{x}_0)\|_2^2$ enforces alignment with the observed measurement $\mathbf{y}$, correcting any violation of data consistency introduced by the conditional model [s:016][s:017].

5. **Enhanced loss preserves anatomical structure.** Beyond the $\ell_2$ data fidelity term, $\ell_2$-Sobel Edge loss ($\lambda_1=0.5$) preserves anatomical boundaries and $\ell_2$-SSIM loss ($\lambda_2=0.1$) enhances local structural similarity, addressing the suboptimality of vanilla DPS's $\ell_2$-only penalty [s:023].

6. **Wolfe's line search adapts step sizes dynamically.** At each time step, $\alpha_t$ is selected to satisfy the Armijo rule ($\phi(\alpha) \leq \phi(0) + c_1 \alpha \phi'(0)$) ensuring sufficient decrease, and the curvature condition ($|\phi'(\alpha)| \leq c_2 |\phi'(0)|$) preventing overshooting. This allows faster reduction of intrinsic hallucinations without instability [s:024][s:025].

7. **Results validate hallucination reduction.** On OOD data, DynamicDPS with ESRGAN backbone boosted PSNR and LPIPS by over 50%. Relative volumetric error for critical tissues (thalamus, hippocampus, putamen) was reduced by more than 15% across all conditional models. Inference used on average 50 time steps with U-Net vs. 1000 for DPS, achieving over 80% speedup [s:028][s:032][s:029].

## 5. Concrete Walkthrough / Core Equation

Consider the Wolfe line search conditions applied to a simple 1D quadratic objective $f(x) = \frac{1}{2}ax^2 + bx + c$ with search direction $p$. The Armijo rule requires $\phi(\alpha) \leq \phi(0) + c_1 \alpha \phi'(0)$ and the curvature condition requires $|\phi'(\alpha)| \leq c_2 |\phi'(0)|$. We verify these conditions hold for a concrete step size on a toy problem, demonstrating that Wolfe's conditions define valid upper and lower bounds on the step size [d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Toy quadratic: f(x) = 0.5 * a * x^2 + b * x + c
a, b, c = 2.0, -3.0, 1.0
x0 = 1.0  # current point
p = -a * x0 - b  # negative gradient direction: -(a*x0 + b)

# phi(alpha) = f(x0 + alpha * p)
# phi(0) = f(x0)
phi0 = 0.5 * a * x0**2 + b * x0 + c
phi_prime_0 = (a * x0 + b) * p  # gradient dot direction

c1, c2 = 0.3, 0.7  # Wolfe constants (0 < c1 < c2 < 1)

# Test alpha = 0.5
alpha = 0.5
x_alpha = x0 + alpha * p
phi_alpha = 0.5 * a * x_alpha**2 + b * x_alpha + c
phi_prime_alpha = (a * x_alpha + b) * p

# Armijo condition: phi(alpha) <= phi(0) + c1 * alpha * phi'(0)
armijo_ok = phi_alpha <= phi0 + c1 * alpha * phi_prime_0

# Curvature condition: |phi'(alpha)| <= c2 * |phi'(0)|
curvature_ok = abs(phi_prime_alpha) <= c2 * abs(phi_prime_0)

# Verify Wolfe conditions are satisfiable (at least one alpha works)
assert armijo_ok, "Armijo condition should hold for this alpha"
assert curvature_ok, "Curvature condition should hold for this alpha"
assert c1 < c2, "Wolfe constants must satisfy 0 < c1 < c2 < 1"
```
[d:toy_check]

## 6. Verification & Where It Breaks

The method was validated on the Human Connectome Project (HCP) dataset with 600 simulated low-field test images, split into in-distribution (2.8mm resolution, $\gamma=0.7$) and out-of-distribution (lower contrast $\gamma=0.4$ or lower resolution 4.2mm) subsets, plus real MRI scans acquired on a 0.36T MagSense 360 scanner [s:026]. Quantitative evaluation used PSNR, SSIM, and LPIPS metrics, with DynamicDPS outperforming U-Net, ESRGAN, and DPS baselines on both IND and OOD data [s:027][s:028]. For clinical relevance, the authors used FastSurfer to estimate brain tissue volumes and computed relative volumetric error (RVE), finding that DynamicDPS reduced volume error by more than 15% in critical tissues such as the thalamus, hippocampus, and putamen—structures prone to hallucination due to their small, variable size and lower SNR [s:032]. The ablation showing DynamicDPS alone (without any conditional backbone) still outperforms DPS on both IND and OOD validates the benefit of the dynamic data consistency formulation independent of the conditional model [s:028]. However, the method's effectiveness depends on the quality of the pre-trained diffusion model's prior distribution, and the DCATS temperature hyperparameter ($\tau=0.4$) and loss weights ($\lambda_1=0.5$, $\lambda_2=0.1$) were manually set [s:021][s:023]. The authors identify future work in automatic parameter estimation and spatially adaptive step-size weighting as needed improvements [s:034]. The framework assumes the degradation operator $\mathbf{A}$ is known and that a pre-trained diffusion model on high-quality medical data is available, which may limit applicability in domains where such priors are unavailable [s:012][s:034].
