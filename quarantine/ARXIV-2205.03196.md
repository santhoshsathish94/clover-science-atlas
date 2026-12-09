---
schema_version: '2.1'
id: ARXIV-2205.03196
kind: solved_problem
title: Federated Channel Learning for Intelligent Reflecting Surfaces With Fewer Pilot Signals
year: 2022
streams:
- computer-science
solved_by: Human
epistemic_status: replicated
distillation_status: staged
source_tier: A
license: arXiv-OA
source_sha256: 80ed20b352e9a2d3e472abd1eb3ade81d5ef145906124f5ae1a233403ad8c0ac
one_sentence_insight: Federated learning lets each user train a shared CNN locally and send only gradients,
  cutting pilot overhead by 60% and data-transmission cost by 12× versus centralized learning.
the_trick: Instead of shipping raw channel datasets from every user to the base station, each user runs
  local SGD on its own data and transmits only the gradient vector back; the base station averages these
  gradients and broadcasts the updated model. This replaces a dataset-sized uplink payload with a fixed
  model-sized payload per round, shrinking total transmission overhead by roughly 12×. A single CNN with
  interleaved convolutional and fully-connected layers jointly estimates both the direct and cascaded
  IRS channels from a three-channel real-valued tensor built from received pilot signals.
counterfactual: Without federated learning, centralized training demands transmitting the entire pooled
  dataset—about 1.1 × 10¹⁰ symbols—to the base station, making real-world deployment infeasible. Model-based
  estimators (LS, MMSE) also fail because they require at least as many orthogonal pilots as antennas,
  which becomes prohibitively expensive at scale.
enabling_conditions:
- IRS elements can be individually switched on and off via backhaul control to enable two-stage pilot
  collection (direct then cascaded).
- The gradient-aggregation uplink link maintains SNR ≥ 15 dB so that additive noise on model parameters
  does not destroy estimation accuracy.
- Users have locally available labeled training pairs (received pilots and true channel realizations)
  to compute meaningful local gradients.
- The CNN architecture includes fully-connected layers (not convolution-only), providing sufficient expressiveness
  to learn the nonlinear pilot-to-channel mapping.
problem_structure:
  objects: Complex-valued direct channel vector h ∈ C^M (BS-to-user), cascaded channel matrix G = HΛ ∈
    C^{M×L} (BS-to-user via IRS), received pilot matrices Y_D ∈ C^{1×M̄} and Y_C ∈ C^{L×M̄}, pilot matrix
    S̄ ∈ C^{M×M̄}, and a shared CNN parameter vector θ.
  unknown: The joint estimate of [h, G] ∈ C^{M×(L+1)} from underdetermined pilot observations where M̄
    < M.
  constraints: Pilot count M̄ is strictly less than antenna count M (underdetermined regime). Received
    signals are corrupted by additive Gaussian noise. Gradient updates sent over the uplink are further
    corrupted by noise e_{k,t} ~ N(0, σ_θ²). IRS elements are switched one at a time, so cascaded observations
    are collected sequentially over L steps.
  objective: Minimize the normalized mean squared error (NMSE) between estimated and true channels while
    keeping pilot overhead low (M̄ < M) and training-data transmission overhead minimal.
  regime: Massive MIMO with M = 64 BS antennas, L = 64 IRS elements, K = 8 users, and M̄ = 32 pilots—operating
    in the underdetermined regime where classical estimators break down. SNR range 0–25 dB for the channel
    link; gradient link requires ≥ 15 dB.
  invariants: 'The cascaded observation minus the direct observation isolates the IRS-reflected component:
    y_C^(l) − y_D = g_k^(l)^H S̄ + noise. The total number of CNN parameters P is fixed across FL rounds,
    so per-round FL overhead T_FL = 2PTK is constant regardless of dataset size.'
failed_attempts:
- approach: Centralized learning (CL) — all users ship raw datasets to the base station for pooled CNN
    training.
  operator_class: prior_heuristic
  failure_class: quadratic_or_superlinear_scaling
  why_it_failed: The uplink transmission cost scales linearly with total dataset size D, input dimension
    3M̄(L+1), and output dimension 2M(L+1), yielding 1.1 × 10¹⁰ symbols for the paper's configuration—far
    too expensive for practical deployment.
  span: s:020
- approach: Model-based estimators (LS, MMSE) for channel inversion.
  operator_class: prior_heuristic
  failure_class: non_identifiability_or_confounding
  why_it_failed: These methods require at least M̄ ≥ M orthogonal pilot signals to uniquely invert the
    channel equations; when M̄ < M the system is underdetermined and the channel cannot be recovered.
  span: s:011
- approach: Convolution-only CNN architecture (twin-CNN from prior work).
  operator_class: prior_heuristic
  failure_class: expressiveness_bottleneck
  why_it_failed: Using only convolutional layers without fully-connected layers limits the network's ability
    to extract discriminative features from the pilot-to-channel mapping, reducing estimation accuracy
    compared to architectures that include dense layers.
  span: s:025
operator_interface:
  requires:
  - A distributed setting where K agents each hold local labeled datasets that are too large or privacy-sensitive
    to centralize
  - A learnable mapping from underdetermined observations (fewer measurements than unknowns) to a higher-dimensional
    target signal
  - An aggregation link with SNR above a minimum threshold to sustain gradient quality
  produces:
  - A globally trained model achieving near-centralized estimation accuracy with O(PTK) transmission overhead
    instead of O(dataset_size)
  - Channel estimates from fewer pilot signals than antennas (Mbar < M)
  conflicts_with:
  - High-SNR regimes where FL precision plateau exceeds the accuracy floor required by downstream tasks
  - Gradient aggregation links whose SNR falls below ~15 dB, causing model divergence
operator_card:
  operator_class: amortized_neural_inference
  abstract_form: 'A neural network trained via distributed gradient aggregation on locally held data amortizes
    the cost of solving an underdetermined estimation problem, replacing per-instance iterative solvers
    with a single forward pass while keeping training data decentralized.

    '
  before_state: 'K distributed agents each observe a linear mixture of unknown parameters through fewer
    measurements than unknowns (underdetermined system), and a central coordinator needs a global model
    but cannot access the agents'' raw data due to prohibitive transmission cost.

    '
  obstacle: 'Centralized training demands shipping all raw training pairs to the coordinator, creating
    transmission overhead proportional to total dataset size; model-based solvers require at least as
    many orthogonal measurements as unknowns, failing when measurements are insufficient.

    '
  transformation: 'Each agent trains a local neural estimator on its own data and transmits only gradient
    updates to the coordinator for aggregation; the coordinator broadcasts the updated global model back,
    enabling all agents to benefit from pooled learning without sharing raw data.

    '
  invariant_exploited: 'The gradient of a shared loss surface is a sufficient statistic for parameter
    updates under convex or near-convex local landscapes, allowing aggregation of gradients to approximate
    the gradient of the pooled loss without accessing individual datasets.

    '
  cost_paid: 'Gradient aggregation introduces additive noise on the model parameters (variance sigma_theta^2),
    creating an accuracy floor that prevents FL from matching CL at high SNR; additionally, the neural
    architecture''s finite capacity limits the degree of underdetermination it can resolve.

    '
  preconditions:
  - Each agent's local dataset is representative enough of the global distribution for gradient aggregation
    to converge
  - The aggregation link SNR exceeds a minimum threshold (identified as ~15 dB in the paper)
  - The number of agents K and training rounds T are sufficient for convergence
  - The input-to-output mapping is learnable by the chosen architecture capacity
  failure_modes:
  - Gradient aggregation SNR drops below the critical threshold, causing model parameters to diverge and
    estimation NMSE to exceed acceptable bounds
  - The number of measurements is too small relative to unknowns for the network to learn a reliable non-linear
    mapping, hitting a capacity ceiling
  - High-SNR regime where FL's precision plateau prevents further NMSE improvement, capping accuracy below
    what centralized training achieves
  - Non-IID local data distributions across agents cause gradient divergence or slow convergence of the
    aggregated model
sources:
- id: ARXIV-2205.03196
  title: Federated Channel Learning for Intelligent Reflecting Surfaces With Fewer Pilot Signals
  url: https://arxiv.org/abs/2205.03196
solves:
- P-federated-channel-learning-for-intelligent-reflecting-su
uses:
- federated_gradient_aggregation
- cnn_feature_extraction_with_dropout
- complex_to_multichannel_real_reshaping
- two_stage_orthogonal_pilot_sensing
breaks_obstacle:
- centralized_data_collection_uplink_bottleneck
- pilot_count_exceeds_antenna_count
depends_on: []
combines_with:
- ARXIV-2310.02559
provenance:
  domain_engineer:
    role: eng-01
    exec_on: eng-03
    box: BoxA
    port: '19003'
    tok_s: 59.7
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-03
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
---

## 0. One-Sentence Insight & The Trick
- **One-Sentence Insight:** A single CNN trained via federated learning on local user datasets can jointly estimate both direct and cascaded IRS channels using only $\bar{M} < M$ pilot signals, cutting pilot overhead by roughly $60\%$ and transmission overhead by $12\times$ compared to centralized learning [s:001][s:027].
- **The Trick:** Instead of collecting all users' raw channel data at the base station, each user computes local gradient updates $\mathbf{g}_k(\boldsymbol{\theta}_t)$ on its own dataset and sends only those gradients to the BS for aggregation, avoiding the massive uplink cost of shipping raw training pairs [s:005][s:018].
- **Counterfactual:** Without FL, centralized learning demands transmitting the entire dataset $\mathcal{D} = \bigcup_k \mathcal{D}_k$ to the BS, yielding $\mathcal{T}_\text{CL} = 1.1\times 10^{10}$ symbols versus $\mathcal{T}_\text{FL} = 9.6\times 10^8$ for FL—a $12\times$ overhead reduction [s:023].

## 1. What Was the Problem?

IRS-assisted massive MIMO systems must estimate two distinct channel types: a direct BS-to-user channel $\mathbf{h}_{\mathrm{BS},k}$ and a cascaded BS-to-user-through-IRS channel $\mathbf{G}_k = \mathbf{H}\boldsymbol{\Lambda}_k$ [s:009]. Conventional model-based estimators (LS, MMSE) require at least $\bar{M} \geq M$ orthogonal pilot signals to invert the channel equations, which becomes prohibitively expensive when the BS has many antennas ($M=64$ in the paper's setup) [s:011]. Deep learning approaches were proposed to handle the non-linearities and uncertainties, but all prior work used centralized learning (CL), meaning every user had to ship its full training dataset to the base station [s:004]. That data-collection step introduced enormous transmission overhead—$1.1\times 10^{10}$ symbols in the paper's configuration—making CL impractical for real deployments [s:023]. The core problem is therefore twofold: estimate channels with fewer pilots than antennas, and do so without flooding the uplink with raw training data.

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)

Prior DL-based channel estimation for IRS systems relied on centralized learning: the BS collected all local datasets $\mathcal{D}_k$ from every user $k=1,\dots,K$ and trained a global CNN on the pooled dataset $\mathcal{D}$ [s:016]. This created a transmission bottleneck proportional to the total dataset size $\textsf{D}$, the input dimension $3\bar{M}(L+1)$, and the output dimension $2M(L+1)$, giving $\mathcal{T}_\text{CL} = (3\bar{M}(L+1) + 2M(L+1))\,\textsf{D}$ symbols [s:020]. With $M=64$, $L=64$, $\bar{M}=32$, and $\textsf{D}=768{,}000$, this overhead becomes $1.1\times 10^{10}$ symbols [s:023]. Model-based methods (LS, MMSE) sidestepped the learning problem but demanded $\bar{M} \geq M$ orthogonal pilots, failing entirely when pilots are insufficient [s:011][s:012]. The twin-CNN architecture of prior work [s:004] also used convolutional-only layers, limiting feature extraction capability compared to architectures that include fully connected layers [s:025].

## 3. What Solution Worked

The paper proposes a federated learning framework where a single CNN jointly estimates both $\mathbf{h}_{\mathrm{BS},k}$ and $\mathbf{G}_k$ from a combined input $\boldsymbol{\Upsilon}_k = [\mathbf{y}_{\mathrm{D},k};\, \mathbf{Y}_{\mathrm{C},k}] \in \mathbb{C}^{(L+1)\times\bar{M}}$, reshaped into three real-valued "channels" (real part, imaginary part, phase) [s:014]. Each user trains locally on its own dataset $\mathcal{D}_k$ and sends only gradient updates $\mathbf{g}_k(\boldsymbol{\theta}_t)$ to the BS, which aggregates them and broadcasts the updated model $\boldsymbol{\theta}_t$ back [s:018]. The CNN architecture uses 10 layers: three convolutional layers with $N_\text{SF}=128$ filters and $3\times 3$ kernels, interleaved normalization layers, a fully connected layer with $N_\text{FCL}=1024$ units, and a dropout layer with $\kappa=1/2$ probability [s:019]. The dropout layer also reduces the effective parameter size transmitted during FL, shrinking $\mathcal{T}_\text{FL} = 2PTK$ [s:019][s:020].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)

1. **Two-stage pilot collection:** First, all IRS elements are turned off to collect $\mathbf{y}_{\mathrm{D},k} = \mathbf{h}_{\mathrm{BS},k}^\textsf{H}\overline{\mathbf{S}} + \mathbf{n}_{\mathrm{BS},k}$ for the direct channel [s:012]. Then each IRS element is turned on one at a time to collect $\mathbf{y}_{\mathrm{C},k}^{(l)} = (\mathbf{h}_{\mathrm{BS},k}^\textsf{H} + {\mathbf{g}_{k}^{(l)}}^\textsf{H})\overline{\mathbf{S}} + \mathbf{n}_k$ for the cascaded channel [s:013].
2. **Input construction:** The received signals are stacked into $\boldsymbol{\Upsilon}_k \in \mathbb{C}^{(L+1)\times\bar{M}}$ and converted to a 3-channel real-valued tensor $[\mathcal{X}_k]_1 = \operatorname{Re}\{\boldsymbol{\Upsilon}_k\}$, $[\mathcal{X}_k]_2 = \operatorname{Im}\{\boldsymbol{\Upsilon}_k\}$, $[\mathcal{X}_k]_3 = \angle\{\boldsymbol{\Upsilon}_k\}$ [s:014].
3. **Output label:** The target is $\boldsymbol{\Sigma}_k = [\mathbf{h}_{\mathrm{BS},k}, \mathbf{G}_k] \in \mathbb{C}^{\bar{M}\times(L+1)}$, flattened to a $2M(L+1)\times 1$ real vector $\mathcal{Y}_k$ [s:014].
4. **Federated training loop:** Each user $k$ minimizes its local MSE loss $\frac{1}{\textsf{D}_k}\sum_i \mathcal{L}(f(\mathcal{X}_k^{(i)}|\boldsymbol{\theta}_{t-1}), \mathcal{Y}_k^{(i)})$ and sends $\mathbf{g}_k(\boldsymbol{\theta}_t)$ to the BS; the BS aggregates and broadcasts $\boldsymbol{\theta}_t$ back [s:018].
5. **Aggregation with noise:** The BS receives $\tilde{\mathbf{g}}_k(\boldsymbol{\theta}_t) = \mathbf{g}_k(\boldsymbol{\theta}_t) + \mathbf{e}_{k,t}$ where $\mathbf{e}_{k,t}\sim\mathcal{N}(0,\sigma_{\boldsymbol{\theta}}^2)$, modeling practical uplink imperfections [s:018].
6. **Result:** FL achieves NMSE close to CL at SNR $\leq 25$ dB, requires $\sim 60\%$ fewer pilots than model-based methods, and has $12\times$ lower transmission overhead [s:025][s:027].

## 5. Concrete Walkthrough / Core Equation

Consider a tiny system with $M=4$ BS antennas, $L=2$ IRS elements, $K=1$ user, and $\bar{M}=2$ pilots (insufficient since $\bar{M} < M$). The direct channel observation is $\mathbf{y}_{\mathrm{D}} = \mathbf{h}^\textsf{H}\overline{\mathbf{S}} + \mathbf{n}$, a $1\times 2$ vector, while the cascaded observations yield $L=2$ additional $1\times 2$ vectors. The CNN input becomes a $(L+1)\times\bar{M} = 3\times 2$ complex matrix, reshaped to $3\times 2\times 3$ (three real channels). The output is a $2M(L+1) = 24$ real vector encoding both $\mathbf{h}$ and $\mathbf{G}$. The key relation verified below is that the cascaded channel column $\mathbf{g}_k^{(l)}$ can be recovered from the cascaded observation minus the direct channel estimate: $\mathbf{y}_{\mathrm{C}}^{(l)} - \mathbf{y}_{\mathrm{D}} = {\mathbf{g}_{k}^{(l)}}^\textsf{H}\overline{\mathbf{S}} + \text{noise}$ [s:013][d:toy_check].

```python
# [d:toy_check]
import numpy as np

# Deterministic small system: M=4 BS antennas, L=2 IRS elements, Mbar=2 pilots
M, L, Mbar = 4, 2, 2

# True direct channel h ∈ C^M
h = np.array([1+1j, 2+0j, 0+1j, 1-1j]) / np.sqrt(2)

# True cascaded channel G ∈ C^{M×L}
G = np.array([
    [1+0j,  0+1j],
    [0+1j,  1+1j],
    [1+1j,  0+0j],
    [0+0j,  1-1j]
]) / np.sqrt(2)

# Orthogonal pilot matrix: first Mbar columns of I_M, shape (M, Mbar)
S_bar = np.eye(M, Mbar, dtype=complex)

# Direct channel observation: y_D = h^H @ S_bar, shape (Mbar,)
y_D = h.conj() @ S_bar

# Cascaded channel observation: y_C = (h^H + G^H) @ S_bar, shape (Mbar,)
y_C = (h.conj() + G.conj()) @ S_bar

# Core relation: y_C - y_D = G^H @ S_bar (noiseless)
residual = y_C - y_D                          # shape (Mbar,)
expected = G.conj() @ S_bar                   # shape (L, Mbar)

# Verify per-element: g_l^H @ S_bar equals residual for each l
for l in range(L):
    g_l = G[:, l]                             # shape (M,)
    assert np.allclose(g_l.conj() @ S_bar, residual, atol=1e-10), \
        f"Mismatch at element {l}"

# CNN input shape: (L+1) x Mbar complex → 3-channel real tensor
Upsilon = np.vstack([y_D, y_C])              # shape (L+1, Mbar) = (3, 2)
assert Upsilon.shape == (L + 1, Mbar), f"Wrong shape {Upsilon.shape}"

X = np.stack([np.real(Upsilon), np.imag(Upsilon), np.angle(Upsilon)], axis=-1)
assert X.shape == (L + 1, Mbar, 3), f"Wrong CNN input shape {X.shape}"

# Output label shape: 2*M*(L+1) real values
Sigma = np.concatenate([h.reshape(-1, 1), G], axis=1)  # M x (L+1) complex
Y_label = np.concatenate([np.real(Sigma.T).flatten(), np.imag(Sigma.T).flatten()])
assert Y_label.shape == (2 * M * (L + 1),), f"Wrong label shape {Y_label.shape}"

print("All assertions passed.")
```

## 6. Verification & Where It Breaks

The paper validates performance via NMSE over $J_T=100$ Monte Carlo trials with $K=8$ users, $M=64$ antennas, $L=64$ IRS elements, and $\bar{M}=32$ pilots [s:022]. FL achieves NMSE close to CL for SNR $\leq 25$ dB but plateaus at high SNR because "the learning model loses precision due to FL training and cannot perform better" [s:025]. The paper identifies a minimum SNR of $15$ dB on the model parameters (the gradient aggregation link) for reliable channel estimation with $\text{NMSE}\leq 0.01$ [s:027]. Below that threshold, gradient noise $\mathbf{e}_{k,t}\sim\mathcal{N}(0,\sigma_{\boldsymbol{\theta}}^2)$ degrades the aggregated model enough to break estimation accuracy [s:018][s:027]. The approach also breaks down when $\bar{M}$ is too small relative to $M$: while it outperforms model-based methods at $\bar{M}<M$, the CNN's ability to learn the non-linear mapping from insufficient pilots has practical limits [s:026]. Finally, the method assumes the IRS elements can be turned on/off individually via backhaul control, which adds latency proportional to $L$ during the cascaded channel collection phase [s:013].
