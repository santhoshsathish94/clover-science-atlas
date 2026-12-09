---
schema_version: '2.1'
id: ARXIV-2312.00752
kind: solved_problem
title: 'Mamba: Linear-Time Sequence Modeling with Selective State Spaces'
year: 2023
streams:
- ai-solved-science
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: c0504eb56dd5f115845a1aa1745772ab892d16c46ddd0593447a29252c2fc698
one_sentence_insight: Making the state-space discretization step size depend on the input turns a fixed
  linear filter into a content-aware gated recurrence that still runs in linear time.
the_trick: By setting the SSM to its minimal form (N=1, A=-1, B=1) and making Δ input-dependent via a
  learned linear projection through softplus, zero-order-hold discretization collapses exactly to a data-dependent
  forget gate h_t = (1-g_t)h_{t-1} + g_t x_t. A hardware-aware fused kernel with parallel associative
  scan and recomputation keeps memory IO low enough to run faster than attention at long sequence lengths.
counterfactual: Without input-dependent selectivity, the SSM remains a fixed linear time-invariant convolution
  computable via FFT but cannot perform content-based reasoning such as induction-head copying or context-aware
  filtering. Naive selective scans without kernel fusion are memory-bandwidth-bound on GPUs, requiring
  O(BLDN) HBM reads/writes and making them impractically slow.
enabling_conditions:
- Minimal SSM parameterization (N=1, A=-1, B=1) that reduces continuous dynamics to a leaky integrator
- Zero-order-hold discretization that maps input-dependent Δ to a sigmoid-gated interpolation between
  state and input
- Hardware-aware fused GPU kernel performing discretization, parallel associative scan, and output projection
  entirely in SRAM
- Activation recomputation during backpropagation to avoid storing O(BLND) intermediate states in HBM
problem_structure:
  objects: Discrete-time sequence x_t of length L, hidden state h_t of dimension N per channel, continuous-time
    SSM parameters (A, B, C, Δ), and a linear projection mapping inputs to Δ.
  unknown: The selective SSM parameters and architecture that achieve content-aware filtering with linear-time
    scaling and hardware-efficient parallel computation.
  constraints: Sequence processing must scale linearly in L (not quadratically). The recurrence must be
    parallelizable on GPU hardware. Memory usage must remain comparable to FlashAttention (~16 bytes per
    token). The model must support content-based reasoning (selectivity) which breaks the convolution/FFT
    equivalence.
  objective: Match or exceed Transformer quality on language modeling, genomics, and synthetic reasoning
    tasks while maintaining linear-time scaling and GPU efficiency at long sequence lengths.
  regime: Long-sequence regime (L up to 2^20 tokens) with large model sizes (up to 1.3B parameters) and
    large token budgets (up to 26B tokens), where quadratic attention becomes prohibitive.
  invariants: The hidden state dimension N per channel remains fixed and small (N=1 in the minimal case).
    The continuous-time dynamics matrix A is fixed per channel (not input-dependent). The output equation
    remains linear in the hidden state.
failed_attempts:
- approach: Fixed (LTI) SSM models like S4 implemented as global convolution via FFT
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: S4 and similar models use time-invariant SSM parameters that produce a fixed convolution
    kernel, making them unable to adapt filtering based on input content and failing at tasks requiring
    content-based memory such as induction-head copying.
  span: s:005
- approach: Prior selective SSM models (H3, Hyena) with fixed SSM kernels
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: H3 achieved only 14.8% accuracy on induction head tasks at sequence length 2^12, demonstrating
    that fixed-kernel models cannot generalize to content-based reasoning tasks that require input-dependent
    memory decisions.
  span: s:013
- approach: Naive selective scan implementation materializing intermediate states in GPU HBM
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: A naive selective scan requires O(BLDN) memory reads and writes to GPU HBM, which is
    memory-bandwidth-bound on modern GPUs and thus extremely slow, making the approach impractical despite
    being theoretically linear in sequence length.
  span: s:006
- approach: Standard multi-head attention (MHA) for long-sequence modeling
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: Attention scales quadratically with sequence length, causing MHA-Abs to drop to 7.8%
    accuracy at sequence length 2^14 and run out of memory beyond 2^15, making it prohibitive for very
    long contexts.
  span: s:013
operator_interface:
  requires:
  - A sequential input signal representable as a 1-D sequence of vectors
  - A learnable linear projection mapping each input token to a scalar gate parameter
  - A continuous-time scalar dynamical system with known decay rate (or learnable per-channel)
  - Hardware with fast on-chip SRAM sufficient to hold fused scan kernel state
  produces:
  - A content-aware hidden state sequence computed in O(L) time and O(1) sequential depth
  - A data-dependent gating signal that interpolates between prior state and current input at each step
  - A hardware-efficient output sequence with memory footprint comparable to fused-attention implementations
  conflicts_with:
  - Tasks requiring exact content-addressable retrieval (e.g., key-value lookup) where a fixed-size recurrent
    state cannot store arbitrary associations
  - Settings where the input sequence is unordered or bidirectional and a causal-only scan is insufficient
  - Regimes requiring abrupt context-length jumps without warmup, where the scan state distribution shifts
    discontinuously
operator_card:
  operator_class: change_of_representation
  abstract_form: 'A fixed-parameter linear time-invariant recurrence is reparameterized into an input-selective
    linear time-varying recurrence by making the discretization step size a learned function of the input,
    then re-expressed as a data-dependent convex interpolation gate, preserving linear-time computability
    via an associative scan.

    '
  before_state: 'A sequence of input tokens and a fixed-parameter linear dynamical system whose transition
    kernel is input-independent, yielding a global convolution computable via FFT but incapable of content-based
    filtering or selective memory.

    '
  obstacle: 'Making the dynamical system parameters input-dependent destroys the time-invariance that
    enables the convolution/FFT equivalence, forcing a naive O(L) sequential scan that is memory-bandwidth-bound
    on hardware and cannot exploit parallelism.

    '
  transformation: '(1) Project each input token through a learned linear map and a smooth positive activation
    to produce a per-step discretization parameter. (2) Apply zero-order-hold discretization of the continuous-time
    system, which algebraically collapses to a gated interpolation h_t = (1 - g_t) h_{t-1} + g_t x_t with
    g_t in (0,1) derived from the projected input. (3) Execute the resulting recurrence via a hardware-aware
    parallel associative scan fused into a single kernel operating in fast on-chip memory, with recomputation
    of intermediate states during backpropagation to avoid storing them.

    '
  invariant_exploited: 'The associative property of the recurrence composition operator allows a sequential
    scan of length L to be computed in O(log L) parallel depth; additionally, the zero-order-hold discretization
    of a scalar exponential decay maps exactly to a sigmoid-gated convex combination, preserving the algebraic
    identity exp(-softplus(z)) = sigmoid(-z).

    '
  cost_paid: 'The state is compressed to a fixed-size vector per channel (dimension N per channel), so
    arbitrary-length content cannot be stored losslessly; the model must learn to summarize and forget,
    trading exact retrieval capacity for linear-time scaling and constant memory.

    '
  preconditions:
  - The input must be a sequential (ordered) signal where causal or selective filtering is meaningful
  - The continuous-time system must be discretizable via zero-order hold (or equivalent) with a scalar
    or per-channel decay parameter
  - The gate function must map to (0,1) to ensure a convex interpolation (stability of the recurrence)
  - On-chip SRAM must be sufficient to hold the fused kernel's working set for the given state dimension
  failure_modes:
  - When the task requires exact content-addressable memory (e.g., copying an arbitrary-length prefix),
    the fixed-size recurrent state cannot represent it, and accuracy degrades with sequence length
  - When the gate distribution becomes degenerate (g_t near 0 or 1 for all t), the recurrence either freezes
    or overwrites, losing the ability to modulate memory retention
  - When context length changes abruptly without warmup, the scan state distribution shifts, causing training
    instability
  - The selectivity is limited to the discretization parameter; if richer input-dependent dynamics (e.g.,
    input-dependent transition matrices) are needed, the scalar-gate parameterization is insufficient
  dimension_preserving: false
  bijective: false
sources:
- id: ARXIV-2312.00752
  title: 'Mamba: Linear-Time Sequence Modeling with Selective State Spaces'
  url: https://arxiv.org/abs/2312.00752
solves:
- P-mamba-linear-time-sequence-modeling-with-selective-state
uses:
- continuous-time-linear-dynamics-discretization
- parallel-associative-scan
- kernel-fusion-sram-resident-computation
- activation-recomputation-for-backward-pass
breaks_obstacle:
- selectivity-destroys-convolution-equivalence
- naive-scan-hbm-bandwidth-bottleneck
- quadratic-attention-scaling-with-sequence-length
depends_on: []
combines_with: []
provenance:
  domain_engineer:
    role: eng-02
    exec_on: eng-02
    box: BoxA
    port: '19002'
    tok_s: 61.62
  clarity_editor:
    role: eng-08
    exec_on: eng-08
    box: BoxC
  operator_normalizer:
    role: eng-10
    exec_on: eng-10
    box: BoxC
  intake_triage:
    role: eng-11
    exec_on: eng-06
    box: BoxB
---

## 0. One-Sentence Insight & The Trick

- **One-Sentence Insight:** Making the state-space model parameters (specifically the discretization step size Δ) depend on the input transforms a linear time-invariant system into a selective, input-dependent recurrence that can perform content-aware filtering while still running in linear time via a hardware-efficient parallel associative scan [s:005].
- **The Trick:** The selective SSM with minimal parameters ($N=1, A=-1, B=1$) and a learned linear projection for Δ through a softplus activation reduces exactly to a gated linear recurrence $h_t = (1-g_t)h_{t-1} + g_t x_t$ where $g_t = \sigma(\text{Linear}(x_t))$, which is a data-dependent forget gate derived from principled continuous-time discretization rather than an ad-hoc architectural choice [s:001][s:004].
- **Counterfactual:** Without input-dependent selectivity, SSMs remain equivalent to a fixed convolution computable via FFT, but they lose the ability to perform content-based reasoning such as induction-head style copying, which requires the model to decide *what* to remember based on *what* it sees [s:005][s:013].

## 1. What Was the Problem?

Sequence modeling requires processing long contexts efficiently while maintaining the ability to reason about content. Standard Transformers achieve this via attention, but attention scales quadratically with sequence length $L$, making very long sequences (e.g., 32K+ tokens) prohibitively expensive in both compute and memory [s:005]. Prior structured state-space sequence models (SSMs) like S4 achieved linear-time sequence modeling by implementing the recurrence as a global convolution via FFT, but this only works when the SSM parameters are fixed (time-invariant) — they cannot adapt based on the input content [s:005]. The core problem is therefore a tension: selectivity (input-dependent parameters) breaks the convolution structure that enables efficient parallel computation, yet selectivity is essential for tasks requiring content-aware memory such as copying, induction, and in-context reasoning [s:005][s:013]. The challenge is to design a selective SSM that retains linear-time scaling while being fast and memory-efficient on modern GPU hardware, matching or exceeding Transformer quality at scale [s:005][s:006].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

The fundamental bottleneck is that input-dependent SSM parameters destroy the convolutional equivalence. Without selectivity, SSMs can be implemented as a convolution leveraging the fast Fourier transform, which is highly parallelizable [s:005]. But once Δ (the discretization step) depends on the input $x_t$, the system becomes linear time-varying, and the convolution trick no longer applies [s:005]. Prior models like H3 and Hyena used fixed (LTI) SSM kernels and could not generalize to tasks requiring content-based memory — in induction head experiments, MHA-Abs dropped to 7.8% accuracy at sequence length $2^{14}$ and ran out of memory beyond $2^{15}$, while H3 achieved only 14.8% at $2^{12}$ [s:013]. On the hardware side, even if one implements a selective scan, a naive approach requires $O(BLDN)$ memory reads/writes to GPU HBM, which is memory-bandwidth-bound on modern GPUs and thus extremely slow [s:006][s:007]. The bottleneck was therefore both theoretical (selectivity breaks convolution) and practical (naive selective scans are hardware-inefficient).

## 3. What Solution Worked

The solution has three pillars. First, **selective SSMs**: make the discretization parameters Δ input-dependent via $s_\Delta = \text{Linear}(x_t)$ with a softplus activation, turning the SSM into a content-aware filter [s:001][s:002]. Second, **hardware-aware scan implementation**: instead of materializing intermediate states $(B, L, D, N)$ in GPU HBM, fuse the discretization, parallel associative scan, and output projection into a single GPU kernel that operates entirely in fast SRAM, reducing memory IOs by a factor of $O(N)$ [s:007]. Third, **recomputation**: during the backward pass, recompute intermediate scan states from the small inputs ($\Delta, A, B, C$) rather than storing them, which is faster than reading $O(BLND)$ elements from HBM [s:010]. Together, these yield a selective SSM that is up to 7× faster than attention at sequence length 32K and uses approximately 16 bytes of activations per token — comparable to FlashAttention-based Transformers [s:005][s:011]. The architecture stacks Mamba blocks (SSM + gated MLP) homogeneously, avoiding the need for attention layers entirely [s:023][s:024].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Start from a minimal continuous-time SSM.** Set $N=1, A=-1, B=1$, so the continuous dynamics reduce to $\dot{h}(t) = -h(t) + x(t)$, a leaky integrator [s:001].
2. **Make Δ input-dependent.** Define $\Delta_t = \text{softplus}(\text{Linear}(x_t))$, where the learnable bias is folded into the linear projection [s:002].
3. **Apply zero-order hold (ZOH) discretization.** Compute $\bar{A}_t = \exp(\Delta_t A) = \sigma(-\text{Linear}(x_t)) = 1 - \sigma(\text{Linear}(x_t))$ and $\bar{B}_t = 1 - \bar{A}_t = \sigma(\text{Linear}(x_t))$ [s:003].
4. **Obtain the gated recurrence.** The discrete update becomes $h_t = (1 - g_t) h_{t-1} + g_t x_t$ where $g_t = \sigma(\text{Linear}(x_t))$ — a data-dependent interpolation between the current state and the current input [s:004].
5. **Implement via parallel associative scan with kernel fusion.** Fuse discretization, scan, and output projection into one GPU kernel operating in SRAM, reducing IOs by $O(N)$ [s:007].
6. **Use recomputation for memory efficiency.** Recompute intermediate states during backpropagation instead of storing them, matching FlashAttention-level memory usage (~16 bytes per token per SSM layer) [s:010][s:011].
7. **Scale with standard training recipes.** Use AdamW, cosine LR decay, and GPT-3-style model sizes, with an improved recipe (RMSNorm, no bias, 5× peak LR) for best results [s:019][s:020].

## 5. Concrete Walkthrough / Core Equation

Let us verify the core gated recurrence derived in [s:004] with a concrete numerical example. We set $N=1, A=-1, B=1$, and choose a simple input sequence. The key claim is that ZOH discretization of the continuous SSM with input-dependent Δ yields exactly $h_t = (1-g_t)h_{t-1} + g_t x_t$ where $g_t = \sigma(\text{Linear}(x_t))$. [d:toy_check]

```python
# [d:toy_check]
import numpy as np

def sigmoid(x):
    return 1.0 / (1.0 + np.exp(-x))

def softplus(x):
    return np.log1p(np.exp(x))

# Minimal selective SSM: N=1, A=-1, B=1
A = -1.0
B = 1.0

# Input sequence and a simple linear projection (weight=1, bias=0)
x = np.array([0.5, -0.3, 1.2, 0.0])
linear_out = 1.0 * x  # Linear(x_t) with weight=1, bias=0

# Compute Delta_t via softplus
delta = softplus(linear_out)

# ZOH discretization
A_bar = np.exp(delta * A)  # = exp(-delta_t)
B_bar = (delta * A)**(-1) * (np.exp(delta * A) - 1.0) * delta * B  # = -(exp(delta*A) - 1) = 1 - A_bar

# Verify B_bar = 1 - A_bar
assert np.allclose(B_bar, 1.0 - A_bar), "B_bar should equal 1 - A_bar"

# Verify A_bar = sigmoid(-linear_out) = 1 - sigmoid(linear_out)
assert np.allclose(A_bar, sigmoid(-linear_out)), "A_bar should equal sigmoid(-Linear(x))"
assert np.allclose(A_bar, 1.0 - sigmoid(linear_out)), "A_bar should equal 1 - sigmoid(Linear(x))"

# Run the discrete recurrence: h_t = A_bar_t * h_{t-1} + B_bar_t * x_t
h = np.zeros_like(x)
g = sigmoid(linear_out)  # g_t = sigma(Linear(x_t))
for t in range(len(x)):
    h_prev = h[t-1] if t > 0 else 0.0
    h[t] = (1.0 - g[t]) * h_prev + g[t] * x[t]

# Verify it matches the ZOH-discretized form h_t = A_bar_t * h_{t-1} + B_bar_t * x_t
h_zoh = np.zeros_like(x)
for t in range(len(x)):
    h_prev = h_zoh[t-1] if t > 0 else 0.0
    h_zoh[t] = A_bar[t] * h_prev + B_bar[t] * x[t]

assert np.allclose(h, h_zoh), "Gated recurrence must match ZOH discretization exactly"
print("All assertions passed. Gated recurrence h_t = (1-g_t)*h_{t-1} + g_t*x_t is verified.")
```

The assertion confirms that the gated recurrence $h_t = (1-g_t)h_{t-1} + g_t x_t$ is mathematically identical to the ZOH-discretized selective SSM, validating the derivation in [s:003][s:004]. [d:toy_check]

## 6. Verification & Where It Breaks

**Verification at scale.** The Mamba architecture was validated across multiple domains: language modeling on the Pile (up to 1.3B parameters, 26B tokens), genomics on the hg38 human genome (sequence lengths up to $2^{20} = 1{,}048{,}576$), and synthetic induction-head tasks [s:016][s:030][s:033]. In scaling law experiments, Mamba outperformed Hyena, H3++, and RWKV, approaching Transformer++ performance [s:024]. In induction head experiments, Mamba achieved perfect generalization accuracy at sequence lengths where MHA variants degraded or ran out of memory [s:013]. The hardware-efficient scan implementation achieved up to 7× speedup over attention at sequence length 32K with memory usage comparable to FlashAttention [s:005].

**Where it breaks or remains open.** The selective SSM's selectivity is limited to the discretization parameters (Δ, B) — the state matrix $A$ and output matrix $C$ remain fixed per channel, which constrains the expressiveness of the state transitions [s:001][s:003]. The architecture does not natively support in-context learning the way attention does, as evidenced by the Transformer++ model still outperforming Mamba in scaling law comparisons [s:024]. Ablations show that interleaving Mamba blocks with MLP or MHA blocks yields only marginal changes, suggesting the homogeneous Mamba block is already near its architectural ceiling without attention [s:024]. For genomics at very long context lengths ($2^{18}$–$2^{20}$), sequence length warmup was necessary to stabilize training, indicating that the model may struggle with abrupt context-length jumps [s:042].
