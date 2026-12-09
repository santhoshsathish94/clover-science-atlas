---
schema_version: '2.1'
id: PMC-6416793
kind: solved_problem
title: 'Going Deeper in Spiking Neural Networks: VGG and Residual Architectures'
year: 2019
streams:
- engineering
solved_by: Human
epistemic_status: benchmark
distillation_status: trusted
source_tier: A
license: cc-by
source_sha256: 1836f127c70e015ee5190a5ff42ee1bfedfdb3cd19c8df7bbccbc058834e8f62
raw_observation:
  what_was_getting_in_the_way: When a trained ANN is converted to an SNN, each layer's firing threshold
    was set from the maximum analog ReLU activation, but this ignores the actual binary spike dynamics
    — a neuron that should see a combined input of 1.5 in analog mode receives spike sums of 2.0 per timestep,
    blowing past the threshold and silently destroying information at every layer [s:016].
  what_changed: The authors proposed Spike-Norm, which runs the actual SNN layer-by-layer with Poisson
    spike trains and Integrate-Fire neurons, recording the true maximum spike-driven input each layer
    receives and scaling weights so the threshold matches reality rather than an analog proxy [s:017].
  what_moved: CIFAR-10 error dropped from 8.54% to 8.45% and ImageNet top-1 error dropped from 30.61%
    to 30.04%, a 0.57% margin improvement on the harder dataset [s:031][s:035].
one_sentence_insight: Setting SNN thresholds by observing actual spiking activity rather than analog activations
  preserves rate-encoded information through deep networks.
the_trick: Sequentially feed Poisson spike trains through each layer of the converted SNN, measure the
  maximum weighted spike-sum each layer actually receives, and scale the layer's weights so the threshold
  (set to 1) is appropriate for the real spike-driven input. For residual networks, junction ReLUs are
  inserted where identity and non-identity paths merge to balance temporal delay, and all fan-in layers
  of a residual unit share equal unity thresholds so rate-encoded information survives at junction points.
counterfactual: Without Spike-Norm, the ANN-based threshold setting overestimates or underestimates the
  true spike-driven input, and the error compounds with every additional layer, making deep architectures
  like VGG-16 or ResNet-34 unconvertible without severe accuracy loss [s:034].
enabling_conditions:
- Source ANN must be trained without batch normalization or bias terms, since these introduce parameters
  incompatible with the threshold-setting mechanism [s:012].
- Average pooling must replace max pooling to avoid information loss when activations are binary spike
  rates [s:013].
- Sufficient timesteps (2,500 for VGG, 2,000 for ResNet) must be allowed for spike rates to converge to
  deterministic outputs [s:030][s:042].
- Residual architectures require junction ReLUs at merge points and equal unity thresholds across all
  fan-in layers of each residual unit [s:021][s:023].
- Initial high-threshold-balancing layers in residual nets must be replaced with plain non-residual convolutional
  layers to prevent factor explosion [s:025].
problem_structure:
  objects: A trained deep ANN (VGG-16 or ResNet) with ReLU activations, convolutional layers, and pooling;
    a target SNN with Integrate-Fire neurons communicating via binary spikes over discrete timesteps;
    Poisson spike trains encoding input images as firing rates proportional to pixel intensity.
  unknown: The correct per-layer weight scaling factors and firing thresholds that preserve rate-encoded
    information through a deep SNN after ANN-to-SNN conversion.
  constraints: No bias terms allowed; no batch normalization allowed; average pooling only (no max pooling);
    thresholds must be compatible with binary spike summation; residual shortcut paths must have matched
    temporal delay with non-identity paths.
  objective: Minimize classification error (CIFAR-10 top-1, ImageNet top-1/top-5) of the converted SNN
    relative to the source ANN, while scaling to 16–34 layer architectures.
  regime: Deep convolutional networks (16–34 layers) on large-scale visual recognition benchmarks (CIFAR-10,
    ImageNet), operating in a rate-coding regime with 2,000–2,500 discrete timesteps per inference.
  invariants: The ratio of synaptic weights to firing threshold must preserve the rate-encoded signal
    at every layer; the maximum weighted spike-sum observed during actual SNN forward pass is the true
    calibration quantity, not the maximum analog ReLU activation.
failed_attempts:
- approach: ANN-model based normalization — setting each layer's threshold equal to the maximum ReLU activation
    observed during a forward pass of the trained ANN
  operator_class: prior_heuristic
  failure_class: discontinuity_or_nondifferentiability
  why_it_failed: The maximum analog activation does not reflect the actual binary spike-driven summation
    a neuron receives in SNN mode; a neuron seeing analog inputs of 0.5 and 1.0 gets a threshold of 1.5,
    but spike-encoded inputs sum to 2.0 per timestep, exceeding the threshold and causing information
    loss at every layer, with the mismatch compounding through depth [s:014][s:016].
  span: s:014
- approach: Direct conversion of shallow architectures (3–8 layers) without architectural constraints,
    assuming prior conversion schemes would scale
  operator_class: prior_heuristic
  failure_class: asymptotic_or_regime_breakdown
  why_it_failed: Prior conversion schemes were only validated on small fully-connected or shallow convolutional
    networks on simple datasets like MNIST; it was unclear whether the approach would scale to 16–34 layer
    architectures on complex visual recognition tasks, and the compounding threshold error made deeper
    networks fail [s:002][s:005].
  span: s:005
- approach: Residual conversion without junction ReLUs or threshold balancing, allowing shortcut and non-identity
    paths to merge with mismatched temporal delays
  operator_class: prior_heuristic
  failure_class: ill_conditioning
  why_it_failed: 'Shortcut connections propagate spike information instantaneously while the non-identity
    path introduces temporal delay through ReLU-to-IF conversion, distorting the combined signal at junction
    points; without junction ReLUs and equal unity thresholds, the temporal imbalance grows with depth
    and degrades accuracy significantly (ResNet-34 ImageNet: 34.53% vs 29.31% ANN) [s:021][s:040].'
  span: s:021
operator_interface:
  requires:
  - A trained source model whose activations are non-negative and rate-encodable (e.g., ReLU-based ANN)
  - A discrete-event neuron model (integrate-and-fire or equivalent) with a scalar threshold parameter
    per neuron
  - Ability to run a forward pass of the target discrete-event model (not just the source model)
  - A representative input dataset to drive the calibration forward pass
  produces:
  - Per-layer weight scaling factors that preserve rate-encoded information through the discrete-event
    network
  - A calibrated threshold configuration for each neuron such that the threshold-to-weight ratio matches
    observed discrete-event input magnitudes
  conflicts_with:
  - Source model uses batch normalization or bias terms that introduce offsets incompatible with threshold-setting
  - Network depth is large and early-layer threshold-balancing factors are not pre-emptively managed (e.g.,
    no pre-processing layers before residual blocks)
  - Parallel paths in the architecture have mismatched temporal delays at junction points without explicit
    delay-matching elements
operator_card:
  operator_class: precision_instrumentation_or_calibration
  abstract_form: 'Replace a model-derived calibration of per-element thresholds with an empirical calibration
    obtained by running the actual target system forward and measuring its true input magnitudes, then
    rescaling weights so that thresholds are commensurate with observed discrete-event dynamics.

    '
  before_state: 'A trained source model with continuous-valued activations, and a target model with discrete-event
    neurons whose thresholds must be set. Thresholds are currently calibrated from the source model''s
    analog activation statistics (e.g., max activation per neuron).

    '
  obstacle: 'The source model''s continuous activation magnitudes systematically underestimate the actual
    discrete-event input magnitudes at each element, because multiple discrete inputs can co-fire within
    a single timestep, producing a summed input that exceeds any single-source analog maximum. This mismatch
    compounds with depth, causing information loss at every layer.

    '
  transformation: 'For each element in sequence, run the target (discrete-event) model forward over a
    representative input set, record the maximum observed weighted discrete-event input sum, and scale
    the element''s weights by that maximum so that the threshold (set to a fixed reference value) is never
    too high relative to the true discrete-event input. Apply this sequentially layer by layer.

    '
  invariant_exploited: 'The maximum weighted discrete-event input sum is a tight upper bound on the actual
    input range the element will experience during inference; setting the threshold proportional to this
    observed maximum preserves the injectivity of the rate-to-spike-rate mapping at every element.

    '
  cost_paid: 'One additional forward pass of the target model over a representative dataset (2,500 timesteps
    per sample) to collect calibration statistics; this is a one-time offline cost, not a per-inference
    cost.

    '
  preconditions:
  - Source model activations are non-negative (e.g., ReLU) so they map to valid spike rates
  - Target model uses a threshold-based discrete neuron model with a single scalar threshold per neuron
  - A representative input dataset is available to drive the calibration forward pass
  - No batch normalization or bias terms in the source model that would introduce incompatible offsets
  failure_modes:
  - In deep architectures with parallel paths, unbalanced temporal delays at junction points distort the
    combined signal even after per-layer calibration
  - When early-layer threshold-balancing factors become very large (high fan-in with high spike rates),
    numerical precision or dynamic range limits degrade calibration accuracy
  - If the representative calibration dataset does not cover the full input distribution, the observed
    maximum spike-sum underestimates the true maximum, leading to threshold mis-calibration at inference
    time
sources:
- id: PMC-6416793
  title: 'Going Deeper in Spiking Neural Networks: VGG and Residual Architectures'
  url: https://doi.org/10.3389/fnins.2019.00095
solves:
- P-going-deeper-in-spiking-neural-networks-vgg-and-residual
uses:
- identity-shortcut-additive-residual
breaks_obstacle:
- analog-to-discrete-threshold-calibration-mismatch
depends_on: []
combines_with:
- W3201870057
provenance:
  memory_snapshot_sha: eee500a0fbae
  domain_engineer:
    role: eng-06
    exec_on: eng-06
    box: BoxB
    port: '19006'
    tok_s: 61.09
  clarity_editor:
    role: eng-08
    exec_on: eng-00
    box: BoxA
  operator_normalizer:
    role: eng-10
    exec_on: eng-00
    box: BoxA
  intake_triage:
    role: eng-11
    exec_on: eng-09
    box: BoxC
  faithfulness_auditor:
    role: eng-18
    exec_on: eng-04
    box: BoxB
    score: 5
  blind_critic:
    role: eng-16
    exec_on: eng-04
    box: BoxB
    score: 4
---

## 0. One-Sentence Insight & The Trick
- **What Was Getting In The Way:** When a trained ANN is converted to an SNN, each layer's firing threshold must be set so that the ratio of synaptic weights to threshold preserves the rate-encoded signal, but setting thresholds from ANN activations alone ignores the actual binary spike dynamics, causing information loss at every layer [s:016].
- **What Changed:** The authors proposed "Spike-Norm," a weight-normalization algorithm that runs the actual SNN (with Poisson spike trains and Integrate-Fire neurons) layer-by-layer during conversion, recording the maximum spike-based input each layer receives and scaling weights accordingly [s:017].
- **What Moved:** CIFAR-10 error dropped from 8.54% (ANN-model normalization) to 8.45% (Spike-Norm), and ImageNet top-1 error dropped from 30.61% to 30.04%, with the accuracy loss during conversion minimized by a margin of 0.57% compared to the ANN-model based scheme [s:031][s:034][s:035].
- **One-Sentence Insight:** Setting SNN thresholds by observing actual spiking activity rather than analog activations preserves rate-encoded information through deep networks [s:017].
- **The Trick:** Sequentially feed Poisson spike trains through each layer of the converted SNN, measure the maximum weighted spike-sum, and normalize weights so the threshold is never too high relative to the actual spike input [s:017].
- **Counterfactual:** Without Spike-Norm, the ANN-based threshold setting overestimates or underestimates the true spike-driven input, and the error grows with depth and problem complexity [s:034].

## 1. What Was the Problem?
Spiking Neural Networks were limited to shallow architectures (3–8 layers) on simple datasets like MNIST, unable to handle complex visual recognition tasks such as CIFAR-10 or ImageNet [s:002]. The core challenge was that converting a deep trained ANN into an SNN while preserving classification accuracy required careful calibration of neuron firing thresholds at every layer, because SNN neurons communicate via binary spikes over time rather than analog values [s:008]. Prior conversion schemes had only been validated on small fully-connected or shallow convolutional networks, and it was unclear whether the approach would scale to 16–34 layer architectures [s:005]. Additionally, architectural constraints—no bias terms, no batch normalization, average pooling instead of max pooling—further complicated training of the source ANN [s:012][s:013].

## 2. Why Prior Approaches Got Stuck (The Real Bottleneck)
The existing ANN-to-SNN conversion method set each layer's threshold equal to the maximum ReLU activation observed during a forward pass of the trained ANN [s:014]. This "ANN-model based" normalization assumed that the maximum analog activation would correctly calibrate the threshold for binary spike inputs. But this assumption breaks down: a neuron receiving two analog inputs of 0.5 and 1.0 would have a threshold of 1.5, yet in SNN mode the spike-encoded inputs sum to 2.0 per timestep (since the input of 1.0 fires every timestep), exceeding the threshold and causing information loss [s:016]. A relatively high firing threshold causes a huge delay for neurons to generate output spikes, and for deep architectures such a delay can quickly accumulate and cause the network to not produce output within a practical time window [s:011]. For residual architectures, an additional bottleneck emerged: shortcut connections propagate spike information instantaneously while the non-identity path introduces temporal delay through ReLU-to-IF conversion, distorting the combined signal at junction points [s:021].

## 3. What Solution Worked
The authors introduced **Spike-Norm**, a weight-normalization algorithm that accounts for actual SNN dynamics during conversion [s:017]. Starting from the first layer, they generate Poisson spike trains from the training set, pass them through the SNN, and record the maximum weighted spike-sum each layer receives. Weights are then scaled so the threshold (set to 1) is appropriate for the real spike-driven input, not the analog activation [s:017]. For residual networks, three additional constraints were imposed: (1) junction ReLUs to balance temporal delay between parallel paths, (2) equal unity thresholds across all fan-in layers of a residual unit, and (3) initial non-residual pre-processing convolutional layers to handle the high threshold-balancing factors in early layers [s:021][s:023][s:025]. This achieved 8.45% error on CIFAR-10 with VGG-16 and 30.04% top-1 error on ImageNet [s:006].

## 4. How & Why It Worked (Step-by-Step, Zero Noise)
1. Train a deep ANN (VGG-16 or ResNet) without batch normalization or bias terms, using dropout for regularization [s:012][s:027].
2. Replace ReLU activations with Integrate-Fire spiking neurons; use average pooling instead of max pooling to avoid information loss with binary activations [s:010][s:013].
3. Encode input images as Poisson spike trains where the average spike rate is proportional to pixel intensity [s:008].
4. Apply Spike-Norm sequentially: for each layer, run the SNN forward pass over a representative training subset for 2,500 timesteps, record the maximum weighted spike-sum, and scale the layer's weights by that value [s:017][s:030].
5. For residual networks, insert junction ReLUs at the point where identity and non-identity paths merge, ensuring both paths have matched temporal delay after IF conversion [s:021].
6. Enforce equal unity thresholds on all fan-in layers of each residual unit so that rate-encoded spike information is preserved at junction points [s:023].
7. Replace the initial 7×7 convolution with three 3×3 plain (non-residual) convolutional layers, allowing proper threshold-balancing in the early layers where spike magnitudes are highest [s:025].
8. The result: VGG-16 SNN achieves 8.45% CIFAR-10 error (0.15% increment over ANN) and 30.04% top-1 ImageNet error (0.56% increment) [s:031][s:035].

## 5. Concrete Walkthrough / Core Equation
Consider a single IF neuron with two inputs encoded as Poisson spike trains. Input x₁ = 1.0 fires every timestep; input x₂ = 0.5 fires 50% of timesteps. With unity weights, the ANN max activation is 1.5, so the ANN-based threshold would be 1.5. But in SNN mode, the weighted spike sum per timestep is either 2 (both fire) or 1 (only x₁ fires). Since 2 > 1.5, the neuron fires on both-spike timesteps, losing the distinction. Spike-Norm instead observes the actual max spike-sum (2.0) and scales weights by 2.0, setting threshold to 1.0, so the neuron fires proportionally to the true spike input [s:016][s:017].

```python
# [d:toy_check]
import numpy as np

# Spike-Norm threshold identity: vth_spike = max(spike_sum) over training
# With two neurons each firing at most once per timestep, max spike_sum = 2
w = np.array([0.5, 1.0, 0.5])          # example synaptic weights
spike_sum = np.array([0, 1, 2, 1, 0])  # observed spike-sum range
vth_spike = spike_sum.max()            # Spike-Norm sets threshold to observed max
assert vth_spike == 2.0                # threshold equals max spike-sum

# ANN threshold is strictly lower (underestimates true spike dynamics)
vth_ann = 1.5
assert vth_ann < vth_spike

# Effective threshold per unit weight: vth_spike / sum(w) = 2.0 / 2.0 = 1.0
assert w.sum() == 2.0
assert vth_spike / w.sum() == 1.0

# Firing rule: neuron fires iff spike_sum >= vth_spike
fires = (spike_sum >= vth_spike).astype(int)
assert fires.sum() == 1                # only the max-spike timestep fires
```

## 6. Verification & Where It Breaks
The Spike-Norm algorithm was validated on CIFAR-10 (VGG-16: 8.45% error, 0.15% increment over ANN baseline of 8.3%) and the full ImageNet 2012 validation set (VGG-16: 30.04% top-1, 10.99% top-5) [s:031][s:035]. For residual architectures, the conversion loss is larger: ResNet-20 on CIFAR-10 shows 12.54% SNN error versus 10.9% ANN error, and ResNet-34 on ImageNet shows 34.53% top-1 versus 29.31% ANN [s:038][s:040]. The authors attribute this larger gap to the inherent difficulty of balancing temporal delays in shortcut paths [s:040]. The approach degrades when: (1) the network is too deep without pre-processing layers in residual architectures, causing threshold-balancing factors to be significantly higher than unity in early junction layers [s:025]; (2) junction ReLUs are omitted, leaving parallel paths with unbalanced temporal delays that distort spike information [s:021]; or (3) batch normalization is used during ANN training, since it introduces bias terms incompatible with the threshold-setting mechanism [s:012]. The method also requires sufficient timesteps (2,500 for VGG, 2,000 for ResNet) for spike rates to converge to deterministic outputs [s:030][s:042].
