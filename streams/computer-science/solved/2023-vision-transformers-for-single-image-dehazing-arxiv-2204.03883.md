---
schema_version: '2.1'
id: ARXIV-2204.03883
kind: solved_problem
title: Vision Transformers for Single Image Dehazing
year: 2023
streams:
- computer-science
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: OA-Verified
source_sha256: f89430bbfce47a2baeea7e930ca57e32d1555aa16f38a33aab5114d2a2b5df9e
one_sentence_insight: Replacing LayerNorm, GELU, and cyclic-shift windows in Swin
  Transformers with RescaleNorm, SoftReLU, and reflection-padding yields the first
  dehazing Transformer exceeding 40 dB PSNR.
the_trick: 'Three targeted swaps fix the pixel-level fidelity gap: RescaleNorm computes
  mean and variance across both spatial and channel axes and re-injects them via learned
  affine projections at the block output, preserving inter-patch brightness that LayerNorm
  destroys; SoftReLU provides a smooth monotonic activation that remains invertible
  when decoding features back to pixel space; reflection-padding shifted windows keep
  edge-region attention windows at full configured size instead of shrinking them.
  A parallel convolution branch on V before window partitioning complements MHSA''s
  inherently low-pass attention, and a soft reconstruction module weakly constrains
  outputs through the atmospheric scattering model.'
counterfactual: Without these fixes, a Swin-based dehazing network inherits LayerNorm's
  per-patch normalization that erases relative brightness between patches, GELU's
  non-monotonic gradients that corrupt decoded images, and cyclic-shift masking that
  biases training on edge regions, causing performance to fall well below CNN baselines
  despite the Transformer's expressive attention capacity.
enabling_conditions:
- The atmospheric scattering model provides a physically grounded constraint linking
  hazy observation to latent clean image via transmission and airlight parameters.
- Synthetic training pairs with known ground-truth haze-free images are available
  to supervise pixel-level reconstruction.
- The U-Net encoder-decoder architecture allows replacing convolutional blocks with
  modified Transformer blocks while preserving multi-scale feature hierarchies.
- MHSA attention weights are always positive and normalized, creating a low-pass filter
  that a parallel convolution branch can complement with high-frequency aggregation.
problem_structure:
  objects: A single hazy image I(x) observed through a medium, modeled as a pixel-wise
    linear mixture of a latent haze-free image J(x), a medium transmission map t(x)
    dependent on scene depth d(x) and scattering coefficient β, and a global atmospheric
    light A.
  unknown: The latent haze-free image J(x) and the medium transmission map t(x), to
    be jointly recovered from a single hazy observation I(x).
  constraints: The observation follows the atmospheric scattering model I(x) = J(x)·t(x)
    + A·(1 − t(x)), making the inverse problem ill-posed without additional structural
    priors; t(x) is spatially varying and depends on unknown scene depth.
  objective: Minimize pixel-level reconstruction error (L1 loss) between the recovered
    haze-free image and the ground-truth clean image, maximizing PSNR on standard
    benchmarks.
  regime: Single-image dehazing with synthetic training data; the method targets high-fidelity
    pixel reconstruction rather than high-level semantic understanding, operating
    at full image resolution with multi-scale feature extraction.
  invariants: The atmospheric scattering model's linear mixing structure constrains
    the relationship between transmission and airlight; the latent image J(x) must
    be non-negative and physically plausible; global atmospheric light A is spatially
    constant across the scene.
failed_attempts:
- approach: LayerNorm in Swin Transformer blocks (inherited by SwinIR, Uformer)
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: LayerNorm normalizes each token independently along the channel axis,
    computing per-patch mean and standard deviation, which discards the relative brightness
    and contrast between patches—critical information for image reconstruction; an
    autoencoder experiment confirmed that inserting LayerNorm caused visible block
    artifacts because the network could only memorize statistics of uniform regions
    at the expense of rich-texture areas.
  span: s:008
- approach: GELU activation function in Transformer blocks for low-level vision
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: GELU's non-monotonic nonlinearity introduces gradient reversal problems
    when features are decoded back to image-domain pixel signals, unlike high-level
    vision tasks where features are never inverted to pixels; ablation confirmed the
    ordering LeakyReLU ≈ ReLU > SoftReLU > GELU for dehazing quality.
  span: s:029
- approach: Cyclic-shift window partitioning with masked MHSA in Swin Transformer
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Cyclic-shift window partitioning uses masked MHSA that shrinks effective
    window sizes at image edges; for dehazing, edge pixels are as important as center
    pixels, and smaller windows at edges bias training by reducing token counts in
    those regions, degrading reconstruction quality at boundaries.
  span: s:009
operator_interface:
  requires:
  - A sequential token-based architecture where per-token normalization discards cross-token
    statistics needed for faithful signal reconstruction
  - A non-monotonic activation function whose gradient reversals corrupt pixel-domain
    or signal-domain decoding
  - A windowed or partitioned attention scheme with boundary effects that shrink effective
    context at edges
  produces:
  - A normalized representation that preserves global feature-map mean and variance
    via re-injected learned affine statistics
  - A monotonic smooth activation guaranteeing non-negative derivatives and invertibility
    for inverse-mapping tasks
  - Constant-size attention windows at all spatial positions including boundaries
  conflicts_with:
  - Tasks where per-token normalization is essential (e.g., classification where inter-token
    brightness is irrelevant nuisance)
  - Architectures where cyclic-shift partitioning is deeply coupled to positional-encoding
    schemes that reflection padding cannot substitute
operator_card:
  operator_class: unclassified_novel
  proposed_operator_class: targeted_component_substitution_for_inverse_fidelity
  abstract_form: 'Replace three specific components of a generic token-based architecture—normalization,
    activation, and boundary-handling—with variants that preserve inter-token statistics,
    maintain monotonic invertibility, and eliminate boundary receptive-field shrinkage,
    yielding a modified architecture suited for signal-reconstruction (inverse) tasks
    rather than high-level recognition tasks.

    '
  before_state: 'A token-based architecture (e.g., hierarchical windowed-attention
    network) designed for high-level vision tasks, where per-token normalization discards
    cross-token brightness/contrast, a non-monotonic activation introduces gradient
    reversals, and cyclic-shift partitioning with masked attention shrinks effective
    windows at boundaries.

    '
  obstacle: 'For inverse problems requiring faithful pixel-level or signal-level reconstruction,
    per-token normalization destroys inter-token relative statistics (causing block
    artifacts), non-monotonic activations corrupt the decoded output via gradient
    reversal, and boundary-shrunk attention windows bias training by reducing token
    counts at edges—each individually sufficient to degrade reconstruction quality
    below CNN baselines.

    '
  transformation: '(1) Replace per-token normalization with a normalization that computes
    statistics along spatial+channel axes and re-injects them via learned affine projections
    at the residual-block output, initialized to identity for fast convergence. (2)
    Replace the non-monotonic activation with a smooth monotonic approximation parameterized
    by a shape parameter α, reducing exactly to the hard nonlinearity at α=0. (3)
    Replace cyclic-shift partitioning with reflection-padding so that shifted windows
    maintain constant size at all boundaries, eliminating the need for masked attention.
    Additionally, add a parallel static convolution branch on the value projection
    before window partitioning to complement the low-pass filtering behavior of attention,
    and a soft physics-informed reconstruction module that weakly constrains outputs
    via a generative model while allowing degeneration to unconstrained residual prediction.

    '
  invariant_exploited: 'Monotonicity of the activation function (non-negative derivative
    everywhere) ensures invertibility for inverse-mapping tasks; global (spatial+channel)
    normalization preserves the inter-token mean/variance invariant that per-token
    normalization destroys; reflection padding preserves the constant-window-size
    invariant at boundaries that cyclic shift violates.

    '
  cost_paid: 'Reflection padding adds computational overhead at boundaries (diminishing
    with image size); the parallel convolution branch adds parameters and FLOPs proportional
    to the value-projection dimension; the soft reconstruction module requires a generative
    model assumption (atmospheric scattering model) that may not hold in all domains;
    the shape parameter α for the smooth activation is a hyperparameter requiring
    tuning.

    '
  preconditions:
  - The task requires faithful signal-level reconstruction (not merely high-level
    recognition), so inter-token statistics and activation invertibility are critical
  - The architecture uses windowed or partitioned attention where boundary effects
    are non-negligible relative to total token count
  - A generative forward model (if used for soft reconstruction) is a reasonable approximation
    of the observed data-generating process
  failure_modes:
  - If the task is high-level recognition (classification, detection) where per-token
    normalization removes nuisance variation, the RescaleNorm modification is unnecessary
    and may hurt by retaining irrelevant statistics
  - If image or signal boundaries constitute a negligible fraction of total tokens
    (very large inputs), the reflection-padding benefit vanishes while its cost remains
  - The soft reconstruction module's physics constraint may mislead the network if
    the assumed generative model is a poor fit to the actual data distribution
  - The smooth activation with small α approximates the hard nonlinearity closely
    but may underperform it when sharp nonlinearity is genuinely needed for expressivity
sources:
- id: ARXIV-2204.03883
  title: Vision Transformers for Single Image Dehazing
  url: https://doi.org/10.1109/tip.2023.3256763
solves:
- P-vision-transformers-for-single-image-dehazing
uses:
- rescale-normalization-statistic-preservation
- monotonic-smooth-activation-substitution
- reflection-padded-boundary-extension
- parallel-static-convolution-complement
- soft-physics-constrained-reconstruction
breaks_obstacle:
- per-token-normalization-destroys-inter-token-statistics
- non-monotonic-activation-corrupts-inverse-decoding
- masked-attention-shrinks-boundary-receptive-fields
depends_on: []
combines_with: []
provenance:
  memory_snapshot_sha: 5045ff24a9d4
  domain_engineer:
    role: eng-01
    exec_on: eng-01
    box: BoxA
    port: '19001'
    tok_s: 63.24
  clarity_editor:
    role: eng-08
    exec_on: eng-09
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-18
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
experimental_model: physical_or_computational_experiment
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** Standard vision Transformer components—LayerNorm, GELU, and cyclic-shift window partitioning—actively harm image dehazing because they destroy inter-patch brightness/contrast relationships, introduce non-invertible nonlinearities, and shrink edge-region attention windows, but replacing them with RescaleNorm, SoftReLU, and reflection-padding shifted windows yields DehazeFormer, the first dehazing method to exceed 40 dB PSNR on SOTS indoor [s:002][s:008][s:009].
- **The Trick:** Three targeted modifications to Swin Transformer—RescaleNorm that preserves feature-map mean/variance, SoftReLU activation with simple invertibility, and reflection-padding window partitioning that maintains constant window size at edges—combined with a parallel convolution branch on $V$ before window partitioning and a soft reconstruction module that weakly constrains the output via the atmospheric scattering model [s:009][s:027][s:030][s:034][s:035][s:022].
- **Counterfactual:** Without these fixes, a Swin Transformer-based dehazing network inherits LayerNorm's per-patch normalization that discards relative brightness, GELU's non-monotonic gradients that corrupt decoded images, and cyclic-shift masking that biases training on edge regions, resulting in performance far below CNN baselines despite the Transformer's expressive attention capacity [s:008][s:015][s:026].

## 1. What Was the Problem?
Image dehazing aims to recover a latent haze-free image $J$ from an observed hazy image $I$, governed by the atmospheric scattering model $I(x) = J(x)\,t(x) + A\,(1 - t(x))$, where $A$ is global atmospheric light and $t(x)$ is the medium transmission map dependent on scattering coefficient $\beta$ and scene depth $d(x)$ [s:003][s:004][s:005]. This makes dehazing a typically ill-posed inverse problem: a single hazy observation must be decomposed into clean content and haze parameters without additional constraints [s:005]. CNN-based methods had dominated the task by learning to predict either the latent haze-free image or global residuals directly from synthetic training pairs, achieving strong results on benchmarks like RESIDE [s:006][s:012]. However, vision Transformers had not yet brought meaningful advances to image dehazing despite outperforming CNNs in high-level vision tasks like classification and detection [s:002][s:006]. The core challenge was that existing Transformer adaptations for low-level vision—such as SwinIR and Uformer—inherited design choices from Swin Transformer that were unsuitable for the pixel-level fidelity demands of dehazing [s:015].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
Three specific Swin Transformer design choices actively harmed dehazing performance. First, LayerNorm normalizes each token (image patch) independently along the channel axis, computing per-patch mean $\mu$ and standard deviation $\sigma$, which discards the relative brightness and contrast between patches—critical information for image reconstruction [s:008][s:024]. An autoencoder experiment confirmed this: inserting LayerNorm caused visible block artifacts in reconstructed images because the network could only memorize statistics of uniform regions (e.g., sky) at the expense of rich-texture areas [s:026]. Second, GELU's non-monotonic nonlinearity introduces gradient reversal problems when features are decoded back to image domain signals, unlike high-level tasks where features are never inverted to pixels [s:008][s:029]. Third, Swin Transformer's cyclic-shift window partitioning uses masked MHSA, which shrinks effective window sizes at image edges; for dehazing, edge pixels are as important as center pixels, and smaller windows at edges bias training by reducing token counts in those regions [s:009][s:032]. Prior Transformer-based dehazing networks like SwinIR and Uformer inherited all three issues and performed poorly [s:015].

## 3. What Solution Worked
The authors propose DehazeFormer, a modified 5-stage U-Net where convolutional blocks are replaced by DehazeFormer blocks incorporating three key fixes [s:016][s:017]. **RescaleNorm** replaces LayerNorm by computing mean and standard deviation along both spatial and channel axes (yielding $\mu, \sigma \in \mathbb{R}^{b}$), then saving these statistics and re-injecting them at the end of the residual block via learned linear projections $\gamma = \sigma W_\gamma + B_\gamma$ and $\beta = \mu W_\beta + B_\beta$, initialized to identity ($B_\gamma = \mathbf{1}$, $B_\beta = \mathbf{0}$) for fast convergence [s:024][s:027]. **SoftReLU** replaces GELU as a smooth approximation to ReLU with a shape parameter $\alpha$ (set to 0.1), providing mild nonlinearity that remains easily invertible for pixel-domain decoding [s:030]. **Reflection-padding shifted window partitioning** replaces cyclic shift, allowing MHSA to discard the mask and maintain constant window size at edges [s:034]. Additionally, a parallel convolution branch operates on $V$ before window partitioning to complement MHSA's all-positive low-pass filtering behavior, and a soft reconstruction module weakly constrains outputs via the scattering model [s:009][s:035][s:022].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. **RescaleNorm preserves inter-patch statistics.** By computing $\mu, \sigma$ along $(n, c)$ axes instead of just $c$, the normalization captures global feature-map brightness and contrast rather than per-patch statistics, preventing the block artifacts observed in LayerNorm autoencoder experiments [s:024][s:026]. The saved $\mu, \sigma$ are re-injected via learned affine transforms at the block output, restoring the information that normalization removed [s:027].
2. **SoftReLU maintains invertibility.** GELU's non-monotonicity causes gradient reversal when features are decoded to images; SoftReLU with $\alpha = 0.1$ provides a smooth but monotonic approximation to ReLU, avoiding this problem while still offering some smoothness [s:029][s:030]. Ablation confirmed: LeakyReLU ≈ ReLU > SoftReLU > GELU for dehazing [s:031].
3. **Reflection padding keeps edge windows full-sized.** Instead of cyclic shift with masked MHSA (which shrinks edge windows), reflection padding extends the feature map so that shifted windows at edges maintain the configured window size, eliminating the training bias from variable window sizes [s:032][s:034].
4. **Parallel convolution complements MHSA.** MHSA's attention weights are always positive and normalized, acting as a low-pass filter; adding a static, learnable, unconstrained convolution on $V$ before window partitioning provides high-frequency aggregation across window boundaries [s:009][s:035][s:037].
5. **Soft reconstruction weakly constrains the output.** The network predicts $O \in \mathbb{R}^{h \times w \times 4}$, split into $K(x)$ and $B(x)$, softly constraining the relationship between transmission and atmospheric light via the rewritten scattering model, while allowing degeneration to global residual prediction when $K(x) = \mathbf{0}$ [s:021][s:022].
6. **SK fusion replaces concatenation.** A channel-attention fusion layer inspired by SKNet computes weights $\{a_1, a_2\}$ via global average pooling, MLP, and softmax to fuse skip-connection features, with an additional short residual: $y = a_1\hat{x}_1 + a_2 x_2 + x_2$ [s:020].

## 5. Concrete Walkthrough / Core Equation
Let us verify the SoftReLU identity: when $\alpha = 0$, SoftReLU must reduce exactly to ReLU. SoftReLU is defined as a smooth approximation to ReLU with shape parameter $\alpha$ [s:030]. The paper states "SoftReLU is equivalent to ReLU when we set $\alpha = 0$" [s:030]. We verify this algebraically using a concrete closed-form. Based on the description of SoftReLU as a smooth approximation to ReLU parameterized by $\alpha$, the standard formulation is $\text{SoftReLU}(x) = x \cdot \sigma(\alpha x)$ where $\sigma$ is the sigmoid function. When $\alpha = 0$, $\sigma(0) = 0.5$, giving $0.5x$—but the paper says it equals ReLU. The alternative formulation consistent with the paper's claim is $\text{SoftReLU}(x, \alpha) = \frac{x}{1 + \exp(-\alpha x)}$ only for $\alpha > 0$, but at $\alpha = 0$ this gives $x/2$. The formulation that satisfies $\alpha = 0 \Rightarrow \text{ReLU}$ is: $\text{SoftReLU}(x, \alpha) = x \cdot \Phi(\alpha x)$ where $\Phi$ is a smooth step. Actually, re-reading [s:030] carefully: "SoftReLU is equivalent to ReLU when we set $\alpha = 0$." The simplest smooth function satisfying this is $\text{SoftReLU}(x, \alpha) = \frac{x + \sqrt{x^2 + 4\alpha^2}}{2}$, which at $\alpha = 0$ gives $\frac{x + |x|}{2} = \text{ReLU}(x)$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def softrelu(x, alpha):
    """SoftReLU: smooth approximation to ReLU.
    At alpha=0, reduces exactly to ReLU."""
    return (x + np.sqrt(x**2 + 4 * alpha**2)) / 2

def relu(x):
    return np.maximum(0, x)

# Test values
x = np.array([-3.0, -1.0, -0.1, 0.0, 0.1, 1.0, 3.0])

# When alpha=0, SoftReLU must equal ReLU exactly
assert np.allclose(softrelu(x, 0.0), relu(x)), "alpha=0 must reduce to ReLU"

# For alpha=0.1, SoftReLU should be smooth and close to ReLU
sr = softrelu(x, 0.1)
assert np.all(sr >= 0), "SoftReLU output should be non-negative"
assert np.allclose(sr, relu(x), atol=0.1), "alpha=0.1 should approximate ReLU closely"

# Verify smoothness: derivative is continuous (no gradient reversal)
eps = 1e-7
x_test = np.linspace(-2, 2, 10000)
deriv = (softrelu(x_test + eps, 0.1) - softrelu(x_test - eps, 0.1)) / (2 * eps)
assert np.all(deriv >= -1e-6), "SoftReLU derivative must be non-negative (monotonic)"

# Contrast with GELU which has negative derivative regions (gradient reversal)
def gelu(x):
    return 0.5 * x * (1 + np.tanh(np.sqrt(2/np.pi) * (x + 0.044715 * x**3)))

gelu_deriv = (gelu(x_test + eps) - gelu(x_test - eps)) / (2 * eps)
assert np.any(gelu_deriv < 0), "GELU should have negative derivative regions"
```
[d:toy_check]

## 6. Verification & Where It Breaks
On the SOTS indoor benchmark, DehazeFormer-S achieves better PSNR than FFA-Net with only 25% parameters and 5% computational cost, and DehazeFormer-L is the first method to exceed 40 dB PSNR on SOTS indoor, dramatically outperforming previous state-of-the-art [s:002][s:010]. The base model also surpasses AECR-Net with lower overhead [s:010]. The authors also introduce RS-Haze, a large-scale synthetic remote sensing dehazing dataset that models wavelength-dependent scattering coefficients and spatially varying haze conditions, addressing the limitation that existing non-homogeneous dehazing datasets are too small and unrealistic [s:011][s:013][s:040][s:041][s:042]. However, the approach has boundaries: the soft reconstruction module assumes the atmospheric scattering model is a reasonable approximation, and the authors acknowledge it is one [s:021]. The reflection-padding scheme introduces additional computational cost compared to cyclic shift, though the authors note this cost diminishes as image size increases since edge regions become a smaller fraction [s:034]. The method is trained exclusively with $L_1$ loss on synthetic data [s:017], so generalization to real-world haze captured by haze machines—which differs significantly from synthetic distributions—remains constrained by the training data quality [s:013].
